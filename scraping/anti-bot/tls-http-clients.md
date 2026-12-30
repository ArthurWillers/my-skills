# Clientes de fingerprint TLS / HTTP (o cenário de 2026)

`curl_cffi` é o padrão da skill, mas não é mais a única opção séria. Diversos clientes baseados em Rust agora igualam ou superam o `curl_cffi` em velocidade e fidelidade de fingerprint. Este arquivo é o mapa: o que cada cliente é, quando recorrer a ele e as armadilhas.

**A ideia central (inalterada):** `requests`/`httpx`/`aiohttp` do Python usam todos a stack OpenSSL do sistema, que emite um TLS ClientHello característico (JA3/JA4) e uma ordem de SETTINGS/frames HTTP/2 (o fingerprint HTTP/2 da Akamai). Vendors de detecção de bots mantêm bancos de dados desses padrões e os sinalizam instantaneamente. Um cliente de fingerprint reproduz o handshake de um navegador real byte por byte para que a camada de rede pareça Chrome/Safari/Firefox.

---

## Tabela de decisão

| Cliente | Motor | Personificação (Impersonation) | Async | Velocidade | Use quando |
|---|---|---|---|---|---|
| **curl_cffi** | libcurl (curl-impersonate, fork lexiforest) | JA3/JA4 + HTTP/2 + ordem de headers | ✅ `AsyncSession` | Rápido | **Padrão.** Lista mais ampla de perfis, substituição mais fácil, melhor documentação. |
| **primp** | Rust (`rquest`) | JA3/JA4 + HTTP/2 | ✅ | Mais rápido | Você quer vazão máxima e uma API parecida com `requests`; antigo `pyreqwest-impersonate`. |
| **rnet** | Rust (`wreq`/reqwest-impersonate) | JA3/JA4 + HTTP/2, emulação rica de navegador | ✅ (async nativo) | Mais rápido | Pipelines fortemente assíncronos, emulação granular, ajuste fino de HTTP/2. |
| **tls-client** | Go (bogdanfinn) via bindings | Controles TLS de baixo nível, ordenação de extensões | ⚠️ | Rápido | Você precisa ajustar o fingerprint manualmente (ordem customizada de cifras/extensões) abaixo do que o curl_cffi expõe. |
| **impit** | Rust (Apify) | Personificação de navegador, "simplificada" | ✅ | Rápido | Ecossistema Apify; API simples. |

Regra prática: **comece com curl_cffi.** Só troque para primp/rnet quando o profiling mostrar que o cliente HTTP é seu gargalo, ou quando o perfil do curl_cffi para o navegador alvo estiver obsoleto e primp/rnet tiver um mais recente.

---

## curl_cffi — perfis são o que fica obsoleto

A biblioteca é mantida ativamente (fork lexiforest; linha `curl_cffi` 0.11.x). **Não fixe um número antigo do Chrome no código.** Fingerprints apodrecem: conforme o Chrome real avança, os sites sobem o piso mínimo e um `chrome124` antigo passa a parecer anômalo.

**Use os aliases genéricos** para acompanhar sempre o perfil mais recente incluído na versão:

```python
from curl_cffi import requests

# Preferred: generic aliases auto-select the newest profile the installed version ships
r = requests.get(url, impersonate="chrome")          # newest Chrome
r = requests.get(url, impersonate="safari")           # newest Safari
r = requests.get(url, impersonate="firefox")          # newest Firefox
r = requests.get(url, impersonate="chrome_android")   # newest Chrome on Android
r = requests.get(url, impersonate="safari_ios")       # newest Safari on iOS
```

**Perfis disponíveis na linha atual** (fixe um específico apenas quando um site fizer fingerprint de um build mais antigo sabidamente aceito):

```
chrome:   chrome110, chrome116, chrome119, chrome120, chrome123, chrome124,
          chrome131, chrome133a, chrome136, chrome142, chrome145, chrome146
safari:   safari153, safari155, safari170, safari180, safari184, safari260, safari2601
safari_ios: safari172_ios, safari180_ios, safari184_ios, safari260_ios
firefox:  firefox133, firefox135, firefox144, firefox147
mobile:   chrome99_android, chrome131_android
other:    edge99, edge101, tor145
```

- O **sufixo `a`** (ex.: `chrome133a`) é um fingerprint *alternativo* observado em produção a partir de testes A/B do Chrome — não um build oficial do navegador. Tente-o quando o número puro for bloqueado.
- Verifique o que sua versão instalada realmente suporta:
  ```python
  from curl_cffi import requests
  print(requests.BrowserTypeLiteral.__args__)   # or read the docs' targets page for your version
  ```
- Mantenha o próprio `curl_cffi` atualizado (`uv pip install -U curl_cffi`) — novos alvos de navegador chegam em novas versões.

**Rotacione perfis como escada de fallback**, mas priorize os mais recentes:

```python
from curl_cffi import requests

PROFILES = ["chrome", "safari", "firefox", "chrome136", "chrome131"]

def fetch(url, **kw):
    last = None
    for p in PROFILES:
        try:
            r = requests.get(url, impersonate=p, timeout=30, **kw)
            if r.status_code == 200:
                return r
            last = r
        except Exception as e:
            last = e
    raise RuntimeError(f"All impersonation profiles failed (last: {last})")
```

---

## primp — o substituto rápido

```python
import primp

client = primp.Client(impersonate="chrome_131", impersonate_os="macos")
r = client.get("https://site.com/api")
print(r.status_code, r.json())
```

- Binding Python para o motor Rust `rquest`. Consistentemente aparece nos benchmarks como o cliente de personificação mais rápido.
- A API é próxima de `requests`. Os alvos de personificação usam o estilo com underscore (`chrome_131`, `safari_18`); também aceita `impersonate_os`.
- Foi renomeado de `pyreqwest-impersonate` → **`primp`**. Se você encontrar imports antigos de `pyreqwest_impersonate`, são da mesma linhagem.

## rnet — async nativo, emulação rica

```python
import asyncio, rnet

async def main():
    client = rnet.Client(impersonate=rnet.Impersonate.Chrome131)
    resp = await client.get("https://site.com/api")
    print(resp.status, await resp.text())

asyncio.run(main())
```

- Baseado em Rust (mesma linhagem de `reqwest-impersonate`/`wreq`). Async nativo, controle de HTTP/2, emulação de navegador além de apenas TLS.
- Recorra a ele em crawlers assíncronos de alta concorrência onde você teria de envolver a `AsyncSession` do curl_cffi.

## tls-client — quando você precisa ajustar manualmente

```python
import tls_client

session = tls_client.Session(
    client_identifier="chrome_133",
    random_tls_extension_order=True,   # extra entropy vs. a static fingerprint
)
r = session.get("https://site.com/api")
```

- Port em Go (bogdanfinn) com bindings Python. Expõe TLS de baixo nível: cipher suites customizadas, ordenação explícita de extensões, configurações forçadas de HTTP/2.
- Use apenas quando o perfil pronto do curl_cffi não for granular o suficiente. Caso contrário, é complexidade a mais do que você precisa.

---

## HTTP/3 / QUIC é a próxima fronteira

O fingerprinting está migrando para **HTTP/3 sobre QUIC**. Um número crescente de sites negocia h3, e o handshake QUIC tem seu próprio formato identificável por fingerprint. A maioria dos clientes Python de personificação ainda suporta apenas HTTP/1.1 + HTTP/2.

- **Postura prática hoje:** fique no HTTP/2 — os sites ainda o servem, e h3 é opt-in via `Alt-Svc`. Se um alvo *forçar* h3 ou se comportar diferente sobre h3, atualmente você precisa de um navegador real (o Chromium fala h3 nativamente) em vez de um cliente HTTP.
- **Exceção:** o **`Fetcher.get(url, http3=True)` do Scrapling** já expõe HTTP/3 em Python (veja `reference/scrapling.md`) — uma vantagem real quando um site trata clientes h3 de forma diferente.
- Acompanhe os releases do `curl_cffi`/`rnet` para personificação QUIC; é o próximo recurso óbvio.

---

## Armadilhas

- **Um cliente de fingerprint resolve apenas a camada de rede.** Ele não executa JavaScript, não gera canvas/WebGL nem sinais comportamentais. Contra Cloudflare-managed-challenge/DataDome/Kasada, ele entrega um handshake TLS limpo e logo depois uma página de challenge. Veja `anti-bot/anti-bot-vendors.md`.
- **Combine os headers com o perfil.** Personificar `chrome146` enquanto envia um `User-Agent` `chrome/124` e `sec-ch-ua` incompatível é um indício claro. O curl_cffi define padrões sensatos; se você sobrescrever headers, mantenha-os consistentes com o perfil escolhido.
- **Proxies + personificação se compõem** — passe `proxies=` exatamente como em `requests`. Veja `networking/`.
- **A disponibilidade de perfis é atrelada à versão.** `chrome146` não existirá em um curl_cffi antigo. Atualize a biblioteca, não faça downgrade do seu alvo.

---

## Relacionados

- `anti-bot/browser-impersonation.md` — aprofundamento em curl_cffi, explicação de JA3/JA4
- `anti-bot/anti-bot-vendors.md` — o que cada vendor verifica; onde apenas TLS deixa de funcionar
- `anti-bot/modern-stealth-browsers.md` — quando você precisa de um navegador real (nodriver/patchright/camoufox)
- `reference/libraries.md` — o mapa completo de bibliotecas
