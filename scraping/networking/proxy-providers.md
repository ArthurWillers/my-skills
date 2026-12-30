# Provedores de proxy (referência cruzada)

O padrão é o **Zyte (Smart Proxy Manager)** — veja `proxy-zyte.md` para o playbook completo. Este arquivo é uma referência rápida para *outros* provedores, usada ao comparar custos, quando o Zyte tem uma lacuna de cobertura ou quando o usuário já tem credenciais de outro provedor.

## Comparação rápida

| Provedor | Tipo | Preço indicativo | Sintaxe de sticky session | Sintaxe de geo |
|---|---|---|---|---|
| **Zyte / Crawlera** | Residential, gerenciado | $$ | Header `X-Crawlera-Session: create`/`<SID>` | Header `X-Crawlera-Region: AU` |
| Bright Data | Residential / mobile / datacenter | $$$ | Sufixo no username `-session-<id>` | Sufixo no username `-country-<cc>` |
| Oxylabs | Residential / mobile | $$$ | Sufixo no username `-sessid-<id>` | Sufixo no username `_country-<CC>` |
| Decodo (ex-Smartproxy) | Residential | $$ | Sufixo no username `-session-<id>` | Sufixo no username `-country-<cc>` |
| Webshare | Datacenter / residential básico | $ | Nenhuma no plano básico | Hostname do endpoint por país |
| IPRoyal | Residential | $$ | Sufixo no username `-session-<id>` | Parâmetro de URL `?country=<cc>` |
| ScrapingBee | Gerenciado (navegador) | por requisição | N/A (por chamada) | Parâmetro `country_code=us` |
| ZenRows | Gerenciado (navegador) | por requisição | N/A | Parâmetro `proxy_country=US` |

> **Nota:** Smartproxy mudou de nome para **Decodo**; a sintaxe de host/sufixo do gateway continua a mesma. Credenciais antigas de `gate.smartproxy.com` ainda funcionam durante a transição.

## Formatos de URI específicos por provedor

```python
# Zyte (header-based, recommended default)
PROXY_URL = "http://USER:PASS@proxy.crawlera.com:8011"
# Then send headers: X-Crawlera-Session, X-Crawlera-Region

# Bright Data
def brightdata_proxy(session_id: str, country: str = "") -> str:
    user = "brd-customer-XXXXX-zone-ZONE"
    if country: user += f"-country-{country.lower()}"
    if session_id: user += f"-session-{session_id}"
    return f"http://{user}:PASS@zproxy.lum-superproxy.io:22225"

# Oxylabs
def oxylabs_proxy(session_id: str, country: str = "") -> str:
    user = "USER"
    if country: user += f"_country-{country.upper()}"
    if session_id: user += f"-sessid-{session_id}"
    return f"http://{user}:PASS@pr.oxylabs.io:7777"

# Smartproxy
def smartproxy_proxy(session_id: str, country: str = "") -> str:
    user = "USER"
    if country: user += f"-country-{country.lower()}"
    if session_id: user += f"-session-{session_id}"
    return f"http://{user}:PASS@gate.smartproxy.com:7000"

# Webshare (no sticky/geo on basic plan)
PROXY_URL = "http://USER:PASS@p.webshare.io:80"

# IPRoyal (URL param + username suffix)
PROXY_URL = "http://USER:PASS@geo.iproyal.com:12321"
# Append per request: ?country=us&session=12345
```

## Gerando um ID de sessão

Para provedores que usam sticky por sufixo no username (Bright Data, Oxylabs, Smartproxy), você mesmo escolhe o ID de sessão. Use uma string aleatória:

```python
import secrets
session_id = secrets.token_hex(8)  # 16 hex chars — collision-proof and fits URL
```

Mantenha o mesmo `session_id` em todas as requisições de uma sessão. Descarte-o (e escolha um novo) ao iniciar uma nova sessão.

## Managed unblockers (proxy + navegador + CAPTCHA em uma chamada)

Quando você não quer rodar navegadores nem resolver desafios por conta própria, um **managed unblocker** recebe uma URL e devolve o HTML/JSON desbloqueado — ele escolhe o proxy, renderiza o JS, resolve o desafio e faz retries internamente. Esta é a resposta honesta para DataDome/Kasada/F5 e Cloudflare pesado (veja `anti-bot/anti-bot-vendors.md`).

| Serviço | Modelo | Preço indicativo 2026 | Notas |
|---|---|---|---|
| **Zyte API** | API unificada (substitui Smart Proxy Manager/Crawlera) | ~$0.13/1k simples PAYG → ~$0.06/1k com compromisso; escalonado por dificuldade | Mais barato em sites fáceis, escala o custo conforme a dificuldade |
| **Bright Data Web Unlocker** | Por requisição bem-sucedida | ~$3/1k bem-sucedidas | Também oferece **Scraping Browser** (navegador CDP remoto) + SERP API |
| **Oxylabs Web Unblocker** | Por GB | ~$9.40/GB | Bom para poucas páginas grandes, caro para muitas páginas pequenas |
| **ZenRows / ScrapingBee** | Por requisição | por chamada | Parâmetros simples, renderização JS + CAPTCHA incluídos |
| **Apify** | Por computação + proxy | baseado em uso | Marketplace de Actors, pipelines completos |

O Smart Proxy Manager / Crawlera da Zyte foi incorporado à **Zyte API** — novas integrações devem mirar a API unificada, embora o proxy Crawlera baseado em headers descrito em `proxy-zyte.md` ainda funcione.

## Quando escolher qual

- **Uso geral, alvos AU/EU/US, sites com anti-bot:** Zyte (padrão)
- **Alto volume + sensível a custo:** Decodo ou IPRoyal
- **Alvos pesados em Cloudflare / hostis:** managed unblocker (Zyte API, Bright Data Web Unlocker, ZenRows) — eles cuidam do bypass para você
- **DataDome / Kasada / F5-Shape:** managed unblocker ou um navegador stealth real (`camoufox`) + proxy residential — clientes HTTP sozinhos não passam por esses
- **Scraping com geo-targeting em países raros:** verifique a cobertura da Bright Data ou da Oxylabs
- **Datacenter puro, scraping de baixo risco:** Webshare ou qualquer provedor datacenter barato

## Notas sobre custo

- Proxies residential cobram por GB de tráfego. Fique atento a corpos de resposta grandes (imagens, PDFs).
- Serviços gerenciados cobram por requisição. Mais baratos em baixo volume, caros em escala.
- Geo-pinning costuma ser gratuito; pools mobile (4G/LTE) custam 2-3× mais do que residential.

## Relacionados

- `proxy-zyte.md` — provedor padrão, playbook completo
- `sticky-sessions.md` — conceito universal de sticky session
- `geo-targeting.md` — quando o geo-pin importa
