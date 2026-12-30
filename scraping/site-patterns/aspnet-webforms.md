# ASP.NET WebForms

Toda uma família de sites corporativos legados (portais governamentais, universidades, sistemas judiciais, apps de intranet) roda em ASP.NET WebForms. Eles compartilham um formato HTTP reconhecível que, depois que você entende, os torna muito fáceis de fazer scraping — mas não têm nada a ver com uma API JSON moderna.

## Quando você vir isso

Reconheça ASP.NET WebForms por qualquer um destes sinais:

- URLs terminam em `.aspx`
- Código-fonte da página contém inputs ocultos chamados `__VIEWSTATE`, `__VIEWSTATEGENERATOR`, `__EVENTVALIDATION`, `__EVENTTARGET`, `__EVENTARGUMENT`, `__PREVIOUSPAGE`
- Função JS `__doPostBack(eventTarget, eventArgument)` definida inline
- Nomes de controles seguem o padrão `ctlNN$Container$Control`
- A `action` do formulário é a mesma URL de onde a página foi servida (POST para si mesmo)
- A página tem um `<form runat="server">` (visível no código-fonte como `<form ... id="aspnetForm">`)

## Como funciona

O ASP.NET WebForms simula uma interface de app desktop sobre HTTP **serializando toda a árvore de controles do servidor dentro de um campo oculto em cada página** (`__VIEWSTATE`). Cada navegação é um POST de volta para a mesma URL, levando:

- O blob opaco completo do VIEWSTATE (para o servidor reconstruir o estado da página)
- Um `__EVENTTARGET` identificando qual controle foi "clicado"
- Um `__EVENTARGUMENT` opcional (ex.: para pagination: `Page$3`)
- `__EVENTVALIDATION` (hash anti-adulteração; obrigatório)
- Quaisquer campos visíveis do formulário

**Implicação para scraping:** não dá para simplesmente fazer GET em uma página interna. Você precisa reproduzir a sequência de cliques do usuário, carregando o VIEWSTATE adiante em cada etapa.

## Padrão — navegação em múltiplas etapas

Um fluxo típico tem de 2 a 4 POSTs sequenciais até chegar à página de resultados. Cada etapa precisa reenviar TODOS os campos ocultos da resposta anterior. Os nomes de controle abaixo são ilustrativos; descubra os nomes reais do alvo pelo DOM.

```python
from bs4 import BeautifulSoup
from curl_cffi import requests as cffi_requests

def _hidden_fields(soup: BeautifulSoup) -> dict[str, str]:
    """All <input type=hidden> name→value pairs. Echo these in every POST."""
    return {
        inp["name"]: inp.get("value", "")
        for inp in soup.find_all("input", {"type": "hidden"})
        if inp.get("name")
    }

session = cffi_requests.Session()

# Step 1: GET the entry page, capture VIEWSTATE
r1 = session.get(LIST_URL, impersonate="chrome", timeout=60)
soup1 = BeautifulSoup(r1.text, "html.parser")

# Step 2: POST a control click (e.g. radio button + "Next")
r2 = session.post(
    LIST_URL,
    data={
        **_hidden_fields(soup1),
        "ctl00$Main$Category": "books",
        "ctl00$Main$Next": "Next",
    },
    impersonate="chrome", timeout=60,
)
soup2 = BeautifulSoup(r2.text, "html.parser")

# Step 3: POST a search form
r3 = session.post(
    r2.url,
    data={
        **_hidden_fields(soup2),
        "ctl00$Main$DateFrom": "01/01/2024",
        "ctl00$Main$DateTo": "31/12/2024",
        "ctl00$Main$Search": "Search",
    },
    impersonate="chrome", timeout=60, allow_redirects=True,
)
soup3 = BeautifulSoup(r3.text, "html.parser")

# Step 4: parse results from soup3, paginate from here
```

## Pagination — dois formatos

Apps WebForms fazem pagination de duas formas. Olhe o código-fonte da página ou capture um HAR para ver qual é:

**Formato A — parâmetro na query da URL:**
```
GET https://app.example.com/Results.aspx?PageNumber=3
```
Você pode reproduzir isso diretamente com GET. É o mais fácil de fazer scraping.

**Formato B — postback de evento:**
```python
session.post(
    results_url,
    data={
        **_hidden_fields(prev_soup),
        "__EVENTTARGET": "ctl00$Main$Page3",
        "__EVENTARGUMENT": "",
    },
)
```
Você precisa fazer POST e levar o VIEWSTATE adiante. O valor de `__EVENTTARGET` é o atributo `name` do botão de pagination.

**Formato C — evento de controle de grid:**
```python
data["__EVENTTARGET"] = "ctl00$Main$Results"
data["__EVENTARGUMENT"] = "Page$3"
```

Alguns controles de grid usam `Page$N` como argumento do evento. Inspecione um HAR real para ter certeza.

## Requisito de Referer na página de detalhe (frequentemente ignorado)

Muitos apps ASP.NET recusam entregar a página de detalhe se o `Referer` não bater com a página de resultados. Sintoma: o GET do detalhe retorna `HTTP 200` com `<title>Error</title>` e um formulário vazio.

```python
session.get(
    f"{DETAIL_BASE}?Id=12345",
    headers={**sticky_proxy_headers, "Referer": RESULTS_URL},
    impersonate="chrome",
)
```

Sempre defina `Referer` com a URL da página de resultados ao buscar detalhes. Cookies sozinhos não bastam.

## "HTTP 200 + Error" — falhas invisíveis

Apps ASP.NET retornam `200 OK` com uma página de erro genérica em três situações comuns:

1. Sessão expirada (VIEWSTATE incompatível)
2. Token CSRF / `__EVENTVALIDATION` rejeitado
3. Você tentou buscar uma página stateful (ex.: detalhe por ID interno) sem passar pelo fluxo de busca

**Helper de detecção:**

```python
def _is_aspnet_error_page(soup: BeautifulSoup) -> bool:
    """Many ASP.NET sites return 200 + Error.aspx when the session is invalid."""
    title = (soup.title.string if soup.title else "").strip().lower()
    if title == "error":
        return True
    if soup.find("div", id=lambda x: x and "ErrorPanel" in (x or "")):
        return True
    body = str(soup)[:5000].lower()
    return "aspxerrorpath" in body
```

Chame isso depois de cada etapa de navegação. Se retornar verdadeiro: reinicie toda a sequência de navegação a partir da etapa 1 — não tente "consertar" a sessão existente.

## IDs de controle dinâmicos (`ctl04`, `ctl09`, etc.)

Os IDs de controle gerados automaticamente mudam entre implantações do mesmo template. Descubra os inputs a partir de seus labels ou outras relações estáveis no DOM em vez de copiar o nome de um controle de outro site. Este formulário ilustrativo associa um label ao seu input usando `for` e `id`:

```python
soup = BeautifulSoup(r.text, "html.parser")

def input_name_for_label(soup: BeautifulSoup, label_text: str) -> str:
    label = soup.find("label", string=lambda text: text and text.strip() == label_text)
    if label is None or not label.get("for"):
        raise ValueError(f"No associated input for {label_text!r}")
    field = soup.find("input", id=label["for"])
    if field is None or not field.get("name"):
        raise ValueError(f"Input has no submitted name for {label_text!r}")
    return field["name"]

from_field = input_name_for_label(soup, "Created from")
to_field = input_name_for_label(soup, "Created to")
```

O mesmo template implantado em várias instâncias vai usar `ctl04` aqui e `ctl09` ali. Sempre descubra dinamicamente.

## IDs internos stateful

Quando páginas de detalhe usam um parâmetro numérico `?Id=12345`, esses IDs frequentemente têm **escopo restrito à sessão que os gerou**. Capturar um ID de um arquivo HAR e tentar buscá-lo a frio em uma nova sessão vai retornar a página "Error".

Não tente persistir esses IDs entre execuções. Sempre refaça a busca e colete os IDs novamente no início de cada sessão de crawl.

## ViewState como fonte de dados

Uma variante pouco óbvia: alguns apps WebForms embutem **todo o conjunto de resultados da busca dentro do `__VIEWSTATE`** em vez de renderizá-lo como linhas HTML. Depois de um POST de busca, a página visível fica quase vazia — os dados ficam encodados em base64 no blob oculto do VIEWSTATE, e um pequeno trecho de JS hidrata a tabela no lado do cliente.

Quando você vir isso:
- O HTML da resposta não tem linhas `<tr>` para os dados esperados, apenas um pequeno loader ou placeholder de "0 results"
- `__VIEWSTATE` inchou dos típicos ~10 KB para centenas de KB ou megabytes
- O código-fonte contém uma string base64 gigante e quase nada além disso

Os dados ESTÃO lá — basta decodificar o VIEWSTATE:

```python
import base64, re
from bs4 import BeautifulSoup

soup = BeautifulSoup(html, "html.parser")
vs = soup.find("input", {"id": "__VIEWSTATE"})["value"]
raw = base64.b64decode(vs)
# Resulting blob is a binary-serialized .NET object graph. Easiest path: search for
# the recognizable bits with regex rather than fully parsing.
records = re.findall(rb'<div class="result">(.*?)</div>', raw, flags=re.DOTALL)
```

Isso transforma um fluxo WebForms stateful com múltiplos POSTs em um **único GET → único decode**. Fique atento a isso sempre que uma busca "funciona no navegador", mas o HTML raspado vem misteriosamente vazio.

## Reconhecimento de SaaS multi-tenant

Alguns produtos WebForms hospedados atendem múltiplos tenants. Mantenha a URL de entrada e a configuração do tenant separadas da lógica de extração, descubra a navegação de cada implantação pelo próprio DOM ou HAR e valide os labels dos campos antes de reutilizar um parser. Combine isso com `templated-cms-schema-drift.md` para lidar com variação de labels.

## Pegadinhas

- `__VIEWSTATE` é **enorme** (frequentemente >10 KB). Não faça log dele nem o armazene no payload. Reenvie adiante e descarte.
- O valor de `__VIEWSTATE` depende da resposta que o gerou — você não consegue construir um do zero. Sempre pegue da resposta anterior.
- Alguns sites adicionam validação de `__VIEWSTATE` contra o endereço IP — perder a sessão sticky do proxy quebra o formulário. Veja `../networking/proxy-zyte.md`.
- A página de listagem de um catálogo pode mostrar apenas nomes e resumos dos itens; especificações ou histórico de estoque podem exigir requisições à página de detalhe. Confira os campos necessários antes de planejar buscas N+1.
- Páginas podem ter múltiplos elementos `<table>`. Inspecione o DOM para identificar a tabela de resultados em vez de assumir um ID específico.

## Esqueleto mínimo de crawler funcional

```python
def crawl(from_date: str, to_date: str, proxy_url: str | None = None) -> Iterator[dict]:
    session = cffi_requests.Session()
    sticky = open_proxy_session(proxy_url)  # see networking/proxy-zyte.md

    # 1. Boot
    r1 = session.get(LIST_URL, headers=sticky, **_pxy(proxy_url))
    soup1 = BeautifulSoup(r1.text, "html.parser")

    # 2. Optional radio selection
    r2 = session.post(LIST_URL, data={**_hidden_fields(soup1), ...}, headers=sticky, **_pxy(proxy_url))
    soup2 = BeautifulSoup(r2.text, "html.parser")

    # 3. Date-range search
    r3 = session.post(r2.url, data={**_hidden_fields(soup2), ...}, headers=sticky, **_pxy(proxy_url), allow_redirects=True)
    soup3 = BeautifulSoup(r3.text, "html.parser")

    # 4. Loop over pages
    page = 1
    last = _last_page(soup3)
    while page <= last:
        soup = soup3 if page == 1 else _fetch_page(session, page, sticky, proxy_url)
        for row in _parse_rows(soup):
            internal_id = _extract_internal_id(row)
            detail = _fetch_detail(session, internal_id, sticky, proxy_url, referer=RESULTS_URL)
            yield {**row, **detail}
        page += 1
```

## Relacionados

- `../networking/proxy-zyte.md` — sessão sticky é essencial para sites baseados em VIEWSTATE
- `../anti-bot/error-decoders.md` — HTTP 421 misdirected, análise aprofundada de "200 + Error"
- `../reliability/concurrency-curl-cffi.md` — sessões por thread ao paralelizar buscas N+1 de detalhes
- `templated-cms-schema-drift.md` — mesmo template, nomes de campos diferentes por implantação
- `legacy-cms.md` — peculiaridades adjacentes (ColdFusion, JSP, ASP clássico)
