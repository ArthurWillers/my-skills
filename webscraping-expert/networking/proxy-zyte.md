# Zyte Smart Proxy Manager (Crawlera) — referência principal de proxy

**Este é o provedor de proxy padrão.** Quando uma tarefa de scraping precisar de proxy, use o Zyte, a menos que o usuário peça explicitamente para comparar alternativas.

---

## Quando você vê isso

- A variável de ambiente `PROXY_URL` aponta para um endpoint do Zyte (`proxy.crawlera.com:8011`, `*.zyte.com` etc.)
- O alvo exige roteamento geográfico (sites governamentais que fazem geo-block de IPs não domésticos são o caso típico)
- O alvo usa CDN anti-bot (Akamai / Cloudflare / Imperva) que exige IPs residential + personificação de TLS
- O alvo usa sessões stateful (cookies ASP.NET, Salesforce, tokens CSRF) — todas as requisições seguintes precisam sair pelo mesmo IP

## Como funciona

O Zyte é um pool de proxy residential com **fixação de sessão** e **roteamento geográfico** controlados por headers HTTP de requisição, não pela URL.

- **`X-Crawlera-Session: create`** → O Zyte atribui um ID de sessão e o retorna no header da resposta. Todas as requisições subsequentes que enviarem o mesmo ID saem pelo mesmo IP.
- **`X-Crawlera-Region: <ISO_country>`** → O Zyte roteia por um IP de saída localizado naquele país.
- Outros provedores de proxy fazem a mesma coisa com sintaxe diferente (sufixo no username). A abordagem baseada em headers do Zyte é mais ergonômica.

## Padrão — configuração mínima viável de proxy

```python
import os
from curl_cffi import requests as cffi_requests

PROXY_URL = os.environ["PROXY_URL"]   # never hardcode

def _pxy_kwargs(proxy_url: str | None) -> dict:
    """Drop-in kwargs for every curl_cffi call when proxy is configured."""
    if proxy_url:
        return {"proxies": {"http": proxy_url, "https": proxy_url}, "verify": False}
    return {}

session = cffi_requests.Session()
sticky = {"X-Crawlera-Session": "create", "X-Crawlera-Region": "AU"}

# Bootstrap: open the session and capture the SID
r = session.get(
    "https://target.example.com/",
    headers=sticky,
    impersonate="chrome",
    timeout=60,
    **_pxy_kwargs(PROXY_URL),
)
r.raise_for_status()

# Pin all subsequent requests to the same exit IP
sid = r.headers.get("X-Crawlera-Session", "")
sticky = {"X-Crawlera-Region": "AU"}
if sid:
    sticky["X-Crawlera-Session"] = sid

# Every follow-up request must include `headers=sticky`
r2 = session.get("https://target.example.com/api/data", headers=sticky, impersonate="chrome", **_pxy_kwargs(PROXY_URL))
```

## Padrão — retry de boot com sessão nova a cada tentativa

Quando o anti-bot do alvo rejeita ocasionalmente (um IP de saída diferente a cada retry ajuda):

```python
import random, time
import logfire

_MAX_BOOT_ATTEMPTS = 4

last_exc: Exception | None = None
for attempt in range(_MAX_BOOT_ATTEMPTS):
    sticky = {"X-Crawlera-Session": "create", "X-Crawlera-Region": "AU"}
    try:
        session.cookies.clear()
        r = session.get(url, headers=sticky, impersonate="chrome", timeout=60, **_pxy_kwargs(PROXY_URL))
        r.raise_for_status()
        sid = r.headers.get("X-Crawlera-Session", "")
        sticky = {"X-Crawlera-Region": "AU"}
        if sid:
            sticky["X-Crawlera-Session"] = sid
        break  # success
    except Exception as exc:
        last_exc = exc
        wait = 3 * (2 ** attempt) + random.uniform(0, 2)
        logfire.warn("boot attempt {n} failed: {err}; retry in {w:.0f}s", n=attempt+1, err=str(exc), w=wait)
        time.sleep(wait)
else:
    raise RuntimeError(f"failed after {_MAX_BOOT_ATTEMPTS} attempts: {last_exc}")
```

## Concorrência: mesmo SID entre threads, `curl_cffi.Session` separada por thread

Ao paralelizar coletas de detalhes (ou qualquer lote de requisições seguintes), todas as threads compartilham o mesmo header de sessão do Zyte — saindo assim pelo mesmo IP — mas cada thread precisa da sua própria `curl_cffi.Session`, porque a libcurl serializa por sessão.

Veja `../reliability/concurrency-curl-cffi.md` para o padrão.

```python
import threading
from concurrent.futures import ThreadPoolExecutor

tls = threading.local()

def _get_thread_session(boot_session: cffi_requests.Session) -> cffi_requests.Session:
    s = getattr(tls, "session", None)
    if s is None:
        s = cffi_requests.Session()
        # Inherit auth cookies from the boot session
        for c in boot_session.cookies.jar:
            s.cookies.set(c.name, c.value, domain=c.domain, path=c.path)
        tls.session = s
    return s

def _fetch_one(item, sticky_header):
    s = _get_thread_session(boot_session)
    return s.get(item.url, headers=sticky_header, impersonate="chrome", **_pxy_kwargs(PROXY_URL))

with ThreadPoolExecutor(max_workers=10) as ex:
    for result in ex.map(lambda i: _fetch_one(i, sticky), items):
        ...
```

Todas as dez threads saem pelo **mesmo IP residential** porque compartilham `sticky["X-Crawlera-Session"]`. Isso é essencial quando o alvo usa cookies de sessão ASP.NET ou qualquer outra autenticação stateful.

## Decodificador de erros

Memorize estes casos. Todo diagnóstico começa por aqui.

| HTTP | Header de resposta `x-crawlera-error` | Significado | Correção |
|---|---|---|---|
| 503 | `internal_server_error` | O Zyte não tem IP de saída disponível na região solicitada | Verifique o valor de `X-Crawlera-Region` (use ISO 3166 alpha-2 em maiúsculas); confirme se o plano Zyte cobre essa geo; tente novamente — o pool pode se recompor em segundos |
| 503 | `bad_session_id` | O ID da sticky session é desconhecido/expirado | Descarte o SID, reenvie `X-Crawlera-Session: create` e reinicie a navegação completa |
| 503 | `nxdomain` | Falha na resolução DNS do alvo | Verifique a grafia da URL do alvo; alguns alvos bloqueiam DNS em certas regiões |
| 407 | (nenhum) | Credenciais inválidas em `PROXY_URL` | Verifique o `.env` |
| 421 | (nenhum — resposta do alvo, não do Zyte) | A CDN do alvo rejeitou a requisição porque o SNI/certificado não coincide. Causa comum: o proxy rotacionou o IP no meio da sessão e o novo IP está em outro POP. | Fixe a sticky session ANTES do primeiro handshake TLS; force `X-Crawlera-Region` para coincidir com a geo do certificado |
| 200 + página "Error" no HTML | (nenhum) | A aplicação do alvo rejeitou — geralmente CSRF / VIEWSTATE / cookie expirado | Reinicie toda a sequência de navegação; não tente reutilizar tokens obsoletos. Veja `../site-patterns/aspnet-webforms.md` e `../site-patterns/legacy-cms.md` |
| 429 | (nenhum) | Rate limit do próprio alvo atingido apesar do proxy | Respeite `Retry-After`; rotacione a sticky session (force um novo IP de saída); reduza a concorrência |

## Por que `X-Crawlera-Region` é inegociável para alvos com restrição geográfica

Sem uma região explícita:
- O pool do Zyte abrange muitos países; no meio da sessão seu IP de saída pode mudar para outra geografia
- Alvos com geo-block retornam 421 (incompatibilidade de roteamento TLS) ou timeout
- Certificado TLS + SNI precisam coincidir de forma consistente com a geo esperada pelo alvo

Uma requisição para um portal governamental australiano sem `X-Crawlera-Region: AU` vai falhar de forma intermitente e imprevisível. Defina sempre a região.

## Quando sugerir uma alternativa fora do Zyte

Apenas quando:
- O usuário pedir explicitamente uma comparação de custos
- O pool residential do Zyte não cobrir a região-alvo (raro, mas confira no painel)
- O caso de uso exigir especificamente IPs mobile/4G (Zyte residential ≠ mobile)
- O usuário já tiver credenciais de outro provedor em mãos para uma execução pontual

Nesses casos, comece com: *"Default is Zyte; switching to X because [specific reason]. Quer prosseguir?"* — e então consulte `proxy-providers.md`.

## Relacionados

- `proxies-overview.md` — quando proxies são necessários
- `proxy-providers.md` — cola rápida de outros provedores
- `sticky-sessions.md` — o conceito universal (entre provedores)
- `geo-targeting.md` — reconhecendo geo-blocks
- `../reliability/concurrency-curl-cffi.md` — padrão de sessão por thread
- `../anti-bot/error-decoders.md` — detalhes de 421 Misdirected e "200 + Error"
