---
name: webscraping-expert
description: Guia especializado de extração de dados e web scraping. Começa com um intake estruturado para entender o alvo. Sempre tenta o caminho mais barato primeiro (requisições HTTP → fingerprint de navegador → headless browser). Cobre impersonation de fingerprint TLS/HTTP (curl_cffi, primp, rnet), a stack moderna de stealth browsers (patchright, camoufox, nodriver), a matriz de fornecedores anti-bot (Cloudflare, DataDome, Kasada, Akamai) com bypass por fornecedor, resolução de CAPTCHA/Turnstile, redes de proxy e managed unblockers (Zyte API, Web Unlocker) com geo-targeting, extração de dados estruturados (JSON-LD/microdata/OpenGraph), extração adaptativa e orientada por IA/LLM (scrapling, crawl4ai, firecrawl), playbooks de stacks conhecidas (Next.js App Router/RSC, Tableau, OData, PX-Web, SDMX, ASP.NET, GraphQL, SPAs), injeção de requisições via navegador, interceptação de requisições ao vivo e padrões limpos de arquitetura OOP para scrapers e dados extraídos. Use sempre que o usuário quiser fazer scraping, raspar ou extrair dados de um site ou API (scrape/extract data from a website or API).
---

# Webscraping Expert

Uma abordagem estruturada e profissional para extração de dados. O objetivo é sempre o **caminho confiável mais barato** até os dados. Nunca pule para um navegador quando uma requisição HTTP simples resolve.

---

## Passo 0 — Intake (sempre rode isso primeiro)

Antes de escrever uma única linha de código, colete o contexto. O intake é **adaptado pelo nível de experiência** — pergunte o nível do usuário primeiro (Q1, sozinha) e depois siga o fluxo correspondente em `approach/`.

### Quando usar `AskUserQuestion` vs texto simples

`AskUserQuestion` (ou `ask_question` no Antigravity / ferramenta equivalente de pergunta interativa) renderiza uma caixa de opções clicáveis — UX muito melhor do que uma lista em markdown quando a resposta é discreta. **Use sempre que a pergunta tiver 2–4 respostas mutuamente exclusivas** para o usuário escolher (nível de experiência, ponto de partida de link a/b/c, auth sim/não/não-sei, formato de saída CSV/JSON/Excel/DB).

**Não use para:** respostas em texto livre (descrição dos dados, volume), envio de arquivos (upload de HAR), blocos colados (comando curl) ou qualquer coisa com múltiplos passos. Esses ficam como mensagens de texto simples.

Se `AskUserQuestion` não estiver disponível no cliente atual (alguns ambientes embarcados/CLI não têm), use como fallback uma lista numerada em markdown com as mesmas opções — todo prompt nesta skill traz as duas formas.

**Não pergunte sobre frequência / agendamento recorrente.** Execuções recorrentes dependem de infraestrutura (cron, Prefect, Airflow, GitHub Actions) que você não consegue configurar nem manter para o usuário. Construa o scraper como um script de execução única; o usuário agenda por conta própria.

### Q1 — Nível de experiência (sempre pergunte isso primeiro, sozinho)

**Preferido: use `AskUserQuestion`** para o usuário receber uma caixa de opções clicáveis. Parâmetros:

```
question: "Antes de começar, qual é a sua experiência com web scraping?"
header:   "Experiência"
options:
  - label: "Iniciante em scraping"
    description: "Primeira vez ou quase isso; prefere cada passo explicado."
  - label: "Alguma experiência"
    description: "Confortável com código e o básico de HTTP; defino termos específicos (curl, HAR, TLS, persisted queries) no caminho."
  - label: "Experiente"
    description: "Já usa o jargão no dia a dia; pode pular explicações."
```

**Fallback (quando `AskUserQuestion` não estiver disponível no cliente atual):** envie o mesmo conteúdo como mensagem simples:

```
Antes de começar, checagem rápida — qual é a sua experiência com web scraping?

1. **Iniciante em scraping** — primeira vez ou quase isso; prefere cada passo explicado.
2. **Alguma experiência** — confortável com código e o básico de HTTP; vou definir termos específicos (curl, HAR, TLS impersonation, persisted queries) no caminho — não se preocupe se alguns forem novos.
3. **Experiente** — já usa o jargão no dia a dia; pode pular explicações.
```

Aguarde a resposta antes de continuar.

### Direcione para o fluxo de intake correspondente

| Usuário escolhe | Carregue |
|---|---|
| "Iniciante em scraping" | `approach/new-to-scraping.md` — uma pergunta por mensagem, explicações em linguagem simples, passo a passo completo do DevTools para captura de HAR |
| "Alguma experiência" | `approach/some-experience.md` — todas as seis perguntas em uma mensagem com linhas curtas de contexto |
| "Experiente" | `approach/experienced.md` — todas as seis em um bloco direto, sem explicações |

Os três fluxos perguntam as mesmas seis coisas (URL, dados, volume, curl/HAR, auth, formato de saída) em profundidades diferentes. Não pule o intake — dois minutos aqui economizam horas no caminho errado.

---

## Contrato de saída — bronze primeiro, silver opcional

Todo scrape produzido por esta skill cai primeiro em uma **camada bronze (raw)**. Bronze significa: o que a fonte devolver, persistido como veio — payload completo, resposta HTML completa, nomes de colunas originais, datas como strings — mais metadados mínimos de captura (source, fetched_at, hash de conteúdo). Silver (limpo/tipado) e gold (analytics/agregações) são etapas seguintes explícitas, nunca passos silenciosos.

**Nunca transforme silenciosamente.** Quando o usuário disser "me dá X em CSV", entregue o CSV bronze: todas as colunas que a fonte expõe, sem renomear, sem campos derivados, sem parsear datas. Ele vai avisar se quiser mais.

### Quando perguntar sobre silver / gold

Controlado pelo nível de experiência do usuário (da Q1 do intake). **Não pergunte sobre silver durante o intake; só depois que o bronze for entregue e confirmado.**

| Nível | Política para oferecer silver/gold |
|---|---|
| **Iniciante em scraping** | Nunca pergunte. Entregue o bronze no formato escolhido. Pare. |
| **Alguma experiência** | Depois que o bronze for confirmado, ofereça **uma vez em uma única linha**: *"Quer que eu limpe e tipe isso — parsear datas, deduplicar, remover linhas vazias?"* Se disser não, pare. |
| **Experiente** | Depois que o bronze for confirmado, pergunte explicitamente: *"Bronze entregue. Quer silver (tipado/limpo) por cima? Ou gold (agregações, joins, métricas derivadas)?"* Alinhe o schema silver proposto antes de construir. |

Veja `reference/medallion-architecture.md` para o contrato completo — definições de camadas, por que bronze primeiro, schema mínimo de bronze e formato bronze por tipo de saída.

### Fechando toda execução — autocrítica + relatório de recon

Antes de declarar um scrape concluído, execute dois passos finais **nesta ordem**:

1. **Autocrítica** — checklist de cinco categorias (Gaps / Não validado / Premissas / Obsolescência / Recomendações). Veja `reference/self-critique.md`. A saída é calibrada pelo nível do usuário.
2. **Relatório de recon** — gere um único arquivo HTML autocontido em um **estilo monocromático limpo e neutro** resumindo a execução (8 seções, terminando com a autocrítica). Salve como `recon-report-<sanitized-domain>-<YYYY-MM-DD>.html` no diretório de trabalho do usuário e compartilhe o caminho. Veja `reference/recon-report.md` para a especificação completa, regras de identidade visual e boilerplate HTML.

O relatório de recon é o entregável de fechamento — o que o usuário realmente mostra para o time ou arquiva no projeto.

---

## A escada de extração (siga estritamente em ordem)

Nunca pule níveis sem tentar o anterior primeiro. Cada nível acima aumenta custo, complexidade e risco de ban.

```
Nível 1 — API direta ou download
  ↓ tente: API documentada, link de download em massa, portal de dados abertos
  ↓ custo: quase zero | risco de ban: nenhum

Nível 2 — API oculta replicada (requests)
  ↓ tente: engenharia reversa de XHR via DevTools, descoberta autônoma
  ↓ custo: baixo | risco de ban: baixo

Nível 3 — Impersonation de fingerprint de navegador (curl_cffi)
  ↓ tente: quando requests toma 403/bloqueio na camada TLS
  ↓ custo: baixo | risco de ban: baixo-médio

Nível 4 — Navegador com injeção de requisições
  ↓ tente: quando cookies/tokens expiram e precisam ser renovados via sessão real
  ↓ custo: médio | risco de ban: médio

Nível 5 — Headless browser + listener de rede
  ↓ tente: SPAs onde a API não é descoberta sem renderizar
  ↓ custo: alto | risco de ban: médio-alto

Nível 6 — Automação headless completa (Playwright/Selenium)
  ↓ tente: exige interações de clique para disparar o carregamento de dados
  ↓ custo: muito alto | risco de ban: alto

Nível 7 — Serviços anti-bot + proxies
  ↓ tente: o site continua bloqueando ativamente após tentativas anteriores
  ↓ custo: $$ | risco de ban: gerenciado
```

---

## Nível 1 — Descoberta autônoma

Antes de pedir qualquer coisa, gaste 5 minutos tentando encontrar os dados por conta própria. Veja `discovery/autonomous-discovery.md` para o checklist completo.

Versão rápida:
- `robots.txt`, `sitemap.xml` → caminhos de API expostos
- Teste `/api`, `/api/v1`, `/graphql`, `/openapi.json`
- `view-source:` → procure `__NEXT_DATA__`, `__INITIAL_STATE__`, JSON embutido
- **Dados estruturados** → `<script type="application/ld+json">`, `itemscope`, meta `og:` — dados que o site publica para SEO, muitas vezes o caminho mais barato (veja `parsing/structured-data.md`)
- Google dorks: `site:target.com filetype:csv`

---

## Nível 2 — API oculta replicada

Se você encontrou o endpoint via descoberta autônoma ou o usuário forneceu um curl:

```python
# Always start with a plain requests call
import requests

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://target-site.com/",
}

r = requests.get("https://api.target.com/data", headers=HEADERS, timeout=30)
r.raise_for_status()
data = r.json()
```

Se retornar 403 ou uma página do Cloudflare → vá para o Nível 3.

---

## Nível 3 — Impersonation de fingerprint de navegador (curl_cffi)

A maioria dos bloqueios 403 não é baseada em IP — são **bloqueios por TLS fingerprint**. A biblioteca `requests` do Python tem um handshake TLS característico (assinatura JA3/JA4) que os sites detectam. O `curl_cffi` resolve isso imitando o TLS fingerprint de um navegador real.

```python
from curl_cffi import requests  # drop-in replacement

# Use GENERIC ALIASES, not hardcoded old versions — they auto-select the newest
# profile your installed curl_cffi ships. A pinned "chrome124" goes stale and starts
# looking anomalous as real Chrome advances.
IMPERSONATE_PROFILES = [
    "chrome",    # newest Chrome — try first
    "safari",    # good for Apple-heavy sites
    "firefox",   # some sites allowlist Firefox but not unknown clients
]

def fetch_with_impersonation(url, **kwargs):
    for profile in IMPERSONATE_PROFILES:
        try:
            r = requests.get(url, impersonate=profile, timeout=30, **kwargs)
            if r.status_code == 200:
                return r
        except Exception:
            continue
    raise RuntimeError("All impersonation profiles failed")

r = fetch_with_impersonation("https://blocked-site.com/api/data")
```

Para alto throughput ou workloads async nativos, `primp` e `rnet` (escritos em Rust) igualam o fingerprinting do `curl_cffi` e rodam mais rápido. Veja `anti-bot/tls-http-clients.md` para o panorama completo de clientes.

**O que o curl_cffi realmente faz:**
- Envia o mesmo TLS ClientHello de um Chrome/Safari/Firefox real (casando cipher suites, extensões e valores GREASE)
- HTTP/2 com ordenação de frames de navegador real
- `Accept-Encoding`, `User-Agent` e ordem de headers compatíveis
- Sites usando Akamai Bot Manager, Cloudflare e PerimeterX checam a assinatura JA3/JA4 — isso passa por eles

**Quando ainda não é suficiente:**
- O site verifica sinais comportamentais (movimentos de mouse, padrões de clique) → precisa de Nível 4+
- O site exige um session cookie de um login anterior → precisa de Nível 4
- O site roda um JS challenge (DataDome/Kasada/Cloudflare-managed) → **TLS sozinho não vence; identifique o fornecedor primeiro** (`anti-bot/anti-bot-vendors.md`), depois use um stealth browser real ou um managed unblocker
- Desafio de CAPTCHA → precisa de Nível 7

Veja `anti-bot/browser-impersonation.md` para uso avançado (proxies + `curl_cffi`, configs TLS customizadas, ajustes de HTTP/2), `anti-bot/tls-http-clients.md` para alternativas mais rápidas (`primp`/`rnet`) e `anti-bot/anti-bot-vendors.md` para saber o que cada fornecedor exige.

---

## Nível 4 — Injeção de requisições via navegador

Use quando:
- O site exige session cookies válidos que só podem ser obtidos em um login de navegador real
- Você precisa disparar uma requisição em uma sessão real de navegador e depois replicá-la com `requests`
- O token/cookie rotaciona com frequência e precisa ser renovado periodicamente

**A técnica:** Abra um navegador real (Playwright), faça o login ou a navegação, intercepte o token/cookie da API dentro dessa sessão, extraia-o e use em um script simples com `requests` — sem precisar mais do navegador.

```python
from playwright.sync_api import sync_playwright
import requests

def get_auth_token_via_browser(login_url: str, username: str, password: str) -> dict:
    """Open browser, log in, steal the auth token, close browser."""
    captured = {}

    def intercept_response(response):
        # Capture the auth token from any JSON response containing it
        if "api/auth" in response.url or "token" in response.url:
            try:
                body = response.json()
                if "access_token" in body:
                    captured["token"] = body["access_token"]
                if "refresh_token" in body:
                    captured["refresh"] = body["refresh_token"]
            except Exception:
                pass

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # headful — avoids most bot checks
        ctx = browser.new_context()
        page = ctx.new_page()
        page.on("response", intercept_response)

        page.goto(login_url)
        page.fill("input[name='username']", username)
        page.fill("input[name='password']", password)
        page.click("button[type='submit']")
        page.wait_for_load_state("networkidle")

        # Also grab cookies
        captured["cookies"] = {c["name"]: c["value"] for c in ctx.cookies()}
        browser.close()

    return captured

# Now use the token in plain requests — no browser overhead
auth = get_auth_token_via_browser("https://site.com/login", "user", "pass")
session = requests.Session()
session.headers["Authorization"] = f"Bearer {auth['token']}"
session.cookies.update(auth["cookies"])

r = session.get("https://site.com/api/data")
```

**Por que isso importa:** O navegador roda uma vez (segundos), e toda a coleta em volume acontece via `requests` — de 10 a 100x mais rápido do que dirigir o navegador a cada requisição.

---

## Nível 5 — Headless browser + listener de rede

Use quando a API não é descoberta sem renderizar (o site monta as URLs de requisição dinamicamente a partir de estado JavaScript imprevisível).

**A técnica de escuta:** Em vez de tentar fazer engenharia reversa da API, deixe o navegador fazer as requisições reais e capture-as.

```python
from playwright.sync_api import sync_playwright
import json

def capture_api_calls(url: str, url_pattern: str) -> list[dict]:
    """
    Navigate to a page and capture all API responses matching a pattern.
    Returns a list of parsed JSON responses.
    """
    captured = []

    def on_response(response):
        if url_pattern in response.url and response.ok:
            ct = response.headers.get("content-type", "")
            if "json" in ct:
                try:
                    captured.append({
                        "url": response.url,
                        "data": response.json(),
                    })
                except Exception:
                    pass

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
            viewport={"width": 1280, "height": 720},
            locale="en-US",
        )
        page = ctx.new_page()
        page.on("response", on_response)

        page.goto(url, wait_until="networkidle")

        # Trigger any lazy-load / scroll-based loading
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(2000)

        browser.close()

    return captured

results = capture_api_calls("https://site.com/dashboard", "/api/metrics")
# Now inspect results[0]["url"] — replicate with requests
```

**Depois de capturar:** Inspecione as URLs e headers capturados. Na maioria dos casos você já consegue replicar direto com `requests` ou `curl_cffi`, sem precisar do navegador novamente para a extração em volume.

**Capturando também os headers da requisição** (para replicar auth):
```python
def on_request(request):
    if "/api/" in request.url:
        print(request.url)
        print(dict(request.headers))  # includes Auth headers, tokens, etc.

page.on("request", on_request)
```

Veja `browser-automation/browser-techniques.md` para padrões avançados (interceptação de rotas, modificação de requisições, injeção de chamadas fetch).

---

## Concorrência e multi-threading — sempre pergunte antes

**Nunca implemente concorrência sem perguntar explicitamente ao usuário:**

```
Posso extrair isso com requisições sequenciais (seguro, ~X min)
ou com multi-threading (X workers, ~X min).

Riscos de multi-threading:
  - O site pode detectar o pico e banir seu IP (temporária ou permanentemente)
  - Se houver ban, vamos precisar de proxies rotativos para continuar (~$X/GB ou $X/mês)
  - Alguns sites devolvem dados incorretos sob alta concorrência

Quer usar multi-threading?
Se sim — devo adicionar rotação de proxy como medida de segurança?
```

**Referência de custo de proxy para passar ao usuário:**

| Provedor | Tipo | Preço | Melhor para |
|----------|------|-------|-------------|
| Webshare | Datacenter rotativo | ~$2/GB ou $15/mo (2GB) | Testes, sites não hostis |
| Bright Data | Residential rotativo | ~$8–15/GB | Sites de alta segurança |
| Oxylabs | Residential | ~$8–15/GB | Escala + geo-targeting |
| IPRoyal | Residential | ~$7/GB | Intermediário, bom uptime |
| PacketStream | Residential | ~$1/GB | Opção econômica, qualidade menor |
| **Zyte API** | Managed unblocker (unificado) | ~$0.13/1k simples → $0.06/1k com commit | Preço por dificuldade; mais barato em sites fáceis |
| **Bright Data Web Unlocker** | Managed unblocker | ~$3/1k bem-sucedidas | Bloqueios duros; também tem Scraping Browser (CDP remoto) |
| Oxylabs Web Unlocker | Managed unblocker | ~$9.40/GB | Poucas páginas grandes |
| ScrapingBee / ZenRows | Gerenciado (browser) | ~$0.0025–0.004/req | Sites pesados de Cloudflare, sem setup |

**Managed unblockers** (Zyte API, Web Unlocker) recebem uma URL e devolvem HTML/JSON desbloqueado — escolhem o proxy, renderizam JS e resolvem o desafio internamente. São a resposta honesta para DataDome/Kasada/F5 e Cloudflare pesado quando você não quer manter navegadores por conta própria. Veja `networking/proxy-providers.md`.

Quando o usuário aprovar multi-threading:

```python
from concurrent.futures import ThreadPoolExecutor, as_completed
import time, random

class RateLimitedThreadPool:
    def __init__(self, max_workers: int = 10, min_delay: float = 0.3, max_delay: float = 0.8):
        self.max_workers = max_workers
        self.min_delay = min_delay
        self.max_delay = max_delay

    def run(self, fn, items: list) -> list:
        results = []
        with ThreadPoolExecutor(max_workers=self.max_workers) as ex:
            futures = {ex.submit(fn, item): item for item in items}
            for future in as_completed(futures):
                time.sleep(random.uniform(self.min_delay, self.max_delay))
                try:
                    results.append(future.result())
                except Exception as e:
                    print(f"Failed {futures[future]}: {e}")
        return results
```

---

## Proxies — setup, geo-targeting, rotação

### Intake de proxy — sempre pergunte antes de escrever código de proxy

Quando proxies forem necessários, pergunte:

```
Antes de configurar o proxy, preciso de algumas informações:

1. **Qual provedor você tem?**
   (Bright Data / Oxylabs / IPRoyal / Webshare / Smartproxy / outro)
   Se ainda não tem, posso recomendar um conforme a sua necessidade.

2. **Precisa de geo-targeting?**
   (ou seja, as requisições precisam parecer vir de um país específico?)
   Se sim — qual país ou países?

3. **Cole sua URI de proxy** (ou eu crio um .env com placeholders para você preencher):
   O formato geralmente é: http://user:pass@host:port
   Confira no painel do seu provedor a URI exata.
```

Em seguida gere um arquivo `.env` imediatamente — nunca coloque credenciais hardcoded:

```bash
# .env  (add to .gitignore — never commit this)
PROXY_URI=http://user:pass@proxy.provider.com:8080
PROXY_COUNTRY=DE        # leave empty if no geo-targeting needed
PROXY_TYPE=residential  # datacenter | residential | mobile
```

E carregue sempre das variáveis de ambiente no código:

```python
import os
from dotenv import load_dotenv  # pip install python-dotenv
load_dotenv()

PROXY_URI = os.getenv("PROXY_URI", "")
PROXY_COUNTRY = os.getenv("PROXY_COUNTRY", "")
```

### Tipos de proxy

| Tipo | IPs | Risco de detecção | Custo | Use quando |
|------|-----|-------------------|-------|------------|
| Datacenter | ~milhões | Alto (faixas de IP conhecidas) | Barato | Sites de baixa segurança, downloads em massa |
| Residential | IPs reais de ISP | Baixo | $$$ | Alta segurança, scraping com geo-targeting |
| Mobile 4G/5G | IPs de operadora | Muito baixo | $$$$ | Stealth máximo |
| ISP (residential estático) | IPs residential fixos | Baixo | $$ | Sessões que precisam de IP estável |

### Código de rotação por provedor

Sempre gere o código correspondente ao provedor do usuário — o formato da URI varia por provedor:

```python
import os
from dotenv import load_dotenv
load_dotenv()

# ── Bright Data ───────────────────────────────────────────────────────────────
def bright_data_proxy(country: str = "") -> str:
    user = os.environ["BRIGHTDATA_USER"]        # e.g. brd-customer-XXXXX-zone-ZONE
    pwd  = os.environ["BRIGHTDATA_PASS"]
    host = "zproxy.lum-superproxy.io:22225"
    if country:
        user += f"-country-{country.lower()}"
    return f"http://{user}:{pwd}@{host}"

# ── Oxylabs ───────────────────────────────────────────────────────────────────
def oxylabs_proxy(country: str = "") -> str:
    user = os.environ["OXYLABS_USER"]           # e.g. user_xxx
    pwd  = os.environ["OXYLABS_PASS"]
    suffix = f"_country-{country.upper()}" if country else ""
    return f"http://{user}{suffix}:{pwd}@pr.oxylabs.io:7777"

# ── IPRoyal ───────────────────────────────────────────────────────────────────
def iproyal_proxy(country: str = "") -> str:
    user = os.environ["IPROYAL_USER"]
    pwd  = os.environ["IPROYAL_PASS"]
    base = f"http://{user}:{pwd}@geo.iproyal.com:12321"
    return base + (f"?country={country.lower()}" if country else "")

# ── Webshare ──────────────────────────────────────────────────────────────────
def webshare_proxy() -> str:
    # Webshare rotating — no geo on basic plan
    return os.environ["PROXY_URI"]   # use raw URI from .env

# ── Smartproxy ────────────────────────────────────────────────────────────────
def smartproxy_proxy(country: str = "") -> str:
    user = os.environ["SMARTPROXY_USER"]
    pwd  = os.environ["SMARTPROXY_PASS"]
    suffix = f"-country-{country.lower()}" if country else ""
    return f"http://{user}{suffix}:{pwd}@gate.smartproxy.com:7000"

# ── Generic (any provider via .env URI) ───────────────────────────────────────
def generic_proxy() -> str:
    return os.environ["PROXY_URI"]

# Usage — pick the function matching the user's provider
PROXY = bright_data_proxy(country=os.getenv("PROXY_COUNTRY", ""))
proxies = {"http": PROXY, "https": PROXY}
```

### Proxy com geo-targeting (IP específico por país)

Vários provedores permitem escolher o país de saída pelo username:

```python
# Bright Data format
PROXY_TEMPLATES = {
    "DE": "http://user-country-de:pass@zproxy.lum-superproxy.io:22225",
    "FR": "http://user-country-fr:pass@zproxy.lum-superproxy.io:22225",
    "NL": "http://user-country-nl:pass@zproxy.lum-superproxy.io:22225",
}

# Oxylabs format
OXYLABS_PROXY = "http://user_country-DE:pass@pr.oxylabs.io:7777"

# Webshare format (datacenter, geo by endpoint)
WEBSHARE_PROXY = "http://user:pass@p.webshare.io:80"  # no geo, rotating
```

### Pool de proxies rotativos (manual)

```python
import random, requests
from typing import Optional

class ProxyPool:
    def __init__(self, proxies: list[str]):
        self.proxies = proxies
        self.failed: set[str] = set()

    def get(self) -> Optional[dict]:
        available = [p for p in self.proxies if p not in self.failed]
        if not available:
            return None
        proxy = random.choice(available)
        return {"http": proxy, "https": proxy}

    def mark_failed(self, proxy_url: str) -> None:
        self.failed.add(proxy_url)

pool = ProxyPool([
    "http://user:pass@proxy1:port",
    "http://user:pass@proxy2:port",
])

def fetch(url: str) -> dict:
    for _ in range(3):
        proxies = pool.get()
        try:
            r = requests.get(url, proxies=proxies, timeout=30)
            r.raise_for_status()
            return r.json()
        except requests.HTTPError as e:
            if e.response.status_code in (403, 429):
                pool.mark_failed(proxies["https"])
    raise RuntimeError(f"All proxies failed for {url}")
```

### curl_cffi + proxies

```python
from curl_cffi import requests

r = requests.get(
    "https://target.com/api",
    impersonate="chrome",
    proxies={"https": "http://user:pass@proxy.provider.com:8080"},
    timeout=30,
)
```

### Quando usar proxies

- Requisições sequenciais tomando 429 depois de N requisições → adicione proxy rotativo
- O site bloqueia sua faixa de IP (bloqueio de datacenter) → mude para residential
- Os dados têm restrição geográfica (conteúdo muda por país) → proxy com geo-targeting
- Alta concorrência necessária → pool de proxies evita detecção por IP único

---

## Orientação de DevTools (quando pedir, como pedir)

Veja `discovery/devtools-workflow.md` para o fluxo completo. Resumo:

**Gatilho:** Depois que 2-3 tentativas autônomas falharem, peça um curl do DevTools. Seja específico:

> "Na página consigo ver `[valor exato]`. Por favor:
> 1. DevTools (F12) → Network → ☑ Preserve log
> 2. Recarregue a página
> 3. Clique em 🔍 Search → cole `[valor exato]`
> 4. Clique com o botão direito na resposta JSON → Copy → Copy as cURL → cole aqui"

Nunca peça de forma genérica "abra o DevTools e copie uma requisição". Sempre ancore em um valor visível.

---

## Padrão de arquitetura de código

Todos os scrapers devem seguir esta estrutura OOP. Nada de scripts soltos (flat scripts).

```python
"""
{source_name} extractor — {what_it_extracts}.

Source: {URL}
Dataset: {dataset_name}
Dimensions: {D01, D04, etc. if applicable}
"""

from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator
import json, time, requests


# ── Data models ──────────────────────────────────────────────────────────────

@dataclass
class Record:
    country: str
    year: int
    value: float
    unit: str


# ── Extractor ─────────────────────────────────────────────────────────────────

class Extractor:
    BASE_URL = "https://api.target.com"
    TIMEOUT = 30

    def __init__(self, session: requests.Session | None = None):
        self.session = session or self._default_session()

    def _default_session(self) -> requests.Session:
        s = requests.Session()
        s.headers.update({
            "User-Agent": "Mozilla/5.0 ...",
            "Accept": "application/json",
        })
        return s

    def fetch_page(self, page: int) -> dict:
        r = self.session.get(
            f"{self.BASE_URL}/data",
            params={"page": page, "limit": 100},
            timeout=self.TIMEOUT,
        )
        r.raise_for_status()
        return r.json()

    def iter_records(self) -> Iterator[Record]:
        page = 1
        while True:
            data = self.fetch_page(page)
            for row in data["items"]:
                yield Record(
                    country=row["country"],
                    year=int(row["year"]),
                    value=float(row["value"]),
                    unit=row.get("unit", ""),
                )
            if not data.get("has_next"):
                break
            page += 1
            time.sleep(0.4)

    def extract(self) -> list[Record]:
        return list(self.iter_records())


# ── Storage ───────────────────────────────────────────────────────────────────

class Storage:
    def __init__(self, output_dir: Path):
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def write_raw(self, records: list[Record], filename: str) -> Path:
        path = self.output_dir / "raw" / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "_metadata": {
                "source": "target.com",
                "extracted_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "record_count": len(records),
            },
            "data": [r.__dict__ for r in records],
        }
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2))
        return path


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    extractor = Extractor()
    storage = Storage(Path("data/target"))
    records = extractor.extract()
    path = storage.write_raw(records, "data.json")
    print(f"Saved {len(records)} records → {path}")
```

**Regras:**
- Uma classe por responsabilidade: Extractor, Parser, Storage, (opcionalmente) Transformer
- Sem variáveis globais exceto constantes (ALL_CAPS)
- Todas as chamadas de rede passam pelo objeto `Session` — nunca `requests.get()` solto
- Lógica de retry no adapter da session, não nos métodos de fetch
- `dataclass` para tipos de registro — nada de dicts soltos circulando
- Type hints em todos os métodos públicos
- **Ressalva sobre `from __future__ import annotations`:** o template mostra isso, mas no Python 3.10+ a sintaxe nativa (`list[...]`, `X | None`) funciona sem esse import, e no 3.14 esse future import pode *quebrar* bibliotecas que fazem introspecção de anotações em runtime (dataclasses, pydantic, FastAPI, SQLAlchemy). Se o projeto alvo roda Python moderno ou usa essas bibliotecas, **remova o future import** e use anotações nativas.

---

## Padrão de documentação de dados

Todo dataset extraído deve ter um bloco `_metadata`:

```json
{
  "_metadata": {
    "source_name": "Target Site",
    "source_url": "https://target.com",
    "dataset_id": "source/dataset_name",
    "description": "One sentence describing what the data contains.",
    "dimensions_served": ["D01_grid_capacity"],
    "layer": "raw",
    "extraction_date": "2026-04-20",
    "extraction_method": "XHR API reverse-engineered from DevTools",
    "api_endpoint": "https://api.target.com/v1/data",
    "temporal_coverage": "2015 to 2025",
    "geographic_coverage": "27/27 EU member states",
    "update_frequency": "Annual",
    "license": "Free/Open",
    "quality_score": 4,
    "notes": "Any caveats, null handling, normalization applied.",
    "fields": {
      "country": "ISO alpha-2",
      "year": "Calendar year",
      "value": "Numeric value",
      "unit": "Unit of measure"
    }
  },
  "data": []
}
```

**Guia de quality score:**
- ★★★★★ (5) — Governo oficial ou organização internacional, EU27 completo, atualizações anuais
- ★★★★☆ (4) — Fonte confiável, lacunas pequenas, atualizações pouco frequentes
- ★★★☆☆ (3) — Boa fonte, lacunas relevantes ou atualizações irregulares
- ★★☆☆☆ (2) — Dados aproximados (proxy data), muito estimados ou cobertura parcial
- ★☆☆☆☆ (1) — Último recurso, metodologia questionável

---

## Higiene de requisições (sempre aplique)

```python
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Referer": "https://target-site.com/",
    "sec-ch-ua": '"Chromium";v="124", "Google Chrome";v="124", "Not-A.Brand";v="99"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"macOS"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
}
```

Sempre:
- Use `Session()` — persiste cookies entre requisições
- Defina `User-Agent` realista + headers de segurança
- `timeout=30` em toda chamada
- `raise_for_status()` imediatamente após a chamada
- Persista o JSON bruto em disco antes de parsear (trilha de auditoria)
- Adicione `time.sleep(random.uniform(0.3, 0.8))` entre requisições em loops

Nunca:
- Use `requests.get()` solto (sem session)
- Ignore respostas 429 (faça backoff e tente novamente)
- Faça parsing em memória sem salvar o bruto primeiro

---

## Caminho de escalonamento anti-bot

```
403 em requests simples
  → Adicione headers realistas + Referer

Ainda 403
  → Mude para curl_cffi com impersonate="chrome"

Cloudflare managed challenge ("Checking your browser...")
  → Navegador real (patchright, channel=chrome) → capture cf_clearance e reutilize no curl_cffi
  → investigue brechas de proteção (anti-bot/protection-gaps.md) antes de escalar para solução paga
  → OU managed unblocker (Zyte API / Bright Data Web Unlocker)
  (cloudscraper/FlareSolverr ficam atrás do Cloudflare atual — não comece por eles)

CAPTCHA (reCAPTCHA / hCaptcha / Turnstile)
  → Integração com API CapSolver / 2Captcha (Turnstile resolve em <3s)

Rate limit (429)
  → Adicione sleep entre requisições + respeite o header Retry-After

Ban de IP
  → Proxy datacenter rotativo (Webshare ~$2/GB)

Checagem de IP residential
  → Proxy residential (Bright Data / Oxylabs ~$8-15/GB)

Análise comportamental (movimentos de mouse, timing real)
  → camoufox (humanize=True) + proxy residential, OU patchright headful

DataDome / Kasada / PerimeterX / F5-Shape
  → investigue brechas de proteção (anti-bot/protection-gaps.md) antes de escalar para solução paga
  → TLS+proxy sozinho não passa por esses — stealth browser real + comportamento + IP residential,
    ou um managed unblocker. Identifique o fornecedor primeiro: anti-bot/anti-bot-vendors.md
```

**Antes de declarar um bloqueio intransponível, investigue as brechas.** Regras anti-bot se aplicam a rotas, não aos dados: variantes de sufixo/formato (`.js` primeiro, depois `.rss`/`.json` onde o site publica), os XHRs que uma página bloqueada chama, outros hosts e versões de API, feeds e exportações muitas vezes entregam os mesmos registros com uma regra mais fraca. Uma rota que o site não pretendia deixar pública precisa de aprovação do dono do projeto antes de ser usada. Veja `anti-bot/protection-gaps.md`. E nunca reporte um alvo como bloqueado sem a tabela de evidências em `discovery/exhaustion-checklist.md` — um agente reporta `stuck`, nunca `blocked`.

**Identifique o fornecedor antes de escalar** — cada um dá peso diferente a cada sinal, então a solução muda. E diferencie um **bloqueio WAF/IP** ("Sorry, you've been blocked") de um **JS challenge** ("Checking your browser"): o primeiro precisa de um *IP diferente*, o segundo precisa de um *navegador real*. Veja `anti-bot/anti-bot-vendors.md`.

---

## Arquivos HAR — melhores que curl

Quando um curl não basta (sessão em várias etapas, tokens de auth, muitas requisições), peça um HAR:

```
Por favor, exporte um arquivo HAR:
1. DevTools → Network → ☑ Preserve log
2. Interaja com a página (login, carregar dados, aplicar filtros)
3. Clique no ícone de download (↓) na barra de Network → "Export HAR (sanitized)..."
   (Se precisar preservar cookies/headers de auth brutos, clique com o botão direito na lista de requisições → "Save all as HAR with content")
4. Compartilhe o arquivo .har — consigo extrair todas as requisições, cookies e headers de auth dele
```

Um HAR contém: cada requisição/resposta, headers completos, corpos de resposta, cookies e timings. É estritamente mais informativo que um curl. Veja `discovery/har-parser.md`.

---

## Extrações retomáveis — nunca perca dados

Toda extração com >1 requisição deve:
- Gravar dados incrementalmente em `.jsonl` (um registro por linha, seguro para append)
- Salvar um `checkpoint.json` após cada item bem-sucedido
- Retomar do checkpoint ao reiniciar — nenhum dado é buscado de novo nem perdido
- Mostrar barra de progresso com taxa e ETA

Veja `reliability/resumable-extraction.md` para os padrões completos.

---

## Cache de sessão — cookies em JSON

Cookies de sessão vão em `raw/source/.session_cache.json` (no `.gitignore`). Nunca coloque credenciais hardcoded. O cache armazena cookies + headers de auth com um TTL. Ao expirar, coleta cookies novos via navegador automaticamente.

Veja `browser-automation/session-cache.md` para o padrão completo de coleta de cookies.

---

## Rate limit e detecção de ban

Antes de extrair em volume: teste a taxa segura com um teste de busca binária.

Quando for bloqueado, diagnostique o PORQUÊ antes de corrigir:
- **429** → rate limit — faça backoff, respeite `Retry-After`
- **403 + "your ip"** → ban de IP → salve o checkpoint, troque para proxy, retome
- **403 + "login"** → sessão expirada → renove o cache de cookies
- **Cloudflare JS challenge** → `curl_cffi` + proxy residential
- **CAPTCHA** → identifique o tipo, cheque suporte do solver, passe o orçamento ao usuário

Sempre pare e reporte ao usuário em bloqueios não retomáveis. Nunca falhe silenciosamente.

Veja `anti-bot/ban-detection.md`.

---

## Resolução de CAPTCHA

**Sempre identifique o tipo de CAPTCHA antes de recomendar um solver** — nem todas as plataformas suportam todos os tipos.

1. Peça ao usuário um screenshot do CAPTCHA
2. Identifique pelo visual + código-fonte da página (reCAPTCHA v2/v3/Enterprise, hCaptcha, Turnstile, Arkose, GeeTest v4, AWS WAF, DataDome)
3. Confira a tabela de compatibilidade em `anti-bot/captcha-solvers.md`
4. Passe a estimativa de custo ao usuário antes de implementar
5. Use CapSolver (baseado em IA, rápido, API compatível com 2Captcha) ou 2Captcha — código de integração completo em `anti-bot/captcha-solvers.md`. Tokens de Turnstile/DataDome são vinculados a IP+UA: resolva e reutilize a partir do mesmo IP de proxy + User-Agent.

---

## Extração de documentos (PDF, XLSX, CSV)

Para fontes baseadas em documentos:
1. Sempre tente download programático primeiro (`requests` → session → interceptação de clique no Playwright)
2. Se tudo falhar: `mkdir -p data/{source}/raw/source/documents/` → peça ao usuário para baixar lá
3. Gere `{filename}_INDEX.md` analisando o conteúdo antes de construir o extrator
4. Use `pdfplumber` → `camelot` → `pytesseract` nessa ordem para PDFs
5. Use `openpyxl` em streaming para XLSX

Veja `parsing/document-extraction.md`.

---

## Modo de gravação headful (último recurso absoluto)

Quando realmente não der para entender o padrão de requisições depois que todas as outras técnicas falharem, peça ao usuário para gravar a sessão:

```
Como último recurso, preciso que você grave o que acontece quando interage com o site.

1. Abra o Chrome → DevTools → Network → ☑ Preserve log
2. Navegue até os dados desejados, aplique todos os filtros, dispare todos os carregamentos
3. Exporte como HAR — clique no ícone de download (↓) na barra de Network → "Export HAR (sanitized)..."
   (Para cookies/headers de auth brutos, clique com o botão direito na lista de requisições → "Save all as HAR with content")

Com o HAR consigo ver exatamente quais requisições foram feitas e reconstruí-las.
```

Só recorra à automação headful (controlando um navegador real) se a análise do HAR ainda não revelar o padrão — é lenta, detectável e frágil.

---

## Estrutura da skill

A skill é organizada por domínio de problema. Cada pasta tem um `README.md` descrevendo seu escopo e listando os arquivos. Leia o README da pasta primeiro — ele aponta para o arquivo certo.

```
.
├── SKILL.md                ← este arquivo (orquestrador)
├── approach/               ← fluxos de intake por nível de experiência do usuário (controla Q2-Q7)
├── discovery/              ← como encontrar o que/onde fazer scraping
├── site-patterns/          ← playbooks para stacks conhecidas (ASP.NET, GraphQL, SPAs, Next.js RSC, Tableau, OData, PX-Web, …)
├── networking/             ← proxies (Zyte padrão), managed unblockers, geo, sticky sessions
├── anti-bot/               ← clientes TLS/HTTP, matriz de fornecedores, stealth browsers modernos, CAPTCHA, detecção de ban
├── browser-automation/     ← Playwright / patchright / camoufox quando só HTTP não basta
├── reliability/            ← concorrência, retomável, execuções idempotentes, retries
├── parsing/                ← dados estruturados (JSON-LD), extração de HTML / PDF / tabelas, schema drift
└── reference/              ← bibliotecas, extração com IA/LLM, antipadrões, arquitetura medallion, autocrítica
```

### Quando você precisar…

| Objetivo | Comece em |
|---|---|
| Rodar o intake | `approach/README.md` (escolha o fluxo correspondente ao nível de experiência do usuário) |
| Descobrir o que raspar em um alvo novo | `discovery/README.md` |
| Reconhecer uma stack de site conhecida | `site-patterns/README.md` |
| Configurar um proxy ou managed unblocker | `networking/proxy-zyte.md` (padrão), `networking/proxy-providers.md` |
| Diagnosticar um bloqueio / identificar o fornecedor anti-bot | `anti-bot/anti-bot-vendors.md`, `anti-bot/error-decoders.md` |
| Encontrar uma rota que o anti-bot não cobre | `anti-bot/protection-gaps.md` |
| Decidir se um alvo está realmente bloqueado | `discovery/exhaustion-checklist.md` (reporte `stuck` com evidências, nunca `blocked`) |
| Escolher um cliente de impersonation TLS/HTTP | `anti-bot/tls-http-clients.md` |
| Passar por um JS challenge com um stealth browser | `anti-bot/modern-stealth-browsers.md` |
| Controlar um navegador real (só quando necessário) | `browser-automation/README.md` |
| Extrair com IA / lidar com markup que muda | `reference/ai-extraction.md` |
| Escalar ou rodar com agendamento | `reliability/README.md` |
| Parsear os dados | `parsing/README.md` |
| Consultar um antipadrão / contrato medallion / checklist de autocrítica / especificação do relatório HTML de recon | `reference/README.md` |

### Convenções padrão

- **Proxy padrão:** Zyte — agora a **Zyte API** unificada (que substitui Smart Proxy Manager / Crawlera; o proxy Crawlera baseado em headers ainda funciona). Veja `networking/proxy-zyte.md` e `networking/proxy-providers.md`. Só sugira alternativas ao comparar ou quando a Zyte tiver uma lacuna documentada.
- **Impersonation TLS padrão:** `curl_cffi` com o alias genérico `impersonate="chrome"` (sempre a versão mais recente — nunca fixe uma versão antiga). Alternativas mais rápidas: `primp`/`rnet`. Veja `anti-bot/browser-impersonation.md`, `anti-bot/tls-http-clients.md`.
- **Stealth browser padrão:** `patchright` (`channel=chrome`) para Cloudflare; `camoufox` (`humanize=True`) para DataDome/comportamental. `playwright-stealth` foi substituído. Veja `anti-bot/modern-stealth-browsers.md`.
- **Extração com IA/adaptativa:** quando o markup for caótico ou mudar com frequência, considere `scrapling` (seletores adaptativos), `crawl4ai`/`firecrawl` (prontos para LLM) ou uma passada de LLM com schema — mas nunca por cima de APIs estruturadas/estáveis. Veja `reference/ai-extraction.md`.
- **Concorrência padrão:** pergunte primeiro. Depois que o usuário concordar: sessões `curl_cffi` por thread, ~10 workers. Veja `reliability/concurrency-curl-cffi.md`.
- **Reexecuções idempotentes:** carregue os IDs conhecidos na inicialização, pule antes de buscas caras; use hash de conteúdo para detectar mudanças. Veja `reliability/idempotent-runs.md`.

### Expandindo esta skill

Quando descobrir um novo padrão generalizável (novo provedor de proxy, nova stack de site, novo bypass anti-bot, nova biblioteca), coloque na pasta apropriada seguindo o esqueleto existente: **When you see this** → **How it works** → **Pattern / code** → **Gotchas** → **Related**. Nunca use nomes específicos de projetos ou clientes de fornecedores; reformule para a tecnologia subjacente. O `README.md` de cada pasta é o índice — mantenha-o atualizado.
