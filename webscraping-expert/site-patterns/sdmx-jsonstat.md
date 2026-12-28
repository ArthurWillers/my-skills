# APIs de dados estatísticos — SDMX e JSON-stat

Institutos nacionais de estatística, bancos centrais, organismos supranacionais (ONU, OCDE, FMI, Banco Mundial) e portais estatísticos regionais expõem seus datasets em dois formatos padronizados: **SDMX** (Statistical Data and Metadata Exchange) e **JSON-stat**. Ambos são projetados para dados em cubo multidimensional (ex.: "PIB por país, ano, setor"), motivo pelo qual são diferentes das APIs comuns de array de registros.

Se o seu alvo serve estatísticas, espere um desses dois — e um formato de consulta que filtra por **dimensões** em vez de por linhas.

## Quando você vê isso

**Sinais de SDMX:**
- O caminho contém `/rest/data/`, `/sdmx/data/` ou `/sdmx-json/data/`
- Um endpoint "DSD" (Data Structure Definition) aparece ao lado: `/datastructure/`, `/dataflow/`
- O caminho da consulta segue a convenção REST do SDMX: `/data/<FLOW>/<KEY>?startPeriod=YYYY&endPeriod=YYYY`, onde `<KEY>` é um filtro de dimensões separado por pontos como `M.NORM.EUR..A` (uma posição por dimensão, em branco = todos os valores)
- Headers `Accept: application/vnd.sdmx.data+json;version=1.0.0` ou `application/vnd.sdmx.structurespecificdata+xml;version=2.1`
- A resposta é JSON com `dataSets`, `structure.dimensions.{observation,series}`, `attributes`

**Sinais de JSON-stat:**
- O caminho inclui `/json-stat/`, `/jsonstat/` ou retorna `Content-Type: application/json` com um corpo cujo nível raiz é `{"version": "2.0", "class": "dataset", "id": [...], "size": [...], "dimension": {...}, "value": [...]}`
- "PxWeb" em qualquer parte do caminho (`/api/v1/<lang>/.../<table>`) — PxWeb é um backend comum que emite JSON-stat por padrão
- O corpo tem as chaves `dimension`, `size` e `value` no nível raiz

**Sinais genéricos de APIs estatísticas (valem para ambos):**
- A consulta é feita por **filtro de dimensão**, não por offset de linhas — geralmente não há parâmetro `?page=`/`?offset=`
- O endpoint de metadados do dataset expõe as dimensões disponíveis, seus códigos de valor e rótulos legíveis
- As respostas podem ser muito grandes para consultas sem filtro (cubo multidimensional completo)

## Como funciona — o modelo de cubo

Ambos os formatos representam os dados como um **cubo N-dimensional** com um valor numérico por célula. As dimensões podem ser:

- `GEO` (código de país/região, ex.: `DE`, `FR`, `IT`)
- `TIME_PERIOD` (ano, trimestre, mês, ex.: `2024`, `2024-Q3`, `2024-10`)
- `INDICATOR` / `MEASURE` (o que está sendo medido, ex.: `GDP_GROWTH`, `UNEMPLOYMENT`)
- Além de quaisquer eixos específicos do domínio (`SECTOR`, `AGE_GROUP`, `SEX`, `UNIT`)

Uma consulta seleciona um subcubo fixando algumas dimensões e deixando outras abertas. O servidor retorna os valores em um array compacto que você precisa "desachatar" contra os metadados de dimensão para fazer sentido.

## Decodificação de JSON-stat

Uma resposta JSON-stat traz:
- `id`: lista ordenada de nomes de dimensões (ex.: `["geo", "time", "indicator"]`)
- `size`: lista paralela com quantos valores cada dimensão tem (ex.: `[27, 10, 3]` → 27*10*3 = 810 células)
- `dimension`: objeto mapeando nome da dimensão → `{label, category: {index: {code: position}, label: {code: human-readable}}}`
- `value`: um único array plano de comprimento `prod(size)`, em ordem row-major

Decodificar envolve percorrer o array plano e mapear cada índice de volta aos valores das dimensões:

```python
import itertools

def decode_jsonstat(payload: dict):
    dim_ids = payload["id"]
    sizes = payload["size"]
    dims = payload["dimension"]
    values = payload["value"]

    # For each dimension, build position -> code mapping
    coord_lookups = []
    for name in dim_ids:
        index = dims[name]["category"]["index"]
        # index may be {"code": pos} or a list of codes in position order
        if isinstance(index, dict):
            ordered = sorted(index.items(), key=lambda kv: kv[1])
            codes = [code for code, _ in ordered]
        else:
            codes = list(index)
        coord_lookups.append(codes)

    # value array is row-major over dim_ids
    for flat_idx, value in enumerate(values):
        if value is None:
            continue
        coords = []
        remaining = flat_idx
        for size in reversed(sizes):
            coords.append(remaining % size)
            remaining //= size
        coords.reverse()
        record = {dim_ids[i]: coord_lookups[i][coords[i]] for i in range(len(dim_ids))}
        record["value"] = value
        yield record
```

**Variantes comuns:**
- `value` às vezes é um objeto `{"0": 1.23, "5": 4.56, ...}` (esparso) em vez de um array. Trate as chaves como índices planos no cubo denso.
- `dimension.<name>.category.unit` carrega unidades por célula (código de moeda, marcador de percentual, fator de escala) — leia isso ao comparar valores entre linhas.

## Decodificação de SDMX-JSON

SDMX é estruturalmente parecido, mas mais elaborado. As partes relevantes de uma resposta:

- `data.structures[0].dimensions.{series, observation}` — lista de dimensões dividida em "series" (fixas por série) e "observation" (geralmente o eixo do tempo)
- `data.dataSets[0].series` — as chaves são posições de dimensão separadas por dois-pontos (ex.: `"0:0:1"`), os valores contêm `observations` indexadas pela posição da observação
- Cada entrada de dimensão tem `values: [{id, name, ...}]` — indexe nisso com a posição para obter o código do valor

```python
def decode_sdmx_json(payload: dict):
    structure = payload["data"]["structures"][0]
    series_dims = structure["dimensions"]["series"]
    obs_dims = structure["dimensions"]["observation"]

    for series_key, series in payload["data"]["dataSets"][0]["series"].items():
        positions = [int(p) for p in series_key.split(":")]
        series_coords = {
            series_dims[i]["id"]: series_dims[i]["values"][positions[i]]["id"]
            for i in range(len(series_dims))
        }
        for obs_key, obs_values in series["observations"].items():
            obs_pos = int(obs_key)
            obs_coords = {
                obs_dims[i]["id"]: obs_dims[i]["values"][obs_pos]["id"]
                for i in range(len(obs_dims))
            }
            yield {**series_coords, **obs_coords, "value": obs_values[0]}
```

Na prática, use a biblioteca Python `sdmx1` (ou `pandasdmx` para código mais antigo) — ela trata as variações de formato e produz um DataFrame do pandas. Só escreva seu próprio decodificador se não puder adicionar a dependência.

## Padrão — extração completa do dataset

O fluxo geral é:

1. **Descubra as dimensões** — faça GET no endpoint de metadados do dataset, liste as dimensões e seus códigos de valor válidos
2. **Decida o fatiamento** — a maioria das APIs estatísticas limita o tamanho da resposta pelo total de células. Uma única requisição pedindo "todos os geos × todos os anos × todos os indicadores" pode ser rejeitada. Faça um loop por uma dimensão (ex.: ano) e requisite cubos menores
3. **Decodifique cada resposta** usando um dos helpers acima
4. **Faça streaming para armazenamento** — esses datasets podem chegar a milhões de linhas quando totalmente expandidos; não materialize tudo em memória

```python
import httpx

DATAFLOW = "CONSUMER_PRICES_M"
BASE = f"https://ec.example.eu/eurostat/api/dissemination/statistics/1.0/data/{DATAFLOW}"

with httpx.Client(headers={"Accept": "application/json"}, timeout=120) as client:
    meta = client.get(f"{BASE}?format=json").json()
    # Inspect meta to discover dimensions and their value codes...
    for year in range(2000, 2026):
        params = {"sinceTimePeriod": str(year), "untilTimePeriod": str(year)}
        payload = client.get(BASE, params=params).json()
        yield from decode_jsonstat(payload)
```

## Pegadinhas

- **Código de dimensão != rótulo humano.** Os dados carregam códigos (`DE`, `M`, `Q1`), não rótulos (`"Germany"`, `"Monthly"`, `"Quarter 1"`). O mapa de rótulos fica nos metadados. Sempre faça o join de códigos para rótulos no final, não inline durante a decodificação.
- **Valores `null` têm significado** — tipicamente "sem dado" ou "confidencial". Não os trate como zero. Algumas plataformas também usam códigos sentinela (`":"`, `"NA"`, `"-"`) que parecem strings.
- **Array `value` esparso vs denso.** Um dataset com 27×10×100 = 27 000 células mas apenas 8 000 observações reais pode retornar um objeto esparso. Não assuma denso — verifique o tipo.
- **Códigos de período de tempo variam por frequência.** Anual: `2024`. Trimestral: `2024-Q3` ou `2024Q3`. Mensal: `2024-10` ou `2024M10`. Semanal: `2024-W42` ou `2024W42`. Leia a dimensão de frequência primeiro e ajuste seu parser.
- **Limites de servidor no tamanho do cubo** são comuns e não documentados. O Eurostat limita respostas em torno de ~50 000 observações; algumas instalações PxWeb limitam em 1 000. Bateu no limite → o servidor retorna 400 ou um corpo truncado. Fatie sua consulta em pedaços menores.
- **Autenticação é rara para estatísticas públicas, mas existe em APIs pagas** (ex.: endpoints comerciais do FMI, algumas séries históricas de bancos centrais). Os headers costumam ser `Ocp-Apim-Subscription-Key` ou `X-API-Key`.
- **Query params protegidos por CORS.** O endpoint usado pelo navegador às vezes exige um `Origin` ou `Referer` específico do dashboard oficial. Se sua requisição direta receber 403 enquanto o dashboard oficial funciona sem problemas, tente espelhar esses headers.
- **Não confie no botão "download CSV" como substituto** — ele frequentemente pré-agrega / filtra com padrões que não batem com os dados completos da API. A API é a fonte autoritativa.

## Relacionados

- `paginated-facet-search-api.md` — quando o portal estatístico também expõe uma busca em array de registros ao lado da API de cubo (portais de dados abertos costumam ter ambos)
- `ckan-dkan.md` — catálogos governamentais de dados abertos podem *listar* datasets estatísticos, mas apontar para um endpoint JSON-stat / SDMX para os dados reais
- `../parsing/document-extraction.md` — quando os mesmos números também são publicados em tabelas PDF e você precisa de ambos para conferência cruzada
