# Navegadores stealth modernos (nodriver / patchright / camoufox)

`playwright-stealth` e `undetected-chromedriver` são a velha guarda. Ambos ainda funcionam contra defesas fracas, mas contra anti-bots da era 2026 (Cloudflare managed challenge, DataDome, Kasada) eles são detectados cada vez mais. A stack atual consiste em três ferramentas com abordagens fundamentalmente diferentes. Escolha com base *no que o alvo verifica*, não por hábito.

> Nota: a antiga API `stealth_sync(page)` / `stealth_async(page)` do `playwright-stealth` foi substituída por uma classe `Stealth` (`Stealth().apply_stealth_sync(page)`) nas versões recentes. Se você vir `stealth_sync` em código antigo, está obsoleto. Prefira as ferramentas abaixo para alvos difíceis.

---

## Por que headless é pego: o vazamento de `Runtime.enable` no CDP

O sinal de detecção moderno mais importante não é `navigator.webdriver` (todo mundo corrige isso). É o **próprio protocolo de automação**.

Playwright/Puppeteer/Selenium controlam o Chrome pelo **Chrome DevTools Protocol (CDP)**. Para receber eventos de contexto de execução, eles chamam `Runtime.enable`, o que é observável pelo JavaScript da página (perturba stack traces de erro e o comportamento do console de forma detectável). Scripts anti-bot sondam exatamente isso. Portanto, um Playwright "com stealth" ainda pode ser marcado **porque é Playwright**, não importa quantas propriedades de `navigator` você falsifique.

As três ferramentas modernas respondem a isso de formas diferentes:

| Ferramenta | Abordagem para o problema do CDP | Navegador base |
|---|---|---|
| **nodriver** | Sem camada do Playwright/Selenium — controla o Chrome real diretamente via CDP, evita as chamadas que vazam | Chromium |
| **patchright** | Fork do Playwright que *corrige* os vazamentos (suprime o `Runtime.enable` observável, fecha outros indícios de CDP), `channel=chrome` para TLS real do Chrome | Chromium |
| **camoufox** | Motor totalmente diferente — um fork do Firefox com spoofing compilado no nível de C | Firefox |

---

## nodriver — CDP direto, menor pegada de memória

Sucessor oficial do `undetected-chromedriver` (mesmo autor, `ultrafunkamsterdam`). Abre um Chrome real e fala CDP diretamente — **sem WebDriver, logo sem `navigator.webdriver` e sem nenhum dos indícios de CDP do Playwright.**

```python
import nodriver as uc

async def main():
    browser = await uc.start(headless=False)
    page = await browser.get("https://target.com")
    await page.select("div.data", timeout=15)
    html = await page.get_content()
    await browser.stop()

uc.loop().run_until_complete(main())
```

- **Melhor para:** alvos com WAF básico ou sem WAF ativo, onde você só precisa de execução real de JS sem o fingerprint do Playwright. Menor consumo de memória entre os três.
- **Ponto fraco:** **não** simula movimento de mouse, rolagem nem cadência de digitação. Contra DataDome, Akamai Bot Manager ou PerimeterX — que pontuam comportamento — ele é bloqueado rápido. Adicione interação parecida com humana por conta própria ou use camoufox.
- `zendriver` é um fork mantido pela comunidade caso o nodriver estagne.

## patchright — o upgrade prático do Playwright

Um fork drop-in do Playwright (Python **e** Node) que corrige os sinais conhecidos de vazamento de CDP na inicialização. Se você já tem código Playwright, este é o menor diff para obter um ganho real de stealth.

```python
# pip install patchright && patchright install chromium
from patchright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=False)  # real Chrome → real TLS
    ctx = browser.new_context(locale="en-US", viewport={"width": 1280, "height": 800})
    page = ctx.new_page()
    page.goto("https://target.com", wait_until="networkidle")
    # ... same Playwright API you already know
    browser.close()
```

- **Melhor para:** sites protegidos pela Cloudflare e qualquer equipe que já usa Playwright. Use `channel="chrome"` (Chrome real instalado), não o Chromium embutido, para que o fingerprint TLS seja genuíno.
- Mantém a API idêntica à do Playwright — tudo em `browser-automation/browser-techniques.md` (listener de rede, injeção de requisições, interceptação de rotas) funciona sem alterações.
- **Boa escolha quando você precisa baixar um arquivo protegido pela Cloudflare** (ex.: um XLSX atrás de um challenge JS) via `expect_download()`.

## camoufox — fork do Firefox para os alvos mais difíceis

Um build anti-detecção do Firefox com spoofing de canvas/WebGL/navigator/screen feito no **nível de C++** (não JS injetado, logo não há shim JS para detectar). Ele apresenta um fingerprint genuinamente legítimo do Firefox porque *é* o Firefox com componentes internos modificados. Driver compatível com Playwright.

```python
# pip install camoufox[geoip]
from camoufox.sync_api import Camoufox

with Camoufox(headless=False, humanize=True, geoip=True) as browser:
    page = browser.new_page()
    page.goto("https://hard-target.com")
    page.wait_for_selector(".data")
    html = page.content()
```

- **Melhor para:** o fingerprinting mais rigoroso (especialmente DataDome — o camoufox teve sucesso onde o patchright falhou). `humanize=True` adiciona movimento de cursor parecido com humano; `geoip=True` alinha o locale/timezone falsificado com o IP de saída do seu proxy.
- **Ponto fraco:** o Firefox tem fatia menor no mundo real do que o Chrome, então um UA de Firefox é um pouco mais "notável" em sites dominados por Chrome — mas um fingerprint *real* de Firefox sempre vence um *falso* de Chrome.
- **Wrapper de nível mais alto:** o `StealthyFetcher` do Scrapling usa Camoufox por baixo dos panos com `solve_cloudflare=True` e o parser adaptativo acoplado — recorra a ele se quiser o stealth do Camoufox sem gerenciar o navegador diretamente (`reference/scrapling.md`).

---

## Como escolher — e validar

**Ordem de escalonamento para um alvo que exige navegador:**
1. `patchright` com `channel=chrome` — upgrade mais barato, passa pela maior parte da Cloudflare.
2. `camoufox` com `humanize=True` + proxy residencial alinhado geograficamente — para DataDome / avaliadores comportamentais.
3. Navegador gerenciado (Bright Data Scraping Browser, Browserbase) — quando você não quer rodar/escalar navegadores por conta própria. Veja `networking/`.

O `nodriver` fica *abaixo* dessa escada: recorra a ele quando o alvo for leve e você quiser sobrecarga mínima, não quando estiver enfrentando um WAF de verdade.

**Valide seu fingerprint antes de uma execução grande** contra sondas públicas:
- **CreepJS** (`abrahamjuliot.github.io/creepjs`) — o teste de referência para fingerprint/entropia.
- `bot.sannysoft.com`, `browserleaks.com/tls` (verifique seu JA3/JA4), `arh.antoinevastel.com/bots`.

Carregue uma delas pelo seu navegador stealth + proxy e leia o relatório — ele mostra exatamente qual sinal está vazando antes que um alvo real o faça.

---

## Sinais comportamentais ainda importam

Nenhuma dessas ferramentas finge *comportamento* humano a menos que você peça (nodriver/patchright não fazem nada; `humanize` do camoufox faz parte disso). Avaliadores comportamentais (DataDome, PerimeterX, Kasada) exigem:
- Trajetórias de mouse não lineares, permanência/rolagem realistas antes dos cliques
- Intervalos entre ações plausíveis para humanos (não pausas fixas)
- Uma sessão aquecida (visite uma landing page, aceite cookies e *só então* acesse os dados)

Adicione isso explicitamente em alvos difíceis. `slow_mo=` + movimentos de mouse via script + `page.wait_for_timeout(random.uniform(...))` é o mínimo.

---

## Armadilhas

- **Headful vence headless** nos sites mais difíceis — Chrome headless ainda tem indícios de GPU/renderização. Rode headful sob `Xvfb`/`xvfb-run` em servidores.
- **Proxy + fingerprint precisam concordar.** Um IP residencial alemão com locale de navegador `en-US`/`America/New_York` é uma contradição. Use `geoip=True` do camoufox ou configure locale/timezone para bater com o IP de saída.
- **`channel="chrome"` precisa do Chrome instalado** na máquina; o Chromium embutido tem um fingerprint sutilmente diferente.
- **Estes são mais pesados e lentos do que HTTP.** Siga a escada: use um navegador apenas para *colher tokens/cookies* e depois replique as buscas em massa com `curl_cffi` (veja SKILL.md Nível 4). Não conduza um navegador por registro.

---

## Relacionados

- `anti-bot/anti-bot-vendors.md` — qual vendor pontua comportamento vs. TLS vs. JS, e bypass por vendor
- `anti-bot/tls-http-clients.md` — a camada mais barata só com HTTP para tentar primeiro
- `browser-automation/browser-techniques.md` — padrões de captura/injeção/rota (funcionam também sob patchright e camoufox)
- `networking/proxy-providers.md` — proxies residenciais/móveis + navegadores gerenciados
