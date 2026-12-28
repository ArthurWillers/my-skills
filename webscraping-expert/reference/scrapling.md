# Scrapling — o framework tudo-em-um adaptive/stealth

O Scrapling (D4Vinci, BSD-3, ~67k★, v0.4.x) é incomum: uma **única biblioteca que cobre toda a escada de extração** — HTTP rápido com impersonação TLS, navegador stealth que resolve Cloudflare, automação completa com Playwright, spider estilo Scrapy, CLI e servidor MCP — além de **seletores adaptive que sobrevivem a redesigns de sites**. Vale a pena conhecê-lo bem porque ele condensa grande parte da escalada que esta skill descreve em uma única dependência com uma API consistente.

**Instalação:**
```bash
pip install "scrapling[fetchers]"   # parser + fetchers
scrapling install                    # download the browsers (once)
pip install "scrapling[ai]"          # + MCP server
pip install "scrapling[shell]"       # + interactive CLI shell
pip install "scrapling[all]"         # everything
```

---

## Os fetchers mapeiam diretamente na escada

O Scrapling expõe três níveis de fetcher (cada um com uma variante `Session` e `Async*Session`). Escolha pelo custo, exatamente como na escada do SKILL.md:

| Scrapling | Nível na escada | Quando usar |
|---|---|---|
| `Fetcher` / `FetcherSession` | L2–L3 (HTTP + impersonação TLS) | APIs simples/JSON e HTML estático; suporta `impersonate=` e **`http3=True`** |
| `StealthyFetcher` / `StealthySession` | L5–L6 (navegador stealth) | Barreiras Cloudflare/comportamentais — **`solve_cloudflare=True`** embutido (baseado em Camoufox) |
| `DynamicFetcher` / `DynamicSession` | L6 (Playwright completo) | SPAs pesadas em JS que exigem cliques/renderização |

```python
from scrapling.fetchers import Fetcher, StealthyFetcher, DynamicFetcher

# L2–L3: fast HTTP with a real browser TLS fingerprint (+ HTTP/3)
page = Fetcher.get("https://api.example.com/items",
                   impersonate="chrome", stealthy_headers=True, http3=True)

# L5–L6: stealth browser that clears Cloudflare Turnstile/interstitial itself
page = StealthyFetcher.fetch("https://cf-protected.com",
                             headless=True, solve_cloudflare=True, network_idle=True)

# L6: full browser automation
page = DynamicFetcher.fetch("https://spa.example.com", network_idle=True, disable_resources=False)
```

Todo fetch retorna uma `Response` parseável — a mesma API de seletores independentemente do nível, então escalar de HTTP para stealth não muda seu código de parsing.

---

## Seletores adaptive — o recurso principal

O motivo para recorrer ao Scrapling em vez de parsel puro: ele consegue **relocalizar elementos depois que o markup do site muda.** Na primeira execução você salva um fingerprint estrutural; em execuções futuras ele reencontra o elemento por similaridade mesmo que classes ou posições tenham mudado.

```python
# First run — store the pattern
products = page.css(".product-card", auto_save=True)

# Later run, after the site redesigned its classes — relocate by stored fingerprint
products = page.css(".product-card", adaptive=True)   # still finds them

# Or expand from one known-good element to its siblings
first = page.css(".product-card")[0]
rest  = first.find_similar()                            # all structurally-similar elements
```

Essa é a resposta durável para a degradação de seletores — combine-a com a regra bronze primeiro da skill (persistir o HTML bruto) e você terá um scraper que tanto sobrevive a redesigns *quanto* pode ser reexecutado contra o bronze antigo.

---

## API de parsing (estilo parsel, com extras)

```python
page.css(".quote .text::text").getall()      # CSS + ::text / ::attr() pseudo-elements
page.xpath('//span[@class="text"]/text()').getall()
page.find_all("div", class_="quote")          # BeautifulSoup-style
page.find_by_text("Login", tag="button")      # text search
# Navigation: element.parent, .next_sibling, .below_elements(), .find_similar()
```

Desempenho: no mesmo nível de Parsel/Scrapy e aproximadamente **~800× mais rápido que BeautifulSoup+lxml** em árvores grandes — ou seja, não há penalidade de velocidade pelos recursos extras.

---

## Framework de spider (quando é crawl, não um fetch)

Um spider no estilo Scrapy sem a cerimônia do Scrapy, com duas coisas que o Scrapy torna difíceis: **roteamento multi-sessão** (enviar URLs difíceis para uma sessão stealth e as fáceis para HTTP) e **pausar/retomar**.

```python
from scrapling.spiders import Spider, Request, Response
from scrapling.fetchers import FetcherSession, AsyncStealthySession

class MySpider(Spider):
    name = "mine"
    start_urls = ["https://example.com/"]
    concurrent_requests = 10
    robots_txt_obey = True

    def configure_sessions(self, manager):
        manager.add("fast", FetcherSession(impersonate="chrome"))
        manager.add("stealth", AsyncStealthySession(headless=True), lazy=True)

    async def parse(self, response: Response):
        for link in response.css("a::attr(href)").getall():
            sid = "stealth" if "protected" in link else "fast"
            yield Request(link, sid=sid, callback=self.parse)
        yield {"title": response.css("h1::text").get()}

result = MySpider(crawldir="./crawl_data").start()   # Ctrl+C to pause; rerun same crawldir to resume
result.items.to_jsonl("out.jsonl")
```

- `crawldir=` oferece **pausa/retomada graciosa** — alinhado com `reliability/resumable-extraction.md`.
- `spider.stream()` entrega itens em tempo real.
- Throttling por domínio embutido, `robots_txt_obey` e cache em disco em modo de desenvolvimento.

---

## Conveniências de rede

- **`ProxyRotator(strategy="cyclic")`** ou rotação customizada; sobrescrita de proxy por requisição em qualquer sessão.
- **Bloqueio de anúncios/rastreadores** (~3,500 domínios conhecidos) e bloqueio arbitrário de domínios nos fetchers de navegador — reduz banda e ruído.
- Opção de **DNS-over-HTTPS** (roteia DNS via Cloudflare DoH) para evitar vazamento de DNS ao usar proxies.

---

## CLI — extração sem código e conversão de curl

```bash
scrapling shell        # IPython shell with Scrapling loaded; converts a pasted curl → Scrapling request
scrapling extract get           'https://example.com' out.md
scrapling extract fetch         'https://example.com' out.md --css-selector '#products' --impersonate chrome
scrapling extract stealthy-fetch 'https://cf-demo.com' out.html --css-selector 'a' --solve-cloudflare
```
Saída pela extensão: `.txt` (texto), `.md` (markdown), `.html` (bruto). A conversão de curl→requisição do `scrapling shell` é um atalho rápido para o fluxo "Copy as cURL" do DevTools em `discovery/`.

## Servidor MCP — Scrapling como ferramenta de IA

```bash
pip install "scrapling[ai]"
```
Expõe o Scrapling para clientes LLM (Claude, Cursor, …) como um servidor MCP que **pré-extrai o conteúdo direcionado antes que ele chegue ao modelo** — a página é reduzida primeiro à fatia relevante, cortando tokens e custo. Essa é a forma mais limpa de conectar scraping a um agente sem despejar páginas inteiras no contexto. Veja `reference/ai-extraction.md` para o panorama mais amplo de extração com IA.

---

## Quando usar Scrapling vs. a stack à la carte

- **Escolha o Scrapling** quando: o markup sofre drift (seletores adaptive), você quer uma única biblioteca cobrindo HTTP→stealth→crawl, precisa resolver Cloudflare sem montar um solver separado, ou está expondo scraping para um agente LLM (MCP).
- **Fique no à la carte** (`curl_cffi` + `parsel`, ou `patchright`/`camoufox` diretamente) quando: o alvo é estável e estruturado (sem necessidade de adaptatividade), você já tem um pipeline funcionando, ou quer controle fino sobre a engine stealth exata e o fingerprint.

## Pontos de atenção

- **`solve_cloudflare` não faz mágica** — ele resolve Turnstile/interstitial, não um bloqueio duro de WAF/IP. Se você está recebendo "Sorry, you've been blocked", isso é no nível de IP (veja `anti-bot/anti-bot-vendors.md`) — adicione um proxy residencial, o Scrapling não resolve isso.
- **Os navegadores precisam ser instalados** (`scrapling install`) para os fetchers stealth/dinâmico; o `pip install scrapling` base inclui apenas o parser.
- **Bronze primeiro continua valendo.** Seletores adaptive reduzem quebras, mas não substituem persistir a resposta bruta — salve o HTML/JSON e depois faça o parse.
- **HTTP/3** (`http3=True`) é uma vantagem real sobre a maioria dos clientes Python (veja `anti-bot/tls-http-clients.md`) — útil quando um site se comporta de forma diferente sobre h3.
- Licenciado para uso educacional/pesquisa — respeite os Termos de Uso (ToS) do alvo e a legislação local, como em qualquer scraper.

---

## Relacionados

- `reference/ai-extraction.md` — Scrapling entre crawl4ai / firecrawl / ScrapeGraphAI; quando a extração com IA faz sentido
- `anti-bot/modern-stealth-browsers.md` — Camoufox (base do `StealthyFetcher`) vs patchright vs nodriver
- `anti-bot/anti-bot-vendors.md` — onde `solve_cloudflare` ajuda e onde não ajuda
- `anti-bot/tls-http-clients.md` — impersonação + HTTP/3 do `Fetcher` no contexto de curl_cffi/primp/rnet
- `reliability/resumable-extraction.md` — a mesma disciplina de pausar/retomar que `crawldir` entrega
