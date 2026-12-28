# Portal de mapa GeoJSON com query de bbox

Uma interface de "buscar no mapa" pode expor uma API espacial customizada — por exemplo, um catálogo de locais exibido em um mapa Leaflet, Mapbox GL ou OpenLayers. O frontend envia os limites visíveis do mapa e os filtros selecionados, e recebe de volta features GeoJSON.

Se o alvo falar ArcGIS REST, consulte `arcgis-feature-server.md`. Esta página cobre APIs customizadas cujo schema de requisição precisa ser descoberto a partir do tráfego observado.

## Quando você vir isso

- Interações no mapa disparam requisições contendo uma bounding box geográfica.
- As respostas contêm features GeoJSON com `properties` e `geometry`.
- Mover o mapa (pan), dar zoom ou alterar um filtro muda as features retornadas.
- Nenhum caminho padrão do ArcGIS (`/arcgis/rest/services/...`) aparece nas requisições.

## Como funciona

O servidor retorna as features dentro do retângulo solicitado. Uma bounding box maior pode cobrir o dataset inteiro, mas pagination ou fatias espaciais menores ainda podem ser necessárias.

**O endpoint, as chaves da requisição e o campo `total` abaixo são ilustrativos.** Mapeie-os para a API observada antes de usar o código. O primeiro exemplo assume pagination por offset e um total preciso para a bounding box correspondente.

```python
import httpx

ENDPOINT = "https://locations.example.com/api/search"
WORLD_BBOX = {"west": -180, "south": -90, "east": 180, "north": 90}

def fetch_all(client: httpx.Client, page_size: int = 1000):
    offset = 0
    while True:
        response = client.post(
            ENDPOINT,
            json={"bbox": WORLD_BBOX, "offset": offset, "limit": page_size},
            timeout=120,
        )
        response.raise_for_status()
        payload = response.json()
        features = payload["features"]
        if not features and offset < payload["total"]:
            raise RuntimeError("Pagination stopped before the reported total")
        yield from features
        offset += len(features)
        if offset >= payload["total"]:
            return
```

Verifique dois comportamentos antes de confiar em uma única bounding box ampla:

1. **Limites de resultados.** Compare o total reportado com as features realmente retornadas. Se a API ignorar a pagination, subdivida os limites em vez disso.
2. **Clustering (agrupamento).** Em níveis de zoom amplos, algumas APIs retornam agregados em vez de locais individuais. Use limites menores e confirme que a resposta contém registros individuais.

## Fallback de quadtree com bbox

Quando a pagination não estiver disponível, subdivida recursivamente a bounding box até que cada resposta contenha todas as features correspondentes. Este exemplo ilustrativo assume um `total` preciso para cada caixa; sem essa contagem, estabeleça outra forma de detectar truncamento antes de tratar uma fatia como completa.

```python
def quadtree_fetch(client, bbox: dict, cap: int = 5000, max_depth: int = 16):
    response = client.post(
        ENDPOINT,
        json={"bbox": bbox, "offset": 0, "limit": cap},
        timeout=120,
    )
    response.raise_for_status()
    payload = response.json()
    features = payload["features"]
    if payload["total"] <= len(features):
        yield from features
        return
    if max_depth <= 0:
        raise RuntimeError("Spatial slices remain truncated; another extraction path is needed")

    midx = (bbox["west"] + bbox["east"]) / 2
    midy = (bbox["south"] + bbox["north"]) / 2
    for west, south, east, north in [
        (bbox["west"], bbox["south"], midx, midy),
        (midx, bbox["south"], bbox["east"], midy),
        (bbox["west"], midy, midx, bbox["north"]),
        (midx, midy, bbox["east"], bbox["north"]),
    ]:
        sub = {"west": west, "south": south, "east": east, "north": north}
        yield from quadtree_fetch(client, sub, cap, max_depth - 1)
```

Deduplique as features por um ID estável no final — features em fronteiras compartilhadas podem retornar duas vezes. Se muitos registros compartilharem a mesma localização, a divisão espacial sozinha pode nunca evitar o limite; use outro filtro ou um endpoint em massa.

## Descobrindo o schema da requisição

Capture as requisições do mapa em um HAR e compare os bodies antes e depois de mover o mapa, dar zoom e alterar filtros. Identifique quais valores descrevem limites, pagination e filtros. Preserve os nomes e formatos observados no alvo atual em vez de copiar o schema de outro site.

```bash
# Inspect a few POST bodies from a local capture.
python3 -c "import json,sys; r=json.load(open(sys.argv[1])); \
  print(json.dumps([e['request']['postData'] for e in r['log']['entries'] \
                    if e['request']['method']=='POST' and 'postData' in e['request']][:3], indent=2))" capture.har
```

## Pegadinhas

- **Ordem das coordenadas:** GeoJSON usa `[longitude, latitude]`; confirme a ordem das coordenadas da requisição contra um ponto conhecido.
- **Projeção:** Verifique o sistema de referência de coordenadas antes de montar os limites. Transforme as coordenadas quando a API usar um sistema projetado.
- **Truncamento:** Uma resposta bem-sucedida não garante completude. Valide contagens e pagination, e inspecione se os resultados estão agrupados (clustered).
- **Formatos de filtro:** Derive formatos de data e número das requisições observadas; não presuma unidades ou serialização.
- **Pagination:** Confirme que alterar o offset realmente muda os registros retornados antes de confiar nisso.
- **Autenticação e throttling:** Leve adiante o estado de sessão exigido pela requisição observada e respeite os rate limits do alvo.

## Relacionados

- `arcgis-feature-server.md` — APIs Esri ArcGIS documentadas
- `../discovery/har-driven-workflow.md` — recuperar um endpoint e seu schema de requisição a partir de uma sessão
- `spa-frameworks.md` — descoberta de API para interfaces de mapa renderizadas por uma SPA
