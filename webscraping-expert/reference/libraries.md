# Bibliotecas Python para Web Scraping

Referência abrangente para escolher a ferramenta certa. Ordenada por camada da stack.

## Clientes HTTP

### requests
- **Melhor para:** GET/POST simples, APIs JSON, scripts pequenos
- **Prós:** extremamente simples, onipresente, ótima documentação, `Session` para persistência de cookies
- **Contras:** apenas síncrono, sem HTTP/2, bloqueado por detecção avançada de bots (TLS fingerprint)
- **Padrão típico:**
  ```python
  import requests
  s = requests.Session()
  s.headers.update({"User-Agent": "Mozilla/5.0 ..."})
  r = s.get("https://api.example.com/data", params={"k": "v"}, timeout=30)
  r.raise_for_status()
  data = r.json()
  ```

### httpx
- **Melhor para:** código assíncrono, HTTP/2, recursos modernos
- **Prós:** APIs sync + async, HTTP/2, mesma interface do `requests`, pooling de conexões
- **Contras:** aquecimento ligeiramente mais lento que `requests`
- **Quando preferir:** requisições concorrentes, pipelines assíncronos, necessidade de HTTP/2
  ```python
  import httpx, asyncio
  async def fetch_all(urls):
      async with httpx.AsyncClient(http2=True, timeout=30) as c:
          return await asyncio.gather(*[c.get(u) for u in urls])
  ```

### aiohttp
- **Melhor para:** crawling de alta concorrência, websockets
- **Prós:** async maduro, usado no núcleo do Scrapy
- **Contras:** somente async, curva de aprendizado mais íngreme que `httpx`

### curl-cffi
- **Melhor para:** contornar bloqueios de TLS fingerprint (Akamai, Cloudflare JA3/JA4) — **o cliente padrão de impersonation**
- **Prós:** substituição direta do `requests`, imita TLS/HTTP2 de navegador real, lista mais ampla de perfis, sync + async
- **Contras:** binário maior
  ```python
  from curl_cffi import requests
  r = requests.get("https://blocked.example.com", impersonate="chrome")  # generic alias = newest profile
  ```
  Use aliases genéricos (`chrome`/`safari`/`firefox`), não uma versão antiga hardcoded. Detalhes completos: `anti-bot/tls-http-clients.md`.

### primp (em Rust, mais rápido)
- **Melhor para:** impersonation de alto throughput; API parecida com `requests`. Antes chamado `pyreqwest-impersonate`.
  ```python
  import primp
  r = primp.Client(impersonate="chrome_131", impersonate_os="macos").get(url)
  ```

### rnet (em Rust, async-native)
- **Melhor para:** crawlers assíncronos de alta concorrência que precisam de TLS impersonation + emulação de HTTP/2. Encapsula `wreq`/reqwest-impersonate.

### tls-client (Go, baixo nível)
- **Melhor para:** ajuste fino manual do fingerprint (ordem personalizada de ciphers/extensões) abaixo do que `curl_cffi` expõe.

### pyppeteer (descontinuada — use playwright)
### urllib3 (baixo nível, use requests/httpx por cima)

## Parse de HTML

### BeautifulSoup4
- **Melhor para:** parse de HTML/XML de uso geral, tolerante a HTML malformado
- **Backend:** use `lxml` para velocidade (`BeautifulSoup(html, "lxml")`)
- **Típico:**
  ```python
  from bs4 import BeautifulSoup
  soup = BeautifulSoup(html, "lxml")
  for a in soup.select(".product > a"):
      print(a["href"], a.text.strip())
  ```

### lxml
- **Melhor para:** parser mais rápido, suporte a XPath/XSLT
- **Quando preferir:** desempenho crítico, XML estruturado, necessidade de XPath
  ```python
  from lxml import etree, html
  tree = html.fromstring(html_text)
  prices = tree.xpath("//span[@class='price']/text()")
  ```

### parsel
- **Melhor para:** misturar XPath + CSS selector, usado pelo Scrapy
- **Interface:** `selector.css(...)`, `selector.xpath(...)`, encadeável

### selectolax
- **Melhor para:** 5-10x mais rápido que BeautifulSoup+lxml em HTML gigante
- **Quando preferir:** crawling de milhões de páginas, quando desempenho importa

## Automação de navegador

### Playwright (Python)
- **Melhor para:** SPAs, interação, interceptação de rede, padrão moderno
- **Prós:** async + sync, auto-wait, headless+headful, mock de rede, multi-navegador
- **Instalação:** `pip install playwright && playwright install chromium`
  ```python
  from playwright.sync_api import sync_playwright
  with sync_playwright() as p:
      browser = p.chromium.launch(headless=True)
      page = browser.new_page()
      page.goto("https://example.com")
      page.wait_for_selector(".data")
      html = page.content()
      # Intercept requests:
      # page.on("response", lambda r: ...)
      browser.close()
  ```
- **Stealth:** Playwright puro é detectável (vaza o sinal CDP `Runtime.enable`). Para sites protegidos, use a stack stealth moderna abaixo, não `playwright-stealth` (em grande parte superado).

### Navegadores stealth modernos (a stack de 2026)
- **`patchright`** — fork do Playwright que corrige vazamentos de CDP; `channel="chrome"` para TLS real. **O upgrade prático para Cloudflare** e o menor diff a partir de código Playwright existente.
- **`camoufox`** — fork do Firefox com spoofing de fingerprint em nível C + TLS real do Firefox. **Melhor contra DataDome / pontuadores comportamentais.**
- **`nodriver`** — sucessor do `undetected-chromedriver`; controla o Chrome diretamente via CDP (sem flag webdriver). Mais leve, mas sem simulação comportamental — apenas para alvos básicos ou sem WAF.
- Guia completo + quando usar: `anti-bot/modern-stealth-browsers.md`.

### Selenium
- **Melhor para:** bases de código legadas, quando o Playwright não suporta algo
- **Contras:** mais lento, mais boilerplate; `undetected-chromedriver` agora é mantido como **`nodriver`**.

### pyppeteer (DESCONTINUADA)
Use Playwright no lugar — mesmo DevTools Protocol, mas mantido.

## Frameworks de crawling

### Scrapy
- **Melhor para:** crawling estruturado em larga escala (10k+ páginas), múltiplos sites
- **Prós:** middleware embutido (retries, throttling, robots.txt), pipelines, spiders
- **Contras:** complexo para scrapes pontuais, exagero para <1000 páginas
- **Conceitos-chave:** `Spider`, `Item`, `Pipeline`, `Middleware`
  ```python
  import scrapy
  class MySpider(scrapy.Spider):
      name = "products"
      start_urls = ["https://example.com/catalog"]
      def parse(self, response):
          for p in response.css(".product"):
              yield {"name": p.css("h2::text").get(), "price": p.css(".price::text").get()}
          next_page = response.css("a.next::attr(href)").get()
          if next_page:
              yield response.follow(next_page, self.parse)
  ```

### crawlee-python
- **Melhor para:** alternativa moderna ao Scrapy com integração nativa ao Playwright
- **Prós:** async-first, mistura HTTP e navegador sem atrito

### scrapling (adaptativo, stealth-first) — ~67k★
- **Melhor para:** uma única lib que cobre HTTP → navegador stealth → crawl → parse, com **seletores adaptativos** que sobrevivem a redesigns, `solve_cloudflare=True`, HTTP/3, spider com pausa/retomada, CLI e servidor MCP. Três fetchers (`Fetcher`=HTTP+impersonation, `StealthyFetcher`=Camoufox, `DynamicFetcher`=Playwright). **Playbook completo: `reference/scrapling.md`.**

### crawl4ai / firecrawl (prontos para LLM)
- **crawl4ai** — open-source, self-hosted, página → markdown pronto para LLM + estratégias de extração com LLM (~66k★).
- **firecrawl** — API gerenciada (`/scrape` `/crawl` `/extract`); lida com proxies/JS/anti-bot. Veja `reference/ai-extraction.md`.

## Ferramentas anti-bot

| Ferramenta | O que faz | Quando |
|------|--------------|------|
| `curl-cffi` / `primp` / `rnet` | Imita fingerprints TLS/HTTP2 de navegador real | `requests` bloqueado na camada de rede — **tente primeiro** |
| `patchright` | Fork do Playwright; corrige vazamentos de CDP, TLS de Chrome real | Desafio JS da Cloudflare; upgrade a partir do Playwright |
| `camoufox` | Fork do Firefox; spoofing de fingerprint em nível C + TLS real do FF | DataDome / pontuadores comportamentais (alvos mais difíceis) |
| `nodriver` | Chrome direto via CDP, sem flag webdriver (sucessor do uc) | Alvos básicos/sem WAF, pegada mais leve |
| `CapSolver` / `2Captcha` | Resolve reCAPTCHA / hCaptcha / **Turnstile** / **DataDome** / AWS-WAF | Um CAPTCHA/token bloqueia você |
| Zyte API / Bright Data Web Unlocker / ZenRows | Desbloqueio totalmente gerenciado (proxy+navegador+CAPTCHA) | Alvos difíceis, orçamento de produção, sem infra para manter |
| `cloudscraper` / `FlareSolverr` | Solvers antigos de desafio JS da Cloudflare | **Defasados em 2026 — não comece por eles** |

## Bibliotecas de formatos especializados

| Formato | Lib | Observações |
|--------|-----|-------|
| JSON-stat 2.0 | `pyjstat` | Eurostat, Statistics Canada, etc. |
| SDMX | `sdmx1` | OECD, ECB, IMF |
| Tabelas em PDF | `tabula-py`, `pdfplumber`, `camelot` | Melhor caminho: tente `pdfplumber` primeiro, `camelot` para tabelas complexas, `tabula` como fallback |
| PDFs escaneados (OCR) | `pytesseract`, `ocrmypdf` | Instale o `tesseract` no sistema primeiro |
| XLSX | `openpyxl` (`read_only` para velocidade), `pandas.read_excel` | `read_only=True` faz streaming — essencial para arquivos de 100MB+ |
| CSV | stdlib `csv`, `pandas.read_csv` | Codificação: frequentemente `utf-8-sig` por causa de BOM |
| GraphQL | `gql` ou `requests.post` puro | `gql` adiciona introspecção de schema |
| gRPC/Protobuf | `grpcio`, `protobuf` | Raro em scraping público |

## Armazenamento de dados

- **JSON lines (.jsonl):** amigável para append, fácil para pipelines
- **Parquet:** comprimido, tipado, para datasets analíticos (`pyarrow`)
- **SQLite:** embutido, ótimo para deduplicação e consultas durante o scrape
- **DuckDB:** consultas analíticas rápidas sobre Parquet/CSV sem carregar tudo em memória

## Proxies

- **Residenciais (Bright Data, Oxylabs, IPRoyal):** IPs reais de ISP, difíceis de detectar, $$$
- **Datacenter (Webshare, ProxyMesh):** baratos, rápidos, frequentemente detectados
- **Rotativos (por requisição):** defina `proxies={"http": "http://user:pass@proxy:port"}`
- **Sessão sticky:** use o mesmo IP durante toda a sessão (importante para fluxos baseados em cookies)

## Testes e depuração

- **`requests-mock`:** mock de HTTP em testes
- **`responses`:** outra lib de mock de HTTP
- **`vcrpy`:** grava requisições reais e reproduz em testes
- **Playwright trace viewer:** `context.tracing.start()` → depuração visual do que aconteceu

## Mantenha simples

Para 90% dos trabalhos de scraping: **requests + BeautifulSoup** basta. Só escale quando esbarrar em um bloqueio real.
