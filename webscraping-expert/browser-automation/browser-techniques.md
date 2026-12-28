# Técnicas de Automação de Navegador

Padrões avançados de Playwright para extração de dados quando HTTP puro falha.

---

## Técnica 1 — Network listener (capturar + replicar)

A técnica mais poderosa: deixe o navegador fazer as chamadas reais à API, capture-as e depois replique com `requests`. Você roda o navegador uma vez e extrai as chamadas para o trabalho em massa.

```python
from playwright.sync_api import sync_playwright, Response
import json, time

class NetworkListener:
    """Captures API responses during browser navigation."""

    def __init__(self, url_patterns: list[str]):
        self.patterns = url_patterns
        self.captured: list[dict] = []

    def _matches(self, url: str) -> bool:
        return any(p in url for p in self.patterns)

    def on_response(self, response: Response) -> None:
        if not self._matches(response.url):
            return
        if not response.ok:
            return
        ct = response.headers.get("content-type", "")
        if "json" not in ct:
            return
        try:
            self.captured.append({
                "url": response.url,
                "status": response.status,
                "headers": dict(response.headers),
                "body": response.json(),
            })
        except Exception:
            pass

    def run(self, target_url: str, wait_for: str | None = None) -> list[dict]:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            ctx = browser.new_context(
                user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
                viewport={"width": 1280, "height": 720},
                locale="en-US",
            )
            page = ctx.new_page()
            page.on("response", self.on_response)

            page.goto(target_url, wait_until="domcontentloaded")

            if wait_for:
                page.wait_for_selector(wait_for, timeout=15_000)
            else:
                page.wait_for_load_state("networkidle")

            # Scroll to trigger lazy loading
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            time.sleep(1.5)

            browser.close()

        return self.captured


# Usage: find what API calls are made
listener = NetworkListener(url_patterns=["/api/", "/graphql", "/data"])
calls = listener.run("https://site.com/dashboard")

for call in calls:
    print(call["url"])
    print(json.dumps(call["body"], indent=2)[:200])
```

---

## Técnica 2 — Request listener (capturar headers para replicação)

Quando você precisa replicar headers de autenticação ou ver a requisição completa, não apenas a resposta:

```python
from playwright.sync_api import sync_playwright, Request

def capture_request_details(target_url: str, api_pattern: str) -> list[dict]:
    captured = []

    def on_request(request: Request) -> None:
        if api_pattern not in request.url:
            return
        captured.append({
            "url": request.url,
            "method": request.method,
            "headers": dict(request.headers),
            "post_data": request.post_data,
        })

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.on("request", on_request)
        page.goto(target_url, wait_until="networkidle")
        browser.close()

    return captured

# Now you have everything needed to replicate with requests:
# - headers (incl. Authorization, Cookie, x-api-key)
# - POST body
# - exact URL with query params
details = capture_request_details("https://site.com", "/api/secure-data")
print(details[0]["headers"])
```

---

## Técnica 3 — Injeção de requisições no navegador

Use o contexto de `fetch` do navegador para fazer chamadas à API que exigem o estado de sessão do navegador (cookies, tokens embutidos no runtime JS):

```python
from playwright.sync_api import sync_playwright

def inject_fetch_in_browser(target_url: str, api_url: str) -> dict:
    """
    Navigate to target_url to establish session, then inject a fetch call
    to api_url from within the browser context (uses browser's cookies/tokens).
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Establish session
        page.goto(target_url, wait_until="networkidle")

        # Inject fetch call using browser's own session state
        result = page.evaluate(f"""
            async () => {{
                const r = await fetch('{api_url}', {{
                    headers: {{
                        'Accept': 'application/json',
                        'X-Requested-With': 'XMLHttpRequest',
                    }},
                    credentials: 'include',  // sends session cookies automatically
                }});
                return await r.json();
            }}
        """)

        browser.close()
        return result

data = inject_fetch_in_browser(
    "https://site.com/dashboard",
    "https://site.com/api/restricted-data?country=DE"
)
```

**Quando usar injeção vs. escuta (listening):**
- **Escutar** → você quer ver o que o site chama naturalmente
- **Injetar** → você conhece a URL da API, mas precisa dos cookies de sessão de um navegador ativo

---

## Técnica 4 — Iterar chamadas de API dentro da sessão do navegador

Quando você precisa paginar ou chamar muitas URLs, mas precisa permanecer dentro da sessão do navegador (tokens embutidos em JS que não podem ser extraídos):

```python
from playwright.sync_api import sync_playwright

COUNTRIES = ["DE", "FR", "NL", "BE", "AT"]

def batch_inject_fetches(base_url: str, api_template: str, params: list[str]) -> list[dict]:
    """
    Make multiple API calls from within one browser session.
    Use when the auth token lives only in JS memory (not in cookies).
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(base_url, wait_until="networkidle")

        results = []
        for param in params:
            url = api_template.format(param=param)
            result = page.evaluate(f"""
                async () => {{
                    const r = await fetch('{url}', {{credentials: 'include'}});
                    if (!r.ok) return null;
                    return r.json();
                }}
            """)
            if result:
                results.append({"param": param, "data": result})

        browser.close()
        return results

data = batch_inject_fetches(
    base_url="https://site.com/app",
    api_template="https://site.com/api/country/{param}/stats",
    params=COUNTRIES,
)
```

---

## Técnica 5 — Interceptação de rotas (modificar requisições em trânsito)

O Playwright consegue interceptar requisições de saída e modificá-las — útil para adicionar headers que o site normalmente adiciona via JS:

```python
from playwright.sync_api import sync_playwright

def fetch_with_modified_headers(url: str, extra_headers: dict) -> list[dict]:
    captured = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Intercept all API calls and add extra headers
        def handle_route(route, request):
            if "/api/" in request.url:
                route.continue_(headers={**dict(request.headers), **extra_headers})
            else:
                route.continue_()

        page.route("**/*", handle_route)

        def capture(response):
            if "/api/" in response.url and response.ok:
                try:
                    captured.append(response.json())
                except Exception:
                    pass

        page.on("response", capture)
        page.goto(url, wait_until="networkidle")
        browser.close()

    return captured
```

---

## Técnica 6 — Modo stealth (evitar detecção)

O Chromium headless tem sinais detectáveis (`navigator.webdriver`, plugins ausentes etc.), **mas o maior entregador em 2026 é o próprio protocolo de automação** — o Playwright padrão vaza o sinal `Runtime.enable` do CDP, então um Playwright "com stealth" ainda pode ser sinalizado *por ser Playwright*. Aplicar patches em propriedades do navigator (a abordagem antiga do `playwright-stealth`) não passa mais por anti-bots sérios.

**Use um driver nativamente stealth em vez de aplicar patches no Playwright padrão:**

```python
# Preferred for Cloudflare: patchright (Playwright fork, patches CDP leaks)
from patchright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=False)  # real Chrome → real TLS
    page = browser.new_context(locale="en-US").new_page()
    page.goto("https://heavily-protected-site.com")
```

```python
# Preferred for DataDome / behavioral: camoufox (Firefox fork, C-level fingerprint spoof)
from camoufox.sync_api import Camoufox
with Camoufox(headless=False, humanize=True, geoip=True) as browser:
    page = browser.new_page()
    page.goto("https://datadome-protected-site.com")
```

Todas as técnicas acima (network listener, interceptação de requisições/rotas, injeção) funcionam sem alterações no `patchright` e no `camoufox` — ambos são compatíveis com a API do Playwright. Guia completo de decisão (nodriver vs patchright vs camoufox, vazamento `Runtime.enable` do CDP, validação no CreepJS): **`../anti-bot/modern-stealth-browsers.md`**.

> Nota sobre legado: a API `stealth_sync(page)` do `playwright-stealth` foi substituída por uma classe `Stealth` nas versões recentes e está amplamente superada para alvos difíceis. O `undetected-chromedriver` agora é mantido como **`nodriver`**.

---

## Quando usar cada técnica

| Situação | Técnica |
|-----------|-----------|
| Não sabe quais APIs o site chama | Listener (Técnica 1) |
| Sabe a URL da API, precisa dos headers de autenticação | Request listener (Técnica 2) |
| Sabe a URL da API, precisa da sessão do navegador | Injeção no navegador (Técnica 3) |
| Precisa chamar muitas URLs na mesma sessão | Injeção em lote (Técnica 4) |
| Precisa adicionar headers às requisições do navegador | Interceptação de rotas (Técnica 5) |
| O site detecta headless | Modo stealth (Técnica 6) |
| Todas as opções acima falham | Proxies + modo headful (não-headless) |

---

## Modo headful (último recurso contra detecção)

Alguns sites detectam `headless=True` diretamente verificando resolução de tela, GPU ou comportamento específico do Chrome headless. Execute em modo headful (navegador visível real) como último recurso:

```python
browser = p.chromium.launch(
    headless=False,  # opens a real browser window
    slow_mo=100,     # adds 100ms delay between actions (more human-like)
)
```

Nota: o modo headful requer um display. Em um servidor: use `Xvfb` (framebuffer virtual) ou `xvfb-run python script.py`.
