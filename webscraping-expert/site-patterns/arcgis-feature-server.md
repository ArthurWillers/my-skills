# ArcGIS REST — FeatureServer / MapServer

A ArcGIS REST API da Esri é o endpoint GIS mais comum da internet pública — portais governamentais de dados abertos, concessionárias, cadastros imobiliários, dashboards de segurança pública e praticamente qualquer mapa "Leaflet/MapboxGL com divisas administrativas" que você já viu. Se o alvo tem uma interface de mapa alimentada por um host `*.arcgis.com` ou um caminho self-hosted `/arcgis/rest/...`, você quase certamente não precisa de navegador nem de parser — existe uma API JSON documentada por trás.

## Quando você vir isso

- URL contém `/arcgis/rest/services/<FOLDER>/<SERVICE>/{FeatureServer,MapServer}/<LAYER_INDEX>/query`
- Host é `services<N>.arcgis.com` (tenants do ArcGIS Online), `<org>.maps.arcgis.com`, ou um reverse-proxy self-hosted `*/arcgis/rest/...`
- Resposta é JSON com `{features: [{attributes: {...}, geometry: {...}}], exceededTransferLimit: bool}`
- Endpoint de metadados da camada `<service>/<layer_index>?f=json` retorna `{fields: [...], maxRecordCount: 1000, supportsPagination: true, ...}`

## Como funciona

O ArcGIS expõe cada camada como uma coleção consultável de features. Uma query é um GET (ou POST) para `/<layer>/query` com uma cláusula `where` parecida com SQL, mais parâmetros opcionais espaciais e de pagination. O servidor retorna JSON ou GeoJSON; serviços públicos não exigem autenticação.

Os quatro parâmetros de query que cobrem 95% do trabalho de scraping:

| Parâmetro | Finalidade |
|---|---|
| `where` | Filtro estilo SQL, ex.: `where=1=1` (tudo), `where=CATEGORY='Example'`, `where=DateField>=date'2024-01-01'` (nomes de campos e valores são ilustrativos; inspecione os metadados da camada) |
| `outFields` | Lista separada por vírgulas dos campos a retornar, ou `*` para tudo |
| `resultOffset` / `resultRecordCount` | Pagination |
| `f` | Formato de saída: `json` (Esri JSON), `geojson` (RFC 7946), `pjson` (formatado), `html` (navegador) |

Datas em `attributes.*` vêm como **milissegundos epoch** (inteiros), não strings ISO — divida por 1000 e converta.

## Padrão — scrape completo de camada

```python
import httpx

BASE = "https://services2.arcgis.com/<ORG>/arcgis/rest/services/<SERVICE>/FeatureServer/0"

def discover(client: httpx.Client) -> dict:
    """Read layer metadata: field list, geometry type, page size, total count."""
    meta = client.get(f"{BASE}?f=json").json()
    count = client.get(
        f"{BASE}/query",
        params={"where": "1=1", "returnCountOnly": "true", "f": "json"},
    ).json()["count"]
    return {"meta": meta, "count": count, "page_size": meta.get("maxRecordCount", 1000)}

def iter_features(client: httpx.Client, page_size: int = 1000):
    offset = 0
    while True:
        r = client.get(
            f"{BASE}/query",
            params={
                "where": "1=1",
                "outFields": "*",
                "returnGeometry": "false",     # set "true" if you need geometry
                "resultOffset": offset,
                "resultRecordCount": page_size,
                "f": "json",
                "orderByFields": "OBJECTID ASC",
            },
            timeout=60,
        )
        payload = r.json()
        feats = payload.get("features", [])
        if not feats:
            return
        for f in feats:
            yield f["attributes"]
        # Two signals to stop:
        if len(feats) < page_size and not payload.get("exceededTransferLimit"):
            return
        offset += page_size
```

O fluxo **contar-e-depois-paginar** permite prever o tempo de execução e detectar scrapes parciais — chame `returnCountOnly=true` primeiro.

## Filtragem espacial (quando precisar)

O ArcGIS também aceita filtros geométricos — útil quando a camada tem milhões de features, mas você só quer uma região:

```python
params = {
    "where": "1=1",
    "geometry": json.dumps({"xmin": ..., "ymin": ..., "xmax": ..., "ymax": ..., "spatialReference": {"wkid": 4326}}),
    "geometryType": "esriGeometryEnvelope",
    "inSR": 4326,
    "spatialRel": "esriSpatialRelIntersects",
    "outFields": "*",
    "f": "json",
}
```

Outros tipos de geometria aceitos: `esriGeometryPoint`, `esriGeometryPolyline`, `esriGeometryPolygon`. `wkid: 4326` é lat/lon simples (WGS84).

## Descoberta de serviços

Quando você tem um host, mas não sabe o caminho da camada:

- `<host>/arcgis/rest/services?f=json` — lista de pastas e serviços na raiz
- `<host>/arcgis/rest/services/<FOLDER>?f=json` — serviços dentro de uma pasta
- `<host>/arcgis/rest/services/<SERVICE>/FeatureServer?f=json` — camadas dentro de um serviço (cada uma tem um índice inteiro)

Rastreie o diretório uma vez, salve um snapshot dos schemas de campos e monte o scrape apontando para os índices específicos das camadas.

## Pegadinhas

- **`exceededTransferLimit: true`** na resposta significa que o servidor truncou o resultado. Você recebeu *algumas* features, mas não todas — continue paginando com `resultOffset`. Se `supportsPagination: false` nos metadados da camada, a única saída é dividir a cláusula `where` em fatias menores (ex.: por intervalo de datas ou faixas de `OBJECTID`).
- **`maxRecordCount` é imposto pelo servidor** (tipicamente 1000 ou 2000). Pedir `resultRecordCount=5000` limita silenciosamente ao máximo do servidor — sem erro, apenas menos linhas do que você pediu. Sempre leia os metadados da camada primeiro.
- **`returnGeometry=true` sai caro.** As respostas incham de 10 a 100x quando a geometria é incluída. Deixe `false`, a menos que você realmente precise do formato espacial.
- **Datas são em milissegundos epoch**, não segundos e não ISO. Use `datetime.fromtimestamp(value / 1000, tz=timezone.utc)`. Datas nulas podem vir como `0`, `-1` ou `null` real, dependendo da camada.
- **O case dos nomes de campos varia.** Algumas camadas usam `OBJECTID`, outras `objectid`, `Objectid`, `OID_`. Leia os metadados; não deixe fixo no código.
- **`where=1=1` pode ser rejeitado** em alguns serviços com validadores de query restritivos. Tente `where=OBJECTID>0` como alternativa.
- **Instâncias self-hosted atrás do ArcGIS Server (vs ArcGIS Online)** podem exigir um token de autenticação via `/arcgis/tokens/generateToken` mesmo para dados "públicos". Se você receber `{"error": {"code": 499}}`, o motivo é esse.
- **`f=geojson` não tem suporte universal** — instalações mais antigas do ArcGIS Server só emitem Esri JSON. Os dois são conversíveis, mas não idênticos (`attributes` do Esri JSON vira `properties` no GeoJSON; a codificação da geometria difere).

## Relacionados

- `geojson-bbox-map-portal.md` — portais de mapa não-Esri que parecem semelhantes à primeira vista, mas falam um protocolo customizado
- `../discovery/devtools-workflow.md` — encontrar a URL do FeatureServer quando apenas a interface do mapa está visível
- `../parsing/document-extraction.md` — quando o ArcGIS apenas hospeda uma camada com URLs de PDFs/documentos (comum para anexos de documentos)
