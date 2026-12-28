# Vendors de Anti-Bot — o que cada um verifica e como contornar

Nem toda barreira anti-bot é igual. Cada grande vendor *dá pesos diferentes aos sinais*, então a jogada vencedora muda conforme o vendor. Identifique o vendor primeiro (fingerprints abaixo) e depois aplique a abordagem correspondente. Adivinhar desperdiça as tentativas mais baratas.

**A regra que mais economiza tempo:** diferencie um **bloqueio de WAF/IP** de um **JS challenge**. Eles parecem iguais (ambos frequentemente retornam HTTP 403), mas exigem soluções opostas — veja a última seção.

---

## Matriz de peso de detecção (2026)

| Vendor | Sinal principal que pesa | Só TLS fingerprint basta? | O que realmente passa |
|---|---|---|---|
| **Cloudflare** | TLS/JA4 + reputação global de ML; Turnstile para challenge | Frequentemente sim para Bot Fight Mode / básico | `curl_cffi` (perfil mais recente) + bom IP; managed challenge → navegador real (patchright) ou coleta de `cf_clearance`; Turnstile → solver |
| **DataDome** | *Comportamento* por site + reputação de IP; JS challenge emite o cookie `datadome` | **Não** — precisa de execução JS para o cookie `dd`/`datadome` | camoufox (`humanize`) + proxy residencial + sessão aquecida; ou solver compatível com DataDome; ou managed unblocker |
| **Akamai Bot Manager** | *Execução* no navegador / sensor data (cookies `_abck`, `bm_sz`) | Não | Navegador real que gera sensor data válido; managed unblocker; solver de sensor data |
| **Kasada** | Proof-of-work + integridade JS (`x-kpsdk-ct`/`-cd`) | Não | Resolver/executar o PoW (solvers especialistas) ou managed unblocker; alvo OSS mais difícil |
| **PerimeterX / HUMAN** | Efeito de rede + comportamento (cookies `_px*`) | Não | Navegador comportamental (camoufox) + proxy residencial; solver compatível com PX |
| **F5 / Shape / Distil** | Validade de token via VM JS proprietária | Não | Navegador real; geração de token é ofuscada em VM — normalmente exige serviço gerenciado |
| **Imperva / Incapsula** | Cookies `___utmvc`/`incap_ses`, JS challenge | Às vezes | `curl_cffi` + IP; caso contrário, navegador real |
| **AWS WAF** | Regras + AWS WAF CAPTCHA opcional | Frequentemente sim | Headers/IP limpos; CAPTCHA → CapSolver `AntiAwsWafTask` |

**Como ler a matriz:** onde "Só TLS fingerprint basta?" for **Não**, `curl_cffi`/primp/rnet vai conseguir um handshake limpo e depois receber uma página de challenge. Esse é o sinal para escalonar para um navegador real (`anti-bot/modern-stealth-browsers.md`) ou um managed unblocker (`networking/`), *não* para continuar ajustando headers.

---

## Identifique o vendor pela resposta

```python
import re

VENDOR_SIGNS = {
    "Cloudflare":      [r"cf-ray", r"cf_chl", r"__cf_bm", r"cf_clearance", r"challenges\.cloudflare\.com", r"cf-turnstile"],
    "DataDome":        [r"datadome", r"dd_cookie", r"geo\.captcha-delivery\.com", r"x-datadome"],
    "Akamai":          [r"_abck", r"bm_sz", r"ak_bmsc", r"akamai"],
    "Kasada":          [r"x-kpsdk", r"kpsdk", r"/149e9513-.*\.js"],
    "PerimeterX/HUMAN":[r"_px[0-9A-Za-z]?", r"px-captcha", r"perimeterx", r"human-challenge"],
    "F5/Shape":        [r"x-shape", r"_shape", r"distil", r"__d[a-z]{2}"],
    "Imperva":         [r"incap_ses", r"___utmvc", r"visid_incap"],
    "AWS WAF":         [r"aws-waf-token", r"awswaf"],
}

def identify_vendor(headers: dict, body: str, cookies: dict) -> list[str]:
    hay = " ".join([str(headers).lower(), body[:5000].lower(), str(cookies).lower()])
    return [v for v, pats in VENDOR_SIGNS.items() if any(re.search(p, hay) for p in pats)] or ["none/unknown"]
```

Verifique **headers da resposta, cookies definidos e o HTML do challenge** juntos — vendors vazam sinais nos três.

---

## Cloudflare, especificamente (a barreira mais comum)

A Cloudflare opera em camadas; trate cada camada separadamente.

1. **Bot Fight Mode / regras gerenciadas básicas** — principalmente checagem de TLS + reputação. `curl_cffi` com um perfil *atual* (`impersonate="chrome"`) + um IP não-datacenter passa por isso. É o caso comum; tente primeiro.
2. **Managed Challenge ("Checking your browser…", interstitial)** — exige execução real de JS para emitir `cf_clearance`. Opções:
   - Navegador real (`patchright`, `channel=chrome`) → deixe resolver → colete o cookie `cf_clearance` + o `User-Agent` correspondente e reutilize ambos no `curl_cffi` para extração em massa. **`cf_clearance` é vinculado a IP + UA** — reutilize o mesmo IP de proxy e o UA exato ou o cookie será invalidado.
   - Managed unblocker (Zyte API, Bright Data Web Unlocker) — pague por requisição, sem precisar manter navegador rodando.
3. **Turnstile** (o widget) — um challenge da classe CAPTCHA. Resolva via CapSolver/2Captcha (`AntiTurnstileTask`) e injete o token. Veja `anti-bot/captcha-solvers.md`. Atalho OSS: **`StealthyFetcher.fetch(url, solve_cloudflare=True)` do Scrapling** resolve Turnstile/interstitial sem plugar um solver (veja `reference/scrapling.md`) — mas não vence um bloqueio rígido de WAF/IP.

**Status de `cloudscraper` / FlareSolverr:** ambos ficam atrás dos challenges atuais da Cloudflare e não são confiáveis em 2026. Não comece por eles. `curl_cffi` + IP, depois navegador real e depois managed unblocker é a escada durável.

---

## DataDome / Kasada / Akamai — por que clientes HTTP não resolvem sozinhos

Esses avaliam **execução no lado do cliente e comportamento**, e então vinculam um cookie:
- **DataDome** emite `datadome` após um JS challenge; IP residencial sozinho *não* basta — um IP residencial com TLS fingerprint de Python e sem JS ainda falha. Combinação vencedora: camoufox (fingerprint real de Firefox) + `humanize` + proxy residencial + sessão aquecida (abra a página, permaneça um tempo, depois faça o fetch).
- **Kasada** exige resolver um proof-of-work e passar em checagens de integridade JS (`x-kpsdk-*`). É o alvo OSS comum mais difícil — normalmente pede solver especialista ou managed unblocker.
- **Akamai** valida payloads de sensor data embutidos em `_abck`. Um navegador real gera esses payloads; clientes HTTP não.

Para os três: se você não está disposto a rodar um navegador real com simulação comportamental, **um managed unblocker é a resposta honesta** (`networking/proxy-providers.md`).

---

## Bloqueio de WAF/IP vs. JS challenge — o diagnóstico que muda tudo

Ambos frequentemente aparecem como HTTP 403. A solução é oposta. Diagnostique antes de reagir:

| Sinal | Bloqueio de WAF / IP | JS challenge |
|---|---|---|
| Texto do corpo | "Sorry, you have been blocked", "Access denied", Ray ID | "Checking your browser", "Please enable JavaScript", spinner |
| Um cookie novo ajuda? | **Não** — é em nível de IP/TLS | Às vezes — resolver o challenge emite um |
| Um navegador real ajuda? | Só via um **IP diferente** | **Sim** — ele executa o JS |
| Ação correta | **Troque de IP** (proxy residencial/móvel), reduza o ritmo, aqueça a sessão | Rode um **navegador real** ou **solver**; colete o cookie de clearance |

**Exemplo prático:** curl_cffi + `chrome124` + headers RSC retornaram "Sorry you've been blocked" em todas as variantes — um **bloqueio de WAF/IP**, não um challenge. Reaproveitar cookies de sessão falhou *porque cookies nunca foram o problema*. O escalonamento correto era um proxy residencial (ou uma fonte espelho — veja `reference/common-patterns.md`), não mais ajustes de headers. Reconhecer WAF vs. challenge cedo teria economizado uma dúzia de tentativas sem saída.

---

## Armadilhas

- **Um vendor pode empilhar challenges** — a Cloudflare pode aprovar o TLS e lançar Turnstile apenas no endpoint de dados. Sonde a URL-alvo *real*, não apenas a homepage.
- **Cookies `cf_clearance` e `datadome` são vinculados a IP+UA.** Colete e reutilize no *mesmo* IP de proxy e UA, ou serão rejeitados.
- **Escalonar rápido demais queima dinheiro.** Tente sempre `curl_cffi` + bom IP antes de navegador, e navegador antes de unblocker pago.
- **Reporte bloqueios não retentáveis ao usuário.** Se a resposta honesta for "isso precisa de um managed unblocker pago por requisição ou de um proxy residencial", diga isso com o custo — não fique em loop silencioso.

---

## Relacionados

- `anti-bot/tls-http-clients.md` — a camada apenas HTTP para tentar primeiro
- `anti-bot/modern-stealth-browsers.md` — patchright/camoufox/nodriver para alvos com JS challenge
- `anti-bot/captcha-solvers.md` — resolução de Turnstile / DataDome / AWS-WAF
- `anti-bot/ban-detection.md` — triagem de rate limit vs. ban
- `networking/proxy-providers.md` — proxies residenciais/móveis + managed unblockers (Zyte API, Web Unlocker)
