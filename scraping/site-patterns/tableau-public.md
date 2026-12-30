# Dashboards Tableau Public / Tableau Server

Visualizações públicas do Tableau renderizam como um canvas sem DOM raspável, mas os dados são entregues como JSON sobre um protocolo interno bem definido. O truque é uma **passagem de bastão em duas fases**: inicialize uma sessão real em um navegador para obter a configuração + session id, e então acione a API de dados com um cliente leve. A biblioteca `tableauscraper` encapsula o protocolo; você fornece a sessão.

## Quando você vê isso

- URL em `public.tableau.com/views/<workbook>/<sheet>` ou um embed `<iframe>`/`<tableau-viz>` apontando para lá.
- A aba Network mostra requisições `…/bootstrapSession/sessions/<id>` e `…/sessions/<id>/commands/tabsrv/…`.
- Um script/elemento `tsConfigContainer` na página contendo um bloco JSON de configuração.
- O gráfico visível é um `<canvas>` — sem elementos de tabela para selecionar.

---

## Como funciona

1. O embed carrega e envia POST para **`/bootstrapSession/sessions/<sessionId>`**.
2. A resposta são **dois documentos JSON concatenados** prefixados por comprimentos em bytes: `<len>;{...info...}<len>;{...data...}`. O segundo documento guarda os dados iniciais da planilha (o "dataDictionary" + "presModel").
3. Interações adicionais (mudar um filtro, selecionar uma marca) enviam POST para `/sessions/<id>/commands/tabsrv/...` e retornam dados atualizados.

O `tableauscraper` fala tudo isso — mas precisa de um **session id + configuração ativos**, que você inicializa com um navegador real.

---

## Padrão — inicializar no navegador e passar o bastão ao tableauscraper

```python
import re, json
from playwright.sync_api import sync_playwright
from tableauscraper import TableauScraper

VIZ_URL = "https://public.tableau.com/views/<workbook>/<sheet>"

def bootstrap_and_scrape(viz_url: str):
    captured = {"bootstrap": None, "cookies": {}, "config": None}

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(locale="en-US", viewport={"width": 1400, "height": 900})
        page = ctx.new_page()

        # 1. Grab the bootstrapSession response
        def on_response(resp):
            if "bootstrapSession" in resp.url:
                captured["bootstrap"] = resp.text()
        page.on("response", on_response)

        page.goto(viz_url, wait_until="networkidle")

        # 2. Pull the viz config out of the DOM (holds session id, sheet id, api version)
        captured["config"] = page.evaluate(
            "() => { const el = document.querySelector('#tsConfigContainer'); return el ? el.textContent : null; }"
        )
        # 3. Carry the cookies over to the lightweight client
        captured["cookies"] = {c["name"]: c["value"] for c in ctx.cookies()}
        browser.close()

    # 4. Parse the dual-JSON bootstrap payload
    info, data = _split_bootstrap(captured["bootstrap"])

    # 5. Hand the live session to tableauscraper for filter-driven extraction
    ts = TableauScraper()
    ts.loads(viz_url)                       # or feed it the captured session/cookies
    workbook = ts.getWorkbook()
    for ws in workbook.worksheets:
        print(ws.name, ws.data.shape)       # each worksheet → a pandas DataFrame
    return workbook


def _split_bootstrap(text: str):
    """Bootstrap payload is `<len>;{json}<len>;{json}` — return (info, data) dicts."""
    m = re.match(r"(\d+);(.*)", text, re.S)
    # First length-prefixed doc, then the rest is the second length-prefixed doc.
    # Robust approach: read the integer, slice that many chars, repeat.
    def read_one(s):
        mm = re.match(r"(\d+);", s)
        n = int(mm.group(1)); start = mm.end()
        return s[start:start+n], s[start+n:]
    first, rest = read_one(text)
    second, _ = read_one(rest)
    return json.loads(first), json.loads(second)
```

## Iterando filtros (enumerar cada valor)

Toda a razão para manter a sessão ativa: mudar um filtro e reler. O `tableauscraper` expõe isso diretamente:

```python
ws = workbook.getWorksheet("Sheet 1")
filters = ws.getFilters()                          # discover filter columns + values
for value in filters[0]["values"]:                 # e.g. each store / category / year
    updated = ws.setFilter(filters[0]["column"], value)
    df = updated.getWorksheet("Sheet 1").data
    # ... collect df per filter value
```

É assim que você enumera cada valor de um filtro de dashboard (ex.: uma região, loja ou categoria por vez): inicialize uma vez, depois percorra o filtro lendo os dados de cada planilha.

---

## Pegadinhas

- **Session IDs expiram** — inicialize uma sessão nova a cada execução; não faça cache da sessão entre execuções.
- **O payload de bootstrap é um JSON duplo com prefixos de comprimento em bytes**, não um único objeto. Faça o parse lendo o comprimento, não dividindo por regex em `{`.
- **Headers `X-Tsi-Active-Tab` / api-version** podem ser necessários em requisições de comando — o `tableauscraper` os define, mas se você implementar manualmente, copie-os do bloco de configuração (`tsConfigContainer`).
- **Valores de filtro podem ser paginados/virtualizados** em dashboards enormes — leia o domínio completo do filtro no modelo de dados, não assuma que a primeira resposta lista todos.
- **Tableau Server (não público)** atrás de autenticação: inicialize após fazer login com o navegador e depois leve os cookies — mesma passagem de bastão.

---

## Relacionados

- `site-patterns/embedded-bi-dashboard.md` — Power BI / Looker / Metabase (stacks de BI irmãs)
- `browser-automation/browser-techniques.md` — mecânica de listener de rede + transferência de cookies
- `browser-automation/session-cache.md` — persistir a sessão coletada
- `discovery/har-driven-workflow.md` — capturar as requisições de bootstrap + comando
