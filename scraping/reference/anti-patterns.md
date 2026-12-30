# Anti-patterns — o que NÃO fazer

Uma coletânea de erros que se repetem em trabalhos de scraping, pareados com o que fazer no lugar. Passe o olho nisso antes de declarar um scraper pronto.

Cada entrada segue o mesmo formato: **Ruim** → **Bom** → uma linha de **Por quê**.

---

## Pular o intake

```
Usuário: "faça scraping da listagem de produtos daquela loja"
Você:    *começa imediatamente a escrever código*
```

```
Usuário: "faça scraping da listagem de produtos daquela loja"
Você:    *executa primeiro o intake de nível de experiência e depois o fluxo de abordagem correspondente*
```

**Por quê:** 90% do trabalho de scraping pelo caminho errado vem de deixar passar uma restrição que o intake teria revelado — volume, autenticação, formato de saída, recorrente vs pontual. Dois minutos de perguntas economizam horas de retrabalho. Veja `../approach/`.

---

## Abrir um navegador quando HTTP funciona

```python
# BAD: launching Playwright when the page is server-rendered HTML
async with async_playwright() as p:
    browser = await p.chromium.launch()
    page = await browser.new_page()
    await page.goto(url)
    html = await page.content()
```

```python
# GOOD: try HTTP first; only escalate if it actually fails
from curl_cffi import requests as cffi_requests
r = cffi_requests.get(url, impersonate="chrome", timeout=30)
if r.status_code == 200 and "<table" in r.text:
    return r.text
# only now consider the browser
```

**Por quê:** navegadores são ~100x mais lentos, consomem ~10x mais RAM, são mais fáceis de detectar e mais difíceis de paralelizar. Teste sempre o caminho mais barato primeiro. Veja a escada de extração em `SKILL.md`.

---

## Usar `requests` puro em sites com proteção TLS

```python
# BAD: requests.get() — Python's TLS fingerprint is on every WAF blocklist
import requests
r = requests.get("https://protected-site.example", timeout=30)
# → 403 / Cloudflare challenge HTML
```

```python
# GOOD: curl_cffi with Chrome impersonation matches a real browser's JA3/JA4
from curl_cffi import requests as cffi_requests
r = cffi_requests.get("https://protected-site.example", impersonate="chrome", timeout=30)
```

**Por quê:** stacks anti-bot modernas (Cloudflare, Akamai, PerimeterX, Datadome) fazem fingerprint do handshake TLS. `requests` puro é identificado como Python antes mesmo de qualquer requisição HTTP ser enviada. Veja `../anti-bot/browser-impersonation.md`.

---

## Buscar páginas de detalhe sem o `Referer` correto

```python
# BAD: cold-fetching detail by ID, no Referer
session.get(f"{DETAIL_BASE}?Id=12345")
# → 200 OK + <title>Error</title> + empty page
```

```python
# GOOD: echo the results page as Referer; same session
session.get(f"{DETAIL_BASE}?Id=12345", headers={"Referer": RESULTS_URL})
```

**Por quê:** muitas aplicações corporativas (ASP.NET WebForms, Java/Struts, alguns CMSes em PHP) recusam uma requisição de detalhe cujo `Referer` não bate com a página de listagem. O sintoma é HTTP 200 com um template de erro — fácil de passar despercebido. Veja `../site-patterns/aspnet-webforms.md`.

---

## Confiar em `length: -1` no DataTables (ou qualquer parâmetro "me dê tudo")

```python
# BAD: hoping for the full dataset in one POST
session.post(endpoint, data={"draw": 1, "start": 0, "length": -1})
# → server quietly caps at its configured max (often 100), returns 100 rows
```

```python
# GOOD: paginate against recordsFiltered
total = first_page["recordsFiltered"]
for start in range(0, total, page_size):
    ...
```

**Por quê:** limites de servidor não documentados estão por toda parte. Pedir "tudo" retorna silenciosamente "quantos o servidor quiser". Sempre pagine. Veja `../site-patterns/datatables-server-side.md`.

---

## Fixar persisted-query IDs hardcoded

```python
# BAD: hardcoded doc_id from a HAR captured last month
DOC_ID = "27242482582022127"
session.post(GRAPHQL_URL, data={"doc_id": DOC_ID, "variables": "..."})
# → site deployed a new build last week; doc_id now returns PersistedQueryNotFound
```

```python
# GOOD: extract the current doc_id from the live frontend bundle at start of run
def get_doc_id_for(op_name: str) -> str:
    bundle = httpx.get(MAIN_JS_URL).text
    m = re.search(rf'"{op_name}"\s*,\s*doc_id:\s*"(\d+)"', bundle)
    return m.group(1)
```

**Por quê:** servidores com persisted queries estritas amarram os IDs de query a um build específico de frontend. Deploys invalidam esses IDs. Fixar hardcoded = quebra silenciosa garantida. Veja `../site-patterns/graphql.md`.

---

## Fazer scraping direto no `google.com` com `requests` ou `httpx`

```python
# BAD: 10 queries in, you're banned
for q in queries:
    httpx.get(f"https://www.google.com/search?q={q}")
```

```python
# GOOD: use the WebSearch tool, a paid SERP API (SerpAPI, Serper), or DDG HTML
# For high-volume research see ../discovery/google-deep-research.md
```

**Por quê:** o Google faz fingerprint agressivamente. Scraping direto leva ban em poucas dezenas de consultas do mesmo IP e dispara desafios de CAPTCHA que não se resolvem sozinhos. Use sempre um intermediário.

---

## Transformar bronze silenciosamente em saída "limpa"

```python
# BAD: user asked for CSV; you delivered typed columns, parsed dates, dropped "empty" rows
df["listed_date"] = pd.to_datetime(df["Date Listed"])
df = df.dropna(subset=["listed_date"])
df.to_csv("listings.csv")
```

```python
# GOOD: bronze CSV — every column the source returned, dates as strings, no row drops
write_bronze(records, "listings.csv")
# Then, only if the user asks: silver = typed, deduped, validated
```

**Por quê:** transformações silenciosas = perda silenciosa de dados. Bronze é o contrato; silver é opt-in (e condicionado ao nível de experiência do usuário). Veja `medallion-architecture.md`.

---

## Confiar que `HTTP 200` significa "funcionou"

```python
# BAD: status check only
r = session.get(detail_url)
if r.status_code == 200:
    yield parse(r.text)  # might be parsing an error page
```

```python
# GOOD: also check for app-level success markers
r = session.get(detail_url)
if r.status_code == 200 and not _is_error_page(r.text):
    yield parse(r.text)

def _is_error_page(html: str) -> bool:
    soup = BeautifulSoup(html, "html.parser")
    title = (soup.title.string or "").strip().lower() if soup.title else ""
    return title in ("error", "page not found") or "aspxerrorpath" in html.lower()
```

**Por quê:** muitas aplicações corporativas retornam 200 + uma página genérica de erro quando sessões expiram, tokens CSRF falham ou o recurso solicitado sumiu. Parece certo para uma checagem de status code; fica obviamente vazio quando você olha de verdade. Veja `../anti-bot/error-decoders.md`.

---

## Colocar control IDs hardcoded de um único deploy

```python
# BAD: works on this deployment, breaks on every other site using the same template
data = {"ctl00$Main$DateFrom": "01/01/2024"}  # illustrative control name
```

```python
# GOOD: discover the control name from the live DOM
label = soup.find("label", string="Created from")  # inspect the target's label
from_field = soup.find("input", id=label["for"])["name"]
data = {from_field: "01/01/2024"}
```

**Por quê:** mesmo template, numeração `ctlNN` diferente em cada deploy. Veja `../site-patterns/aspnet-webforms.md` e `../site-patterns/templated-cms-schema-drift.md`.

---

## Capturar um registro sem verificar os demais

```python
# BAD: parsed one detail page correctly, declared the parser done
detail = parse_detail(html_of_first_record)
assert detail["created_at"]  # passes
# ... 10 000 records later, half are missing created_at because the field
# uses a different label on some categories
```

```python
# GOOD: sample 5–10 records spanning categories / dates / statuses, validate each
sample = random.sample(records, k=10)
for rec in sample:
    detail = parse_detail(fetch(rec["id"]))
    assert all_required_fields(detail), f"missing field in {rec['id']}"
```

**Por quê:** a mesma fonte frequentemente emite formatos ligeiramente diferentes entre categorias. Validar apenas um registro esconde o problema de schema drift. Veja `../site-patterns/templated-cms-schema-drift.md`.

---

## Persistir IDs internos entre execuções

```python
# BAD: scraping IDs once, replaying them next week
ids = json.load(open("ids-from-last-week.json"))
for id_ in ids:
    fetch_detail(id_)  # → 200 + "Error" page because IDs are session-scoped
```

```python
# GOOD: re-discover IDs every run
ids = list(list_search_results())  # fresh session, fresh IDs
for id_ in ids:
    fetch_detail(id_)
```

**Por quê:** muitas aplicações geram IDs internos com escopo de sessão (`?Id=12345`) que não sobrevivem entre sessões. Buscar a frio um ID em cache retorna uma página de erro. Veja `../site-patterns/aspnet-webforms.md`.

---

## Registrar o HAR completo / corpo da resposta em disco

```python
# BAD: every request and its response written to a debug log
log.info(f"response: {r.text}")
log.info(f"har_entry: {json.dumps(har_entry)}")
```

```python
# GOOD: log the URL, status, content_hash, response size. Persist the full body to bronze, not logs.
log.info(f"GET {url} → {r.status_code} ({len(r.content)} bytes, sha256={sha[:12]})")
```

**Por quê:** logs de depuração cheios de payloads de resposta explodem o uso de disco, vazam cookies/tokens e ficam ilegíveis. As tabelas bronze já armazenam o payload completo — não duplique.

---

## Rodar requisições paralelas sem limite contra um único host

```python
# BAD: 200 simultaneous workers hammering one server
with ThreadPoolExecutor(max_workers=200) as pool:
    pool.map(fetch, urls)
# → 429s, IP ban, or worse — the site falls over and you DOS'd them
```

```python
# GOOD: bound by host, throttle, jitter
sem_per_host = {"example.com": asyncio.Semaphore(5)}
async with sem_per_host[host]:
    await asyncio.sleep(random.uniform(0.5, 1.5))
    await fetch(url)
```

**Por quê:** o objetivo é extrair dados, não derrubar um servidor ou levar ban de IP. De 2 a 5 requisições concorrentes por host é o padrão seguro; aumente a partir daí apenas se o servidor claramente suportar.

---

## Tratar erros como estado final

```python
# BAD: first 5xx kills the run; partial bronze discarded
for url in urls:
    r = session.get(url)
    r.raise_for_status()  # crash on first failure
    save(r)
```

```python
# GOOD: bronze is append-only and resumable; log failures, keep going
for url in urls:
    try:
        r = session.get(url)
        r.raise_for_status()
        save_bronze(r)
    except Exception as e:
        record_failure(url, e)
        continue
# Later: replay failures with backoff
```

**Por quê:** uma execução bronze de 12 horas que morre na hora 11 precisa retomar de onde parou, não recomeçar do zero. Planeje para falhas desde a linha 1. Veja `../reliability/`.

---

## Relacionados

- `../site-patterns/` — a seção de pegadinhas de cada padrão lista mais anti-patterns específicos de cada caso
- `medallion-architecture.md` — contrato bronze-first; "silver silencioso" é o anti-pattern canônico contra o qual esta skill foi projetada
- `../anti-bot/error-decoders.md` — reconhecer 4xx/5xx que significam outra coisa além do que aparentam
