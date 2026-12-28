# Concorrência com `curl_cffi` — o padrão de sessão por thread

Uma pegadinha nada óbvia: um `ThreadPoolExecutor` ingênuo com `curl_cffi` parece paralelo, mas na prática é **serial**. Cada thread envia trabalho, mas o handle subjacente da libcurl serializa as requisições no objeto `Session` compartilhado.

## Sintoma

```python
# Looks concurrent, but isn't
session = curl_cffi.Session()
with ThreadPoolExecutor(max_workers=10) as ex:
    futures = [ex.submit(fetch, url, session) for url in urls]
    for f in as_completed(futures):
        ...
```

Você define `max_workers=10`, espera um ganho de 10× e obtém talvez 1.1×. Cada requisição ainda parece levar 1 segundo porque a libcurl as serializa no handle compartilhado.

## A causa

`curl_cffi.Session()` encapsula um único handle `CurlMulti` da libcurl. Chamadas `.get()` / `.post()` concorrentes na mesma sessão são serializadas através desse handle.

Isso é **diferente** de `requests.Session()`, que também não é thread-safe, mas por outros motivos (contenção no cookie jar, pool de conexões).

## A solução — uma sessão por thread, via `threading.local()`

Cada thread worker recebe sua própria `curl_cffi.Session()`. Cookies de autenticação estabelecidos durante uma sequência de "boot" são copiados da sessão de boot para cada sessão thread-local no primeiro uso.

```python
import threading
from concurrent.futures import ThreadPoolExecutor
from curl_cffi import requests as cffi_requests

# Boot session — does the initial auth/nav, holds the cookies
boot_session = cffi_requests.Session()
sticky_header = ...  # established during boot, shared across threads

# Per-thread session storage
tls = threading.local()

def _get_thread_session() -> cffi_requests.Session:
    s = getattr(tls, "session", None)
    if s is None:
        s = cffi_requests.Session()
        # Inherit auth cookies from boot session
        for c in boot_session.cookies.jar:
            s.cookies.set(c.name, c.value, domain=c.domain, path=c.path)
        tls.session = s
    return s

def fetch_one(item):
    s = _get_thread_session()
    return s.get(
        item.url,
        impersonate="chrome",
        headers=sticky_header,
        timeout=60,
        **proxy_kwargs,
    )

with ThreadPoolExecutor(max_workers=10) as ex:
    futures = [ex.submit(fetch_one, item) for item in items]
    for f in futures:
        result = f.result()
        ...
```

Os pontos-chave:
- `threading.local()` dá a cada thread seu próprio atributo `session`
- As threads só criam uma nova `Session` na primeira chamada (fica em cache depois disso)
- Os cookies do boot são copiados para que cada thread herde a autenticação
- Todas as threads compartilham o mesmo `sticky_header` (ID de sessão da Zyte) para saírem pelo mesmo IP — veja `../networking/proxy-zyte.md`

## Benchmark — números reais

Testado em um alvo com ~100 registros por página, atrás de proxy residencial AU da Zyte:

| Concorrência | Tempo / registro | Speedup |
|---|---|---|
| 1 (serial) | 2.48 s | 1.0× |
| 5 | 0.83 s | 3.0× |
| 10 | 0.70 s | **3.5×** |
| 20 | 0.65 s | 3.8× (decrescente) |

O speedup estabiliza por volta de 10–15 workers. Acima disso, o rate limit do provedor de proxy e o tempo de resposta do servidor alvo dominam.

## Quando NÃO usar este padrão

- **Navegação stateful entre requisições** — se a requisição N depende da resposta da requisição N-1 (cookies definidos, VIEWSTATE atualizado), você não pode paralelizar. A maioria das interações de página de busca em ASP.NET WebForms é serial por natureza; apenas o lote de páginas de detalhe é paralelizável.
- **Rate limits rígidos por IP** — se o alvo aplica rate limit por IP de, digamos, 5 req/min, mais de ~5 threads concorrentes vão todas receber 429 simultaneamente.
- **Lotes pequenos** — o overhead de criar threads não vale a pena para menos de ~20 itens.

## A paginação continua serial

A paginação é quase sempre serial — a página N+1 precisa de estado da página N (cookies, campos ocultos de formulário, tokens de paginação). Paralelize as **buscas de detalhe por página**, não o loop de paginação:

```python
for page in range(1, last_page + 1):
    page_soup = fetch_page(page)         # serial
    records_on_page = parse(page_soup)
    # Now parallelize the N detail fetches for this page
    with ThreadPoolExecutor(max_workers=10) as ex:
        futures = [ex.submit(fetch_one, r) for r in records_on_page]
        for f in futures:
            yield f.result()
```

## Controle de concorrência — exposto ao operador

Sempre exponha `detail_concurrency` (ou similar) como parâmetro, com padrão 10:

```python
def crawl(detail_concurrency: int = 10, ...) -> Iterator[Record]:
    ...
```

Se o provedor de proxy começar a aplicar rate limit ou o alvo ficar sensível, o operador reduz o valor sem alterar código.

## Sempre pergunte ao usuário antes de ativar concorrência

Para alvos desconhecidos, pergunte antes de habilitar buscas paralelas:

> O multi-threading vai rodar X requisições paralelas pelo proxy.
> Riscos: rate limit do provedor, alvo detectar padrão de rajada, banimento de IP.
> Speedup esperado com concurrency=10: ~3–4× com base no padrão de sessão por thread.
>
> Quer que eu ative? Deixar desativado por padrão também funciona.

## Relacionados

- `../networking/proxy-zyte.md` — a sticky session precisa ser compartilhada entre threads (mesmo IP de saída)
- `../anti-bot/error-decoders.md` — o que fazer quando a concorrência dispara 429 ou 503
