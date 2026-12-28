# Redes de Proxy — Configuração, Geo-targeting, Rotação

## Quando você precisa de proxies

- **Rate limit por IP:** O site retorna 429 após N requisições do seu IP
- **Banimento de IP:** O site bloqueia seu IP (faixas de IP de datacenter são bem conhecidas)
- **Restrição geográfica:** O conteúdo varia por país ou o site bloqueia IPs não locais
- **Alta concorrência:** Múltiplos workers batendo todos a partir do mesmo IP → detecção instantânea

## Comparação de tipos de proxy

| Tipo | Como funciona | Risco de detecção | Velocidade | Custo | Melhor para |
|------|-------------|---------------|-------|------|----------|
| **Datacenter** | IPs de servidores hospedados | Alto — faixas de IP conhecidas pelos sites | Rápido | $2–5/GB | Sites de baixa segurança, downloads em massa |
| **Residential** | IPs reais de ISP doméstico | Baixo — parece um usuário real | Médio | $7–15/GB | Sites de alta segurança |
| **ISP (static residential)** | IP residential fixo | Baixo | Rápido | $2–5/IP/mo | Sessões que precisam de IP estável |
| **Mobile (4G/5G)** | IPs de operadora móvel | Muito baixo | Varia | $15–25/GB | Máximo stealth |
| **Rotativo (por requisição)** | Novo IP a cada requisição | Depende do tipo | Médio | Por GB | Extração em massa |
| **Sticky session** | Mesmo IP por N minutos | Depende do tipo | Médio | Por GB | Fluxos baseados em cookies |

## Comparação de provedores

| Provedor | Tipo | Preço | Geo | Notas |
|----------|------|-------|-----|-------|
| **Webshare** | Datacenter rotativo | $2/GB ou $15/mo (2GB) | Limitado | Bom ponto de partida, configuração fácil |
| **Bright Data** | Residential / mobile | $8–15/GB | 195 países, nível de cidade | Melhor cobertura, painel complexo |
| **Oxylabs** | Residential | $8–15/GB | 195 países | Confiável, bom suporte |
| **IPRoyal** | Residential | $7/GB | 190 países | Faixa intermediária, bom uptime |
| **PacketStream** | Residential | $1/GB | Limitado | Econômico, qualidade inferior |
| **Smartproxy** | Residential | $7/GB | 195 países | Boa relação preço/qualidade |
| **ScrapingBee** | Gerenciado (navegador) | $0.0025/req | Sim | Sem configuração de proxy — apenas uma API |
| **ZenRows** | Gerenciado (navegador) | $0.004/req | Sim | Sites pesados em Cloudflare |

**Para a maioria dos casos de uso:** Comece com Webshare datacenter. Se for bloqueado → suba para IPRoyal residential. Se precisar de geo → Bright Data ou Oxylabs.

## Configuração básica no requests

```python
import requests

# Single proxy
PROXY = "http://user:pass@proxy.webshare.io:80"
r = requests.get("https://target.com/api", proxies={"http": PROXY, "https": PROXY})

# Session with proxy
session = requests.Session()
session.proxies = {"http": PROXY, "https": PROXY}
r = session.get("https://target.com/api")
```

## Proxy com geo-targeting (IP de saída específico por país)

Cada provedor usa um formato ligeiramente diferente para selecionar o país de saída:

```python
# Bright Data — embed country in username
def bright_data_proxy(country: str, session_id: str | None = None) -> str:
    user = f"brd-customer-CUSTOMER_ID-zone-ZONE_NAME-country-{country.lower()}"
    if session_id:
        user += f"-session-{session_id}"
    return f"http://{user}:PROXY_PASS@zproxy.lum-superproxy.io:22225"

# Oxylabs
def oxylabs_proxy(country: str) -> str:
    return f"http://user_country-{country.upper()}:PASS@pr.oxylabs.io:7777"

# Smartproxy
def smartproxy_proxy(country: str) -> str:
    return f"http://user-country-{country.lower()}:PASS@gate.smartproxy.com:7000"

# IPRoyal
def iproyal_proxy(country: str) -> str:
    return f"http://user:PASS@geo.iproyal.com:12321?country={country.lower()}"

# Usage
for country in ["DE", "FR", "NL", "PL"]:
    proxy = bright_data_proxy(country)
    r = requests.get(
        "https://target.com/api",
        proxies={"https": proxy},
        timeout=30,
    )
```

## Sticky sessions (mesmo IP durante todo o fluxo)

Para fluxos baseados em cookies (login → navegação → extração), você precisa do mesmo IP do início ao fim:

```python
import random, string

def sticky_session_proxy(country: str, duration_minutes: int = 10) -> str:
    """Bright Data sticky session — same IP for N minutes."""
    session_id = "".join(random.choices(string.ascii_lowercase + string.digits, k=8))
    user = f"brd-customer-ID-zone-ZONE-country-{country.lower()}-session-{session_id}-sessionduration-{duration_minutes}"
    return f"http://{user}:PASS@zproxy.lum-superproxy.io:22225"

# Usage: login with sticky proxy, then use same proxy for all requests in session
proxy = sticky_session_proxy("DE", duration_minutes=10)
session = requests.Session()
session.proxies = {"https": proxy}
session.post("https://site.com/login", data={"user": "u", "pass": "p"})
data = session.get("https://site.com/api/protected").json()
```

## Pool rotativo de proxies (manual)

Ao usar listas de proxies gratuitas ou pagas:

```python
import random, time, requests
from typing import Optional

class RotatingProxyPool:
    def __init__(self, proxies: list[str], max_failures: int = 3):
        self.proxies = proxies
        self.failure_count: dict[str, int] = {p: 0 for p in proxies}
        self.max_failures = max_failures

    def get_proxy(self) -> Optional[dict]:
        available = [p for p, f in self.failure_count.items() if f < self.max_failures]
        if not available:
            raise RuntimeError("All proxies exhausted")
        proxy = random.choice(available)
        return {"http": proxy, "https": proxy}

    def mark_success(self, proxy: str) -> None:
        self.failure_count[proxy] = max(0, self.failure_count[proxy] - 1)

    def mark_failure(self, proxy: str) -> None:
        self.failure_count[proxy] += 1

    def fetch(self, url: str, **kwargs) -> requests.Response:
        for _ in range(5):
            proxies = self.get_proxy()
            proxy_url = proxies["https"]
            try:
                r = requests.get(url, proxies=proxies, timeout=30, **kwargs)
                if r.status_code == 429:
                    self.mark_failure(proxy_url)
                    time.sleep(2)
                    continue
                r.raise_for_status()
                self.mark_success(proxy_url)
                return r
            except (requests.ConnectionError, requests.Timeout):
                self.mark_failure(proxy_url)
        raise RuntimeError(f"Failed to fetch {url} after all retries")

pool = RotatingProxyPool([
    "http://user:pass@proxy1:8080",
    "http://user:pass@proxy2:8080",
    "http://user:pass@proxy3:8080",
])
r = pool.fetch("https://target.com/api")
```

## curl_cffi + proxy

```python
from curl_cffi import requests

session = requests.Session()
session.impersonate = "chrome"
session.proxies = {
    "http": "http://user:pass@proxy.provider.com:8080",
    "https": "http://user:pass@proxy.provider.com:8080",
}
r = session.get("https://blocked-site.com/api")
```

## Playwright + proxy

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(
        proxy={
            "server": "http://proxy.provider.com:8080",
            "username": "user",
            "password": "pass",
        }
    )
    page = browser.new_page()
    page.goto("https://target.com")
```

## Guia de estimativa de custo

Entregue isto ao usuário ao discutir multi-threading + proxies:

```
Estime seu custo de proxy:
  - Páginas a coletar: N
  - Tamanho médio da resposta: ~50KB (JSON típico de API)
  - Total de dados: N × 50KB = X MB = X/1000 GB

Proxy datacenter (Webshare): X/1000 × $2 = ~$Y
Proxy residential (IPRoyal): X/1000 × $7 = ~$Y

Exemplo: 10,000 páginas × 50KB = 500MB = 0.5GB
  → Datacenter: ~$1
  → Residential: ~$3.50
```

## Detectando se você precisa de proxies

| Sinal | Significado |
|--------|-------|
| 429 após N requisições | Rate limit — tente backoff primeiro, depois rotação de proxy |
| 403 desde a primeira requisição | Bloqueio de IP (provavelmente faixa de datacenter) → proxy residential |
| 200 mas dados errados (país diferente) | Restrição geográfica → proxy com geo-targeting |
| Timeout de conexão | Firewall bloqueando sua faixa de IP → proxy |
| `curl_cffi` ainda dá 403 | Não é problema de TLS — bloqueio de IP → proxy |
