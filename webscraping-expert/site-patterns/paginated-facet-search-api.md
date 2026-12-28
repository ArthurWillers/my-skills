# API de busca paginada com facets

Um padrão que reaparece sempre que o frontend tem uma UI de "página de resultados de busca com filtros na barra lateral" — portais de dados abertos, catálogos de e-commerce, bibliotecas de documentos, classificados. O servidor expõe um único endpoint que recebe uma query string + um conjunto de filtros `refine.<field>=<value>` e retorna uma lista paginada de registros mais as **contagens de facets** que alimentam a barra lateral de filtros.

A peculiaridade definidora: esses endpoints quase sempre têm um **limite rígido de offset** (geralmente 10 000) abaixo do tamanho real do dataset. Iterar ingenuamente `start=0, 100, 200, ...` para silenciosamente de retornar linhas depois que o limite é atingido, *mesmo que `nhits` informe milhões*. A solução alternativa é fatiar a consulta por valor de facet em subconsultas menores que o limite.

## Quando você vê isso

- Endpoint GET com formato como `/api/records/1.0/search/`, `/api/explore/v2.1/catalog/datasets/<slug>/records`, `/search?q=`, `/catalog/v1/items`
- Query params incluem `rows=` / `limit=`, `start=` / `offset=`, `facet=<field>` (declara facets a calcular), `refine.<field>=<value>` (filtra por valor de facet), `q=<full-text>`, `sort=`
- Envelope de resposta: `{"records": [...], "nhits": <total_int>, "facet_groups": [{"name": "<field>", "facets": [{"name": "<value>", "count": N}, ...]}]}` ou `{"results": [...], "total_count": N, "facets": {...}}`
- O frontend tem uma barra lateral com filtros de checkbox e uma contagem de "X resultados" que atualiza conforme os filtros são aplicados

## Como funciona

O endpoint é um wrapper fino sobre um motor de busca (Elasticsearch, Solr, Algolia ou um índice invertido próprio). Para cada requisição, o servidor executa:

1. A consulta full-text (`q=`)
2. Filtros especificados por parâmetros repetidos `refine.<field>=<value>` (múltiplos valores = OR dentro do campo, AND entre campos)
3. Faz a pagination via `start` + `rows`
4. Calcula contagens de facet para os campos `facet=` declarados na requisição — são elas que preenchem a barra lateral

O resultado é `nhits` (total de documentos correspondentes) + a página atual de registros + grupos de facet com contagem por valor. Você percorre as páginas até `start + len(records) >= nhits`.

## Padrão — pagination simples

```python
import httpx

BASE = "https://example.opendata.example.com/api/records/1.0/search/"

def iter_records(client: httpx.Client, dataset: str, refines: dict | None = None):
    start, page_size = 0, 100
    params = [("dataset", dataset), ("rows", page_size)]
    for k, v in (refines or {}).items():
        params.append((f"refine.{k}", v))
    while True:
        r = client.get(BASE, params=[*params, ("start", start)], timeout=60)
        payload = r.json()
        records = payload.get("records") or payload.get("results", [])
        if not records:
            return
        for rec in records:
            yield rec.get("fields") or rec
        start += page_size
        if start >= payload.get("nhits", payload.get("total_count", 0)):
            return
```

Isso funciona **apenas quando o tamanho total do dataset está abaixo do limite de offset**. Acima disso, você precisa da abordagem de fatiamento por facet.

## Contornando o limite de offset com fatiamento por facet

Quando `nhits` é, digamos, 87 000, mas o servidor retorna páginas vazias após `start=10000`, você atingiu o limite. O truque: escolha um facet de baixa cardinalidade (ano da data, categoria, região, status) e execute a mesma consulta *uma vez por valor de facet*, aplicando `refine.<field>=<value>`. Cada subconsulta tem seu próprio `nhits` menor que o limite, e você percorre cada uma separadamente:

```python
def list_facet_values(client, dataset: str, facet_field: str) -> list[tuple[str, int]]:
    """Discover all values of a facet and their counts via a count-only request."""
    r = client.get(BASE, params={
        "dataset": dataset,
        "rows": 0,                    # don't return any records
        "facet": facet_field,
    }, timeout=60)
    payload = r.json()
    groups = payload.get("facet_groups") or [{"facets": payload.get("facets", {}).get(facet_field, [])}]
    facets = next((g["facets"] for g in groups if g.get("name") == facet_field), [])
    return [(f["name"], f["count"]) for f in facets]

def iter_all_with_facet_slice(client, dataset: str, slice_field: str, cap: int = 10_000):
    """Walk a dataset larger than the offset cap by slicing on a facet field."""
    for value, count in list_facet_values(client, dataset, slice_field):
        if count <= cap:
            yield from iter_records(client, dataset, refines={slice_field: value})
        else:
            # That slice is still too big — drill in with a second facet
            for sub_value, _ in list_facet_values(client, dataset, "<second_facet>"):
                yield from iter_records(client, dataset, refines={slice_field: value, "<second_facet>": sub_value})
```

Escolha o campo de facet estrategicamente: baixa cardinalidade (para não fazer milhares de sub-requisições), mas alta o suficiente para que cada fatia caiba abaixo do limite. O ano de uma data costuma funcionar; um enum de status também.

Quando nem mesmo um fatiamento em dois facets reduz o suficiente, as únicas opções restantes são:
- Usar o endpoint de exportação em lote se a plataforma oferecer um (`/exports/json`, `/exports/csv`, `/download`)
- Passar para o predicado full-text `q=` da API como fatia artificial (`q=a*`, `q=b*`, ...)
- Aceitar que você só consegue obter uma amostra e documentar o limite

## Exportação em lote — tente isso primeiro

Muitas plataformas expõem uma URL separada `/exports/json` ou `/exports/csv` no mesmo dataset que **contorna completamente o limite de offset** — ela faz streaming do conjunto completo de resultados de uma só vez (geralmente com gzip). Sempre verifique isso antes de construir um scraper com fatiamento por facet:

```bash
curl -s 'https://host/api/explore/v2.1/catalog/datasets/<slug>/exports/json?limit=-1' \
  | jq 'length'
```

Se funcionar, pronto — é uma única requisição para o dataset inteiro, sem precisar de pagination.

## Pegadinhas

- **O limite rígido de offset é invisível.** Sem erro, sem aviso — as páginas simplesmente ficam vazias. `nhits` continua informando o total real. Sempre teste: se `start=cap` retornar zero linhas mas `nhits > cap`, esse é o limite.
- **Contagem de facet != contagem de registros em uma fatia.** Uma contagem de facet é o número de *documentos únicos* que correspondem àquele valor dentro do filtro mais amplo. Ao aplicar `refine.<field>=<value>` e percorrer os registros, você pode obter menos linhas do que a contagem do facet se alguns registros não tiverem o campo. Use o `nhits` da própria fatia como verdade, não a contagem do facet da consulta sem fatiamento.
- **A sintaxe do parâmetro `refine.` varia.** OpenDataSoft usa `refine.field=value`, Algolia usa `facetFilters[]=field:value`, Solr usa `fq=field:value`, frontends Elasticsearch costumam usar `filter[field]=value`. Inspecione um HAR real.
- **Semântica de múltiplos valores.** `refine.field=A&refine.field=B` é **OR** no OpenDataSoft (casa A ou B). Filtrar em campos diferentes é **AND**. Confirme enviando dois refines e comparando `nhits` com a união esperada.
- **O parâmetro de ordenação não é portável.** `sort=-date` (decrescente) em uma plataforma é `sort=date desc` em outra. Se precisar de pagination estável entre requisições, ordene por um ID único, não por data.
- **Geo facets são diferentes.** Algumas plataformas expõem `geofilter.distance=lat,lon,radius_m` ou `geofilter.polygon=`. Eles não são facets no sentido de contagem por valor — são predicados espaciais. API diferente.
- **Contagens podem ser aproximadas** em alta cardinalidade. Backends Elasticsearch frequentemente retornam `nhits` como aproximação quando o valor é grande (a flag `track_total_hits` controla isso). O número é preciso dentro de alguns pontos percentuais, não exato.

## Relacionados

- `arcgis-feature-server.md` — quando o dataset é espacial, o caminho ArcGIS pode estar disponível junto ou no lugar deste
- `../discovery/har-driven-workflow.md` — recuperar o formato do endpoint e a convenção do parâmetro refine a partir de uma sessão real
- `templated-cms-schema-drift.md` — o mesmo fornecedor de plataforma SaaS implantado em muitos tenants usa o mesmo protocolo, mas os nomes dos campos de facet vão variar por dataset
