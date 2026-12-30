# Extração orientada por IA / LLM e scraping adaptativo

A maior mudança desde 2024: uma onda de ferramentas que (a) transformam páginas em **markdown pronto para LLM** para modelos downstream, (b) usam um **LLM na etapa de extração** para puxar dados tipados de HTML bagunçado, ou (c) **se autorreparam** quando a marcação de um site muda. Elas não substituem a escada de extração — você ainda quer o caminho mais barato até dados estruturados — mas mudam o que significa "último recurso" e são excelentes quando a marcação é caótica, pontual ou muda constantemente.

**Quando recorrer à extração com IA:**
- A marcação é inconsistente entre páginas ou **muda com frequência** (os seletores vivem quebrando).
- Você precisa de dados de *muitos sites com estruturas diferentes* e não consegue escrever um parser manual por site.
- Extração pontual / baixo volume em que engenhar um parser preciso custa mais do que uma passagem por LLM.
- Você está alimentando um **pipeline de RAG / LLM** e quer markdown limpo, não HTML bruto.

**Quando NÃO usar:** fontes de alto volume, estáveis e estruturadas (uma API documentada ou um endpoint JSON limpo). Passar por um LLM nesse caso só adiciona custo, latência e superfície de alucinação. Bronze-first continua valendo — **persista o HTML/markdown bruto antes de o LLM tocar nele**, para que a extração seja reexecutável e auditável.

---

## As ferramentas (2026)

### crawl4ai — crawler open-source pronto para LLM
- **O que é:** biblioteca Python self-hosted. Renderiza (Playwright por baixo dos panos), gera **markdown** limpo ajustado para LLMs, suporta estratégias de extração por CSS/XPath *e* baseadas em LLM, chunking e saída com schema. Um dos repositórios de scraping que mais crescem (~66k★).
- **Use quando:** você quiser controle total + zero custo por requisição de fornecedor, e tudo bem rodar/escalar navegadores por conta própria.
```python
import asyncio
from crawl4ai import AsyncWebCrawler

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url="https://example.com/article")
        print(result.markdown)        # LLM-ready markdown
        # result.extracted_content when an extraction_strategy is set
asyncio.run(main())
```

### firecrawl — API gerenciada, zero infraestrutura
- **O que é:** API hospedada (também self-hostable). Endpoints: **`/scrape`** (uma página → markdown/JSON), **`/crawl`** (site inteiro), **`/extract`** (orientado a schema, com LLM por trás). Lida com proxies, JS e anti-bot para você.
- **Use quando:** você quiser confiabilidade sem manter navegadores/proxies; volume baixo a médio em que créditos gerenciados vencem manter infraestrutura própria. Acima de alto volume, `crawl4ai` self-hosted costuma sair mais barato.
```python
from firecrawl import FirecrawlApp
app = FirecrawlApp(api_key="...")
doc = app.scrape_url("https://example.com", params={"formats": ["markdown", "json"]})
```

### scrapling — adaptativo, stealth-first, tudo-em-um (Python)
- **O que é (v0.4.x, ~67k★):** um único framework que vai de uma requisição → crawl completo. Três camadas de fetcher (`Fetcher` = HTTP+TLS impersonation, `StealthyFetcher` = Camoufox stealth com `solve_cloudflare=True`, `DynamicFetcher` = Playwright completo), **seletores adaptativos** que relocalizam elementos após um redesign (`auto_save=True` → `adaptive=True`), um spider no estilo Scrapy com pausa/retomada + roteamento multi-sessão, uma CLI e um **servidor MCP** embutido que pré-extrai conteúdo antes do LLM (menos tokens).
- **Use quando:** você quiser stealth + adaptatividade + parse em uma única dependência, e os seletores viverem quebrando — use via `scrapling.fetchers.Fetcher`.
- **Playbook completo: `reference/scrapling.md`** — mapeamento de fetcher para a escada de extração, API adaptativa, spider, CLI, MCP e pegadinhas.
```python
from scrapling.fetchers import Fetcher, StealthyFetcher
page = Fetcher.get("https://example.com", stealthy_headers=True)
rows = page.css(".product")                     # parsel-like, but adaptive-capable
hard = StealthyFetcher.fetch("https://cf-protected.com")   # Camoufox stealth path
```

### ScrapeGraphAI — LLM *durante* a extração
- **O que é:** você passa um prompt em linguagem natural + uma URL (ou HTML); ele usa um LLM (via pipeline em grafo) para retornar **JSON tipado e validado por schema** diretamente. Sem seletores.
- **Use quando:** a estrutura variar drasticamente e você preferir descrever o alvo ("pegue o nome do produto, preço e avaliação") em vez de escrever um parser.

### browser-use / stagehand / skyvern — agente LLM conduz o navegador
- **O que é:** um LLM planeja e executa ações no navegador (clicar, digitar, navegar) para alcançar e ler os dados. `browser-use` (Python) é a opção aberta mais popular; `stagehand` (Browserbase) e `skyvern` são irmãos.
- **Use quando:** o caminho até os dados exigir *raciocínio sobre a UI* (fluxos em várias etapas, layouts imprevisíveis). Mais lento e mais caro — último recurso de verdade, acima da automação headful.

---

## Como escolher entre elas

| Necessidade | Use |
|---|---|
| Markdown limpo para pipeline de RAG/LLM, self-hosted | **crawl4ai** |
| O mesmo, mas zero infra / anti-bot gerenciado | **firecrawl** |
| Stealth + parse adaptativo + crawl em uma única lib | **scrapling** |
| Descrever os dados em inglês, receber JSON tipado | **ScrapeGraphAI** (ou firecrawl `/extract`) |
| Navegação de UI em várias etapas que exige raciocínio | **browser-use / stagehand / skyvern** |
| Fonte de alto volume, estável e estruturada | **nenhuma das acima** — use a API / endpoint oculto (escada em `SKILL.md`) |

---

## O padrão genérico de extração com LLM (faça você mesmo)

Você nem sempre precisa de um framework. O padrão durável: **busque barato → reduza para markdown → passe no LLM com schema estrito → valide.**

```python
import curl_cffi.requests as cffi
from markdownify import markdownify           # or trafilatura for main-content extraction

html = cffi.get(url, impersonate="chrome").text
persist_bronze(url, html)                     # BRONZE FIRST — raw HTML to disk/S3

md = markdownify(html)                         # shrink tokens; keep structure
# Send `md` to the LLM with a JSON schema (structured output). Validate the result
# against the schema; on mismatch, retry. Store the LLM output as SILVER, never as bronze.
```

- **Corte tokens antes do modelo:** use `trafilatura`/`markdownify`/`selectolax` para remover navegação/boilerplate. O MCP do `scrapling` faz isso por você.
- **Force saída estruturada** (JSON schema / tool-call) e depois **valide** — nunca confie em texto livre de LLM como dado.
- **Custo e alucinação são reais.** Registre o gasto de tokens; faça auditoria por amostragem das extrações de LLM contra o bronze bruto.

---

## Pegadinhas

- **Bronze-first é inegociável aqui.** A saída do LLM/markdown é *silver*. Persista a resposta bruta primeiro para que uma mudança de prompt ou troca de modelo não force um novo crawl.
- **LLMs alucinam campos.** Valide contra schema; audite amostras contra a fonte; prefira parse determinístico quando a estrutura for estável.
- **Anti-bot continua valendo.** `crawl4ai`/`scrapling` renderizam navegadores reais (então herdam a história de stealth em `anti-bot/modern-stealth-browsers.md`); `firecrawl` resolve isso no servidor; `ScrapeGraphAI` precisa que *você* passe pelo bloqueio, a menos que você já entregue o HTML pronto.
- **Ponto de virada de custo entre gerenciado e self-host:** gerenciado (`firecrawl`) vence em volume baixo/médio; self-host (`crawl4ai`/`scrapling`) vence em escala, mas você assume proxies + disponibilidade.

---

## Relacionados

- `reference/libraries.md` — onde essas ferramentas ficam entre as bibliotecas de HTTP/parse/navegador
- `anti-bot/modern-stealth-browsers.md` — os motores de navegador que `crawl4ai`/`scrapling` controlam
- `reference/medallion-architecture.md` — HTML bruto = bronze, saída de LLM = silver
- `parsing/document-extraction.md` — fontes não-HTML (PDF/XLSX) em pipelines de LLM
