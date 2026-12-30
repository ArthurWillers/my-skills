# CKAN / DKAN — API de catálogo de dados abertos

O CKAN é a plataforma open-source que sustenta milhares de portais governamentais e institucionais de dados abertos no mundo todo (sites no estilo data.gov nacionais, regionais e municipais, portais de estados-membros da UE, catálogos de pesquisa universitária). O DKAN é seu irmão em PHP/Drupal, usado por alguns portais estaduais e municipais dos EUA. Ambos expõem uma API REST estável com o mesmo formato — `/api/3/action/<action>` retornando um envelope JSON.

Se o seu alvo é "um portal listando milhares de datasets, cada um com arquivos CSV/XLSX/JSON para download", verifique primeiro se há CKAN antes de escrever um scraper HTML. A API economiza dias.

## Quando você vir isso

- URLs de datasets em `/dataset/<slug>` e URLs de recursos (arquivos) em `/dataset/<slug>/resource/<uuid>`
- Rodapé ou página "About" menciona "CKAN" ou "DKAN" pelo nome
- Caminhos `/api/3/action/<action>` retornam JSON no formato `{"success": true, "help": "...", "result": {...}}`
- O código-fonte HTML inclui uma tag `<meta>` ou link no rodapé para ckan.org / getdkan.org
- Uma variante de metacatálogo: `data.europa.eu/api/hub/search/search` (agregação em toda a UE de catálogos CKAN nacionais) usa um envelope ligeiramente diferente, mas o mesmo modelo conceitual

## Como funciona

O CKAN expõe cerca de trinta "actions" nomeadas via `/api/3/action/<action>`. As que você precisa para scraping:

| Action | Finalidade |
|---|---|
| `package_search` | Busca full-text + por facet nos datasets; retorna metadados do dataset e URLs dos recursos (arquivos) |
| `package_show?id=<slug-or-uuid>` | Metadados completos de um único dataset |
| `package_list` | Lista de todos os slugs de datasets (use com moderação em portais grandes — pode ser muito longa) |
| `resource_show?id=<resource-uuid>` | Metadados de um recurso de arquivo específico |
| `datastore_search` | Faz query em um recurso tabular que o portal indexou em seu DataStore (baseado em Postgres) — retorna linhas |
| `group_list`, `organization_list`, `tag_list` | Navegar por taxonomia |

Todas as actions aceitam GET com query string OU POST com body JSON. Autenticação raramente é necessária para leitura; quando for, o header é `Authorization: <api-key>`.

## Padrão — percorrer todos os datasets

```python
import httpx

BASE = "https://data.example.gov/api/3/action"

def iter_datasets(client: httpx.Client, page_size: int = 100):
    start = 0
    while True:
        r = client.get(
            f"{BASE}/package_search",
            params={"rows": page_size, "start": start},
            timeout=60,
        )
        payload = r.json()
        if not payload["success"]:
            raise RuntimeError(f"CKAN error: {payload.get('error')}")
        result = payload["result"]
        results = result["results"]
        if not results:
            return
        for dataset in results:
            yield dataset
        start += page_size
        if start >= result["count"]:
            return

def iter_resources(dataset: dict):
    """Yield each downloadable file (resource) attached to a dataset."""
    for r in dataset.get("resources", []):
        yield {
            "url": r["url"],
            "format": (r.get("format") or "").lower(),  # csv, xlsx, json, pdf, geojson, ...
            "name": r.get("name"),
            "id": r["id"],
            "size": r.get("size"),
            "last_modified": r.get("last_modified"),
        }
```

`package_search` é o cavalo de batalha — a maioria dos portais suporta filtros via `fq=` (filter query do Solr) e faceting via `facet.field=`:

```python
params = {
    "q": "*:*",
    "fq": 'tags:"transport" AND organization:"ministry-of-transport"',
    "facet.field": '["tags", "groups", "organization"]',
    "rows": 100,
    "start": 0,
}
```

## Consultando o DataStore (quando o recurso foi indexado)

Alguns recursos são importados para o DataStore do CKAN, permitindo consulta com acesso estilo SQL:

```python
r = client.get(f"{BASE}/datastore_search", params={
    "resource_id": "<resource-uuid>",
    "limit": 100,
    "offset": 0,
    "filters": '{"region": "Lisbon"}',
}).json()
records = r["result"]["records"]
```

Ou SQL completo quando o portal permite:

```python
r = client.get(f"{BASE}/datastore_search_sql", params={
    "sql": 'SELECT * FROM "<resource-uuid>" WHERE region = \'Lisbon\' LIMIT 100',
}).json()
```

A disponibilidade do DataStore é por recurso — verifique `dataset["resources"][i]["datastore_active"]`. Muitos recursos são apenas arquivos (links de download de CSV) sem linhas indexadas.

## Metacatálogos (busca entre portais)

Alguns hubs agregam metadados de várias instâncias CKAN:

- `data.europa.eu/api/hub/search/search` — abrangência da UE. Body: `{"limit": 100, "page": 0, "facets": {"country": ["DE"]}, "filter": "dataset"}`. Retorna registros de datasets que apontam de volta para o portal nacional de origem.
- `commondatastorage.googleapis.com/...` e `dataverse.harvard.edu/api/search` — padrão semelhante para dados de pesquisa.

Eles retornam referências, não os dados em si — você ainda precisa baixar o arquivo real do portal de origem do dataset.

## Tratamento de arquivos de recursos

O campo `resources[*].url` aponta para o arquivo real (CSV, XLSX, PDF, GeoJSON, ZIP, etc.). Duas complicações:

1. **Alguns campos `url` apontam para fora do site** — para um arquivo Excel hospedado no próprio CMS de um ministério, e não no armazenamento do CKAN. Esses links externos quebram com o tempo. Verifique o status HTTP; se for 404, procure uma cópia arquivada no Internet Archive Wayback Machine via `https://archive.org/wayback/available?url=<url>`.
2. **Detecção de formato por extensão não é confiável** — recursos com `format: "CSV"` às vezes entregam XLSX com o content-type errado. Confie nos bytes reais do arquivo (`python-magic`, inspecione os primeiros 8 bytes) em vez dos metadados.

## Selecionando o recurso certo ao fazer parse do nome (descoberta de período/ano)

Um formato muito comum no mundo real: um único dataset guarda vários arquivos anuais/mensais como recursos separados, e a *única* maneira confiável de diferenciá-los é pelo **nome** ou pela **URL** do recurso (o `format` é idêntico, a data `created` não é confiável). Descubra o arquivo desejado fazendo parse do período a partir do nome — não fixe no código um UUID de recurso que muda a cada edição.

```python
import re

def resource_for_year(dataset: dict, year: int, fmt: str = "xlsx") -> dict | None:
    """Pick the resource whose name encodes the target year, matching format."""
    candidates = []
    for r in dataset.get("resources", []):
        if (r.get("format") or "").lower() != fmt.lower():
            continue
        name = f"{r.get('name','')} {r.get('url','')}"
        m = re.search(r"(19|20)\d{2}", name)          # first 4-digit year in name/url
        if m and int(m.group()) == year:
            candidates.append(r)
    # If several match (e.g. revisions), prefer the most recently modified
    return max(candidates, key=lambda r: r.get("last_modified") or "", default=None)
```

Um padrão comum em portais governamentais de dados abertos: selecione o arquivo do ano atual (ex.: uma exportação XLSB) na listagem de datasets do portal e tolere um **404 no ano atual** (o portal costuma atrasar — o arquivo deste ano pode ainda não ter sido publicado); faça fallback para o último ano disponível e registre a lacuna em vez de quebrar.

## Pegadinhas

- **`success: false` retorna HTTP 200** — o envelope reporta o erro. Sempre verifique `payload["success"]` antes de ler `payload["result"]`.
- **O limite de `rows` é configurável por portal** — tipicamente 1000, mas às vezes 100. Pedir mais limita silenciosamente. Teste pedindo 10 000 e veja quanto vem de volta.
- **Pagination usa `start` (offset), não `page`.** Erros de off-by-one são comuns aqui — `start=100, rows=100` retorna as linhas 100–199 (base zero).
- **Slug vs UUID** — `package_show?id=<slug>` e `package_show?id=<uuid>` funcionam ambos, mas slugs podem mudar (renomeações), enquanto UUIDs são estáveis. Para scrapers de longo prazo, use UUID como chave.
- **A sintaxe de `fq` (filter query) é no estilo Solr** — `fq=tags:transport` funciona, `fq=tags="transport"` não funciona. Aspas só são necessárias para valores com espaços.
- **O parâmetro `facet.field` precisa estar encodado em JSON** quando passado na query string — `facet.field=["tags"]`, não `facet.field=tags`. O CKAN faz parse dele como JSON.
- **A compatibilidade do DKAN é parcial.** A maioria das implantações DKAN suporta `package_search` e `package_show`, mas não `datastore_search_sql`. Verifique chamando o endpoint SQL e vendo se retorna erro.
- **Endpoints restritos por CORS** — alguns poucos portais expõem `/api/3/action/...` apenas com um header `Origin` específico. Se receber 403, tente espelhar o `Origin` do próprio portal.
- **Sem /etag, sem /last-modified na API** — sincronização incremental exige usar `metadata_modified` por dataset e filtrar com `fq=metadata_modified:[<ISO>:* TO *]` (sintaxe de intervalo do Solr). A camada HTTP do portal não ajuda com cache.
- **Datasets que parecem grandes podem estar vazios.** Um "dataset" no CKAN é metadado; os dados reais podem ser zero recursos, links quebrados ou uma página HTML dizendo "veja o documento de metodologia". Sempre verifique `len(dataset["resources"])` antes de assumir que há dados.

## Relacionados

- `paginated-facet-search-api.md` — o próprio `package_search` do CKAN é uma API de busca por facet; os truques de limite de offset e fatiamento por facet podem se aplicar se você ultrapassar `start=10000`
- `sdmx-jsonstat.md` — institutos de estatística costumam listar datasets no CKAN, mas servem os números reais via SDMX/JSON-stat; siga a URL do recurso para saber qual é o caso
- `../parsing/document-extraction.md` — quando os recursos são PDFs/XLSX em vez de dados consultáveis
- `../reliability/concurrency-curl-cffi.md` — catálogos grandes (10k+ datasets) se beneficiam de coletas concorrentes de metadados
