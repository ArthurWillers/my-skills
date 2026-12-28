# Impersonação de Fingerprint de Navegador (curl_cffi)

## Por que o requests puro é bloqueado

A biblioteca `requests` do Python usa a pilha SSL do sistema (OpenSSL), o que produz um TLS ClientHello característico — um fingerprint chamado **JA3** (ou o mais recente **JA4**). Serviços de detecção de bots (Cloudflare, Akamai, PerimeterX, DataDome) mantêm bases de assinaturas JA3 conhecidas e marcam imediatamente `requests` e `httpx` como bots.

A solução: use `curl_cffi`, que compila contra uma versão modificada do libcurl capaz de reproduzir exatamente o TLS ClientHello de navegadores reais.

## O que o fingerprint inclui

- **Cipher suites** — quais algoritmos de criptografia são propostos e em qual ordem
- **Extensões TLS** — quais extensões o cliente suporta (ALPN, SNI, etc.)
- **Valores GREASE** — bytes de aparência aleatória que o Chrome real insere para compatibilidade futura
- **Frames de configuração HTTP/2** — navegadores reais usam tamanhos iniciais de janela e configurações de tabela HPACK específicos
- **Ordem dos headers** — navegadores enviam headers em uma ordem consistente que difere do `requests`

Tudo isso somado cria um fingerprint quase impossível de falsificar sem usar libcurl.

## Instalação

```bash
pip install curl-cffi
```

Nenhuma dependência de sistema necessária — distribuído como wheel com libcurl embutido.

## Uso básico

```python
from curl_cffi import requests

# Drop-in replacement for requests
r = requests.get("https://site.com/api", impersonate="chrome")
r = requests.post("https://site.com/api", json={"key": "val"}, impersonate="chrome")

# With a Session (recommended — maintains cookies)
session = requests.Session()
session.impersonate = "chrome"
r = session.get("https://site.com/data")
```

## Perfis de impersonação disponíveis

**Não fixe um número antigo de Chrome no código** — fingerprints ficam defasados conforme os navegadores reais avançam, e um `chrome124` antigo passa a parecer anômalo. Prefira os **aliases genéricos**, que selecionam automaticamente o perfil mais recente incluído na sua versão instalada:

```python
requests.get(url, impersonate="chrome")          # newest Chrome
requests.get(url, impersonate="safari")           # newest Safari
requests.get(url, impersonate="firefox")          # newest Firefox
requests.get(url, impersonate="chrome_android")   # newest Chrome / Android
requests.get(url, impersonate="safari_ios")       # newest Safari / iOS
```

Perfis na linha atual (0.11.x) — fixe um específico apenas quando um site fizer fingerprint de uma build antiga sabidamente funcional:
```
chrome:   chrome110 … chrome124, chrome131, chrome133a, chrome136, chrome142, chrome145, chrome146
safari:   safari153, safari155, safari170, safari180, safari184, safari260, safari2601
safari_ios: safari172_ios, safari180_ios, safari184_ios, safari260_ios
firefox:  firefox133, firefox135, firefox144, firefox147
mobile:   chrome99_android, chrome131_android
other:    edge99, edge101, tor145
```
O **sufixo `a`** (ex.: `chrome133a`) é um fingerprint *alternativo* observado em testes A/B do Chrome — tente-o quando o número puro for bloqueado. Mantenha o próprio `curl_cffi` atualizado (`uv pip install -U curl_cffi`) — novos alvos de navegador chegam em novas versões.

**Ordem recomendada:**
1. `impersonate="chrome"` — Chrome mais recente, corresponde à maioria dos usuários
2. `impersonate="safari"` — bom para sites voltados a Apple ou detecção específica de Apple
3. `impersonate="firefox"` — alguns sites colocam Firefox em allowlist, mas não clientes desconhecidos
4. Fixe uma build antiga específica apenas se o site banir a mais recente (raro)

**Alternativas mais rápidas:** para alto throughput ou uso assíncrono nativo, `primp` e `rnet` (em Rust) igualam o fingerprinting do `curl_cffi` e pontuam mais rápido em benchmarks. Veja `anti-bot/tls-http-clients.md`.

## Avançado: Session com proxy + impersonação

```python
from curl_cffi import requests

session = requests.Session()
session.impersonate = "chrome"

# Add proxy
session.proxies = {
    "http": "http://user:pass@proxy.provider.com:8080",
    "https": "http://user:pass@proxy.provider.com:8080",
}

# Add realistic headers
session.headers.update({
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://site.com/",
    "sec-ch-ua": '"Chromium";v="124", "Google Chrome";v="124", "Not-A.Brand";v="99"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"macOS"',
})

r = session.get("https://blocked-site.com/api")
```

## Uso assíncrono

```python
import asyncio
from curl_cffi.requests import AsyncSession

async def fetch_all(urls: list[str]) -> list[dict]:
    async with AsyncSession(impersonate="chrome") as session:
        tasks = [session.get(url) for url in urls]
        responses = await asyncio.gather(*tasks)
        return [r.json() for r in responses]

results = asyncio.run(fetch_all(["https://api.site.com/1", "https://api.site.com/2"]))
```

## Detectando o que está bloqueando você

| Sintoma | Causa provável | Correção |
|---------|--------------|-----|
| `requests` → 403, `curl_cffi` → 200 | Bloqueio de fingerprint JA3/JA4 | Use `curl_cffi`, problema resolvido |
| Ambos → 403 | Bloqueio de IP ou cookie obrigatório | Adicione proxy + obtenha o cookie pelo navegador |
| `curl_cffi` → 200 mas dados errados | Bloqueio geográfico (geo block) | Adicione proxy com geo-targeting |
| Todos → 403 após N requisições | Rate limit + ban de IP | Rotação de proxy + backoff |
| Página de JS challenge | Verificação JS da Cloudflare | Navegador real (`patchright`) → colete `cf_clearance`, ou managed unblocker (Zyte API) |
| CAPTCHA | Proteção anti-bot ativa | API 2captcha / CapSolver |

## Quando curl_cffi não basta

1. **O site verifica sinais comportamentais** — o site carrega JS e verifica movimento do mouse, eventos de scroll e tempo de interação. `curl_cffi` não envia esses sinais.
   → Navegador stealth real: `patchright` (Cloudflare) ou `camoufox` (DataDome/comportamental). Veja `anti-bot/modern-stealth-browsers.md`. (`playwright-stealth` está em grande parte superado.)

2. **Conteúdo atrás de login** — o cookie de sessão só pode ser obtido após um login real no navegador.
   → Use injeção via navegador (Nível 4 em `SKILL.md`)

3. **Cloudflare managed challenge / Turnstile** — exige execução real de JS, não apenas correspondência JA3.
   → Managed challenge: navegador real (`patchright`) → colete `cf_clearance`, ou um managed unblocker (Zyte API / Web Unlocker). Widget Turnstile: solver (CapSolver/2Captcha). Veja `anti-bot/anti-bot-vendors.md`. (`cloudscraper`/FlareSolverr ficam atrás da Cloudflare atual — não comece por eles.)

## Alternativas ao curl_cffi

O ecossistema de clientes de impersonação cresceu. Comparação completa em `anti-bot/tls-http-clients.md`; a versão curta:

- **`primp`** (Rust `rquest`) — mais rápido; API parecida com `requests`; `impersonate="chrome_131"`. Anteriormente `pyreqwest-impersonate`.
- **`rnet`** (Rust `wreq`/reqwest-impersonate) — assíncrono nativo, emulação HTTP/2 rica; melhor para crawlers assíncronos de alta concorrência.
- **`tls-client`** (Go, bogdanfinn) — controles de baixo nível quando você precisa ajustar manualmente:
  ```python
  import tls_client
  session = tls_client.Session(client_identifier="chrome_133", random_tls_extension_order=True)
  r = session.get("https://site.com/api")
  ```
  Use apenas quando o perfil pronto do `curl_cffi` não for granular o suficiente.

Prefira `curl_cffi` por padrão (perfis mais amplos, mais fácil). Migre para `primp`/`rnet` quando o cliente HTTP for o seu gargalo medido.
