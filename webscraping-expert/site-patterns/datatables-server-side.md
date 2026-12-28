# DataTables.net — protocolo server-side

O [DataTables.net](https://datatables.net/) é um widget JavaScript de tabela presente em milhares de painéis administrativos, catálogos de produtos e apps SaaS B2B — qualquer lugar onde um desenvolvedor precisou de "uma tabela paginada, ordenável e pesquisável" sem projetar uma API customizada. Quando configurado em **modo server-side**, ele fala um protocolo de transporte reconhecível que você pode reproduzir com HTTP puro.

## Quando você vir isso

- POST para um endpoint com body contendo `draw=N&start=N&length=N` e campos indexados `columns[0][data]=...&columns[0][searchable]=true&order[0][column]=0&order[0][dir]=asc`
- Resposta é JSON: `{"draw": N, "recordsTotal": int, "recordsFiltered": int, "data": [[col0, col1, ...], ...]}` ou `{"data": [{col_name: val, ...}, ...]}`
- A página que hospeda a tabela carrega um script do `DataTables` (geralmente `jquery.dataTables.min.js`); o código-fonte contém uma inicialização `$('#someTable').DataTable({serverSide: true, ajax: ...})`

## Como funciona

O widget DataTables envia via POST o estado atual da tabela (índice da página, coluna de ordenação, filtros de busca, visibilidade de colunas) para um único endpoint. O servidor executa uma query no dataset correspondente e retorna um envelope JSON com as linhas da visualização atual mais duas contagens:

- `recordsTotal` — total de linhas antes da filtragem
- `recordsFiltered` — total de linhas depois de aplicar o filtro atual (== o valor contra o qual você faz pagination)

A pagination é **baseada em offset**: `start` = quantas linhas pular, `length` = tamanho da página. Para percorrer o dataset inteiro, incremente `start` em `length` até `start >= recordsFiltered`.

O campo `draw` é um contador de eco: envie qualquer inteiro, o servidor devolve o mesmo número. Usado pelo widget para descartar respostas fora de ordem; para scraping é apenas ruído.

## Padrão — scrape completo da tabela

```python
import httpx

ENDPOINT = "https://app.example.com/api/catalog/rows"  # illustrative endpoint
PAGE_SIZE = 100  # server-side max is often 100 or 500

def _form_body(start: int, length: int, sort_col: int = 0, sort_dir: str = "asc") -> dict:
    body = {
        "draw": "1",
        "start": str(start),
        "length": str(length),
        f"order[0][column]": str(sort_col),
        f"order[0][dir]": sort_dir,
        "search[value]": "",          # global search filter
        "search[regex]": "false",
    }
    # These catalog fields are illustrative. Read the actual columns from the
    # table's DataTable() init in view-source; the names and order must match.
    for i, name in enumerate(["id", "name", "category", "price", "updated_at"]):
        body[f"columns[{i}][data]"] = name
        body[f"columns[{i}][name]"] = ""
        body[f"columns[{i}][searchable]"] = "true"
        body[f"columns[{i}][orderable]"] = "true"
        body[f"columns[{i}][search][value]"] = ""
        body[f"columns[{i}][search][regex]"] = "false"
    return body

def iter_rows(client: httpx.Client):
    start = 0
    total = None
    while True:
        r = client.post(ENDPOINT, data=_form_body(start, PAGE_SIZE), timeout=60)
        payload = r.json()
        if total is None:
            total = payload["recordsFiltered"]
        for row in payload["data"]:
            yield row
        start += PAGE_SIZE
        if start >= total:
            return
```

O campo `data` da resposta vem em um de dois formatos:

```json
// Array-of-arrays (columns declared as positional integers in the init)
"data": [["item-001", "Example item", "Example category", 19.99, "2024-01-15"], ...]

// Array-of-objects (columns declared as named strings in the init)
"data": [{"id": "item-001", "name": "Example item", "category": "Example category", "price": 19.99, "updated_at": "2024-01-15"}, ...]
```

Inspecione uma resposta para ver qual formato você tem e escolha o parser de linhas de acordo.

## Descobrindo os nomes das colunas

O DataTables exige que a requisição declare cada coluna com o **nome exato** que o servidor espera. Obtenha isso do script de inicialização da página:

```bash
# Most useful one-liner: grep the DataTable() init out of the page source
curl -s 'https://app.example.com/catalog' | grep -oE '\$\(["'\''](#[A-Za-z0-9_-]+)["'\'']\)\.DataTable\([^)]*\)' | head
```

Ou abra o devtools e procure `serverSide` no texto da resposta — o array `columns: [...]` ao lado lista exatamente o que enviar.

## O requisito de duas etapas "seed e depois query"

Alguns apps DataTables usam um endpoint separado para **popular o estado da sessão no servidor** (intervalo de datas, filtro de categoria, etc.) antes de a tabela retornar resultados úteis. Um fluxo ilustrativo, usando caminhos fictícios:

1. GET na página que hospeda a tabela — coleta um cookie `ASP.NET_SessionId` / `JSESSIONID`
2. POST para `/api/catalog/filters` com os valores de filtro → inicializa (seed) a sessão; geralmente retorna uma resposta curta "OK"
3. POST para `/api/catalog/rows` (o endpoint DataTables) → agora retorna as linhas filtradas para a sessão inicializada

Pular a etapa 2 faz a tabela retornar tudo (sem filtro) ou zero linhas, dependendo do padrão do app. **Se o total retornado parecer errado, suspeite de uma etapa de seed ausente.**

## Pegadinhas

- **`recordsTotal` ≠ `recordsFiltered`.** Faça pagination usando `recordsFiltered`. Se houver uma busca ativa, `recordsTotal` é a contagem sem filtro e não é o que você quer percorrer.
- **`length: -1` significa "todas as linhas"** na especificação oficial. A maioria dos servidores em produção rejeita isso ou limita ao máximo configurado. Não conte com isso.
- **O tamanho máximo de página no servidor varia muito** — às vezes 25, às vezes 1000. Teste alguns valores; se a resposta vier menor que `length`, você atingiu o limite.
- **`search[regex]=true` por coluna quase sempre fica desabilitado no servidor** — enviar isso só faz o filtro ser ignorado silenciosamente. Teste se os filtros realmente filtram.
- **Tokens CSRF.** Apps ASP.NET MVC e Rails protegem o endpoint DataTables com um token CSRF. O nome do token varia (`__RequestVerificationToken`, `authenticity_token`, header `X-CSRF-Token`). Extraia da página que hospeda a tabela e reenvie em todo POST.
- **Colunas de data podem ser HTML, não valores puros.** O servidor frequentemente retorna `<a href='/Detail/123'>15 Jan 2024</a>` em vez de uma data crua. Limpe com BeautifulSoup ou `re.sub(r"<[^>]+>", "", cell)` antes de fazer parse.
- **IDs de página de detalhe no HTML da linha.** Mesmo que os dados da linha pareçam completos, a *única* forma de obter o ID interno do registro pode ser extrair do `<a href>` embutido no HTML da primeira coluna. Planeje uma busca N+1 para a página de detalhe.

## Relacionados

- `aspnet-webforms.md` — DataTables é comum em apps ASP.NET MVC; a etapa de seed de sessão é o análogo MVC do fluxo de múltiplos POSTs do WebForms
- `../discovery/devtools-workflow.md` — encontrar o endpoint DataTables quando apenas a interface da tabela está visível
- `templated-cms-schema-drift.md` — o mesmo template administrativo baseado em DataTables implantado em vários tenants usará o mesmo protocolo, mas nomes de colunas diferentes
