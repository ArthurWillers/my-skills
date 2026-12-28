# APIs OData (v2 / v3 / v4)

OData é um protocolo padronizado de consultas REST muito usado por institutos de estatística e portais governamentais (ex.: Statistics Netherlands / CBS, muitos portais baseados em Microsoft e SAP). Quando você o identifica, obtém dados tipados, paginados e filtráveis quase sem engenharia reversa — a gramática de consulta segue uma especificação.

## Quando você vê isso

- Endpoints que expõem `$metadata` e query params começando com `$`: `$filter`, `$select`, `$top`, `$skip`, `$orderby`, `$format`, `$expand`, `$count`.
- Envelope de resposta `{"value": [...], "@odata.nextLink": "..."}` (v4) ou `{"d": {"results": [...], "__next": "..."}}` (v2/v3).
- Um documento de serviço na raiz listando entity sets; o CBS usa `odata.cbs.nl/ODataApi/odata/<table>/...`.

---

## Como funciona

A raiz do serviço lista os **entity sets** (tabelas). Cada um pode ser consultado com uma gramática uniforme. O `$metadata` (XML) descreve o schema — leia-o uma vez para conhecer os nomes e tipos das colunas.

```
GET  <root>/                          → service doc: list of entity sets
GET  <root>/$metadata                 → schema (XML: EntityType, Property, type)
GET  <root>/<EntitySet>?$top=1        → one row (inspect shape)
```

## Padrão — extração paginada seguindo o nextLink

```python
import httpx

def odata_all(root: str, entity_set: str, *, select: str | None = None,
              filter: str | None = None, page_size: int = 10000) -> list[dict]:
    """Pull every row from an OData entity set, following server-driven paging."""
    params = {"$format": "json", "$top": page_size}
    if select: params["$select"] = select
    if filter: params["$filter"] = filter

    rows: list[dict] = []
    url = f"{root.rstrip('/')}/{entity_set}"
    with httpx.Client(timeout=60, follow_redirects=True) as c:
        while url:
            r = c.get(url, params=params); r.raise_for_status()
            body = r.json()
            batch = body.get("value", body.get("d", {}).get("results", []))  # v4 | v2/v3
            rows.extend(batch)
            # Server-driven paging: follow the next link if present, drop params (baked into link)
            url = body.get("@odata.nextLink") or body.get("d", {}).get("__next")
            params = None
    return rows
```

## Blocos de construção de consulta

```
$filter=Year eq 2024 and RegionType eq 'Country'      # comparison + boolean
$filter=startswith(Name,'Data') and Value gt 100       # functions
$select=Region,Year,Value                              # projection (smaller payloads)
$orderby=Year desc
$top=1000 & $skip=2000                                 # client paging (prefer $skip/$top or nextLink, not both)
$count=true                                             # ask for total count (v4: @odata.count)
$expand=Dimensions                                     # inline related entities
```

**Particularidades do CBS (Statistics Netherlands):** um dataset é dividido em uma **tabela de dados tipada** mais **tabelas de códigos de metadados** (ex.: `RegioS`, `Perioden`). Baixe as tabelas de códigos também e faça o join — a tabela de dados armazena códigos, não rótulos.

```python
root = "https://odata.cbs.nl/ODataApi/odata/<table_id>"
data     = odata_all(root, "TypedDataSet")
regions  = {r["Key"]: r["Title"] for r in odata_all(root, "RegioS")}
periods  = {p["Key"]: p["Title"] for p in odata_all(root, "Perioden")}
# join data["RegioS"] → regions[...], data["Perioden"] → periods[...]
```

---

## Pegadinhas

- **A versão muda o envelope**: v4 → `value` + `@odata.nextLink` + `@odata.count`; v2/v3 → `d.results` + `d.__next`. Trate ambos.
- **`$format=json`** — alguns serviços v2 retornam XML (Atom) por padrão. Peça JSON sempre.
- **Literais de string no `$filter` usam aspas simples**, e a sintaxe de datetime/enum varia por versão — verifique o `$metadata` para os tipos exatos.
- **Pagination controlada pelo servidor prevalece**: se a resposta trouxer um next link, siga-o e ignore seu próprio cálculo de `$skip` (o servidor pode limitar o tamanho da página abaixo do seu `$top`).
- **Códigos vs rótulos**: OData estatístico quase sempre armazena *códigos* de dimensão; busque as tabelas de códigos de metadados e faça o join, senão seu bronze fica ilegível.
- **Regra do bronze**: persista as linhas brutas (com códigos e tudo) exatamente como retornadas. Faça o join código→rótulo na camada silver, não durante a coleta.

---

## Relacionados

- `site-patterns/sdmx-jsonstat.md` — a outra grande família de formatos de institutos de estatística (SDMX-JSON / JSON-stat)
- `site-patterns/pxweb.md` — PX-Web, comum em institutos de estatística nórdicos
- `site-patterns/ckan-dkan.md` — APIs de catálogos de dados abertos
- `reference/medallion-architecture.md` — por que o join código→rótulo pertence à camada silver
