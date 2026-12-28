# Next.js — App Router e React Server Components (RSC)

Next.js não é um único problema de scraping. Existem **três formatos distintos de entrega de dados** dependendo de qual router o site usa, e o truque popular do `__NEXT_DATA__` cobre apenas o mais antigo. O Next.js moderno (App Router, padrão desde o Next 13) faz streaming de dados **React Server Component "flight"** — um formato que os playbooks clássicos ignoram completamente.

## Quando você vê isso

- O código-fonte da página contém chamadas de script `self.__next_f.push([...])` → **App Router (dados flight)**.
- Requisições com header `RSC: 1` e `Accept: text/x-component` → **endpoint RSC do App Router**.
- Um bloco `<script id="__NEXT_DATA__" type="application/json">` → **Pages Router** (mais antigo).
- Requisições `/_next/data/<buildId>/<path>.json` → endpoint JSON do **Pages Router**.
- Chunks `_next/static/...`, `next/dist` nos bundles → é algum sabor de Next.js.

---

## Os três formatos

### 1. Pages Router — `__NEXT_DATA__` (o mais conhecido)

As props iniciais vêm em um único bloco JSON no HTML:

```python
import re, json
from curl_cffi import requests

html = requests.get(url, impersonate="chrome").text
m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
data = json.loads(m.group(1))
props = data["props"]["pageProps"]           # your data usually lives here
build_id = data["buildId"]                    # reuse for the JSON endpoint
```

**Páginas subsequentes** (navegações no cliente) buscam um endpoint JSON estável — geralmente o caminho mais limpo para coleta em volume:

```python
# GET https://site.com/_next/data/<buildId>/<locale>/<path>.json?<routeParams>
r = requests.get(f"https://site.com/_next/data/{build_id}/en/products/{slug}.json", impersonate="chrome")
page_props = r.json()["pageProps"]
```

Pegadinha: o `buildId` **rotaciona a cada deploy**. Colete-o novamente de uma página HTML fresca quando o endpoint retornar 404.

### 2. App Router — dados flight inline (`self.__next_f.push`)

O App Router serializa a saída de server components como um **flight stream**, fragmentado em vários scripts inline:

```html
<script>self.__next_f.push([1,"a:[\"$\",\"div\",null,{...escaped JSON...}]"])</script>
<script>self.__next_f.push([1,"b:{\"reviews\":[...]}"])</script>
```

Remonte os chunks e depois extraia o payload:

```python
import re, json

def extract_next_flight(html: str) -> str:
    """Concatenate all self.__next_f.push string chunks into one flight buffer."""
    chunks = re.findall(r'self\.__next_f\.push\(\[\d+,\s*"((?:[^"\\]|\\.)*)"\]\)', html)
    # Each chunk is a JS string literal — unescape it back to raw text
    return "".join(json.loads(f'"{c}"') for c in chunks)   # json.loads handles \" \\ \n \uXXXX

flight = extract_next_flight(html)
# The flight buffer is line-oriented: "<id>:<json-or-ref>". Find the object you need.
```

O buffer flight não é um documento JSON único — é um stream de linhas `id:value` em que os valores referenciam uns aos outros. Duas formas robustas de extrair seus dados:

**(a) Regex direcionada** para uma chave conhecida quando você precisa apenas de um objeto:
```python
m = re.search(r'"reviews":(\[.*?\])(?=,"[a-zA-Z_]+":)', flight)
```

**(b) Varredura de chaves balanceadas** — a forma confiável de extrair um objeto/array aninhado completo de um stream ruidoso (veja o snippet abaixo).

### 3. App Router — o endpoint RSC (`text/x-component`)

Navegações no cliente no App Router requisitam novamente a *mesma URL* com headers RSC e recebem de volta um flight stream bruto (sem wrapper HTML). Você pode chamá-lo diretamente:

```python
from curl_cffi import requests

headers = {
    "Accept": "text/x-component",
    "RSC": "1",
    # Router state tells the server which segment to render; grab it from a real
    # navigation via DevTools/HAR. It's URL-encoded JSON of the route tree.
    "Next-Router-State-Tree": "%5B%22%22%2C%7B...%7D%5D",
    "User-Agent": "Mozilla/5.0 ...",   # match your impersonate profile
}
r = requests.get("https://site.com/products?page=2", headers=headers, impersonate="chrome")
flight = r.text                          # same flight format as the inline chunks
```

- A capitalização dos headers importa em alguns deploys (`RSC`, `Next-Router-State-Tree`, `Next-Url`).
- **Muitas vezes isso destrava a pagination**: a página App Router pode ignorar `?page=2` em um GET HTML simples, mas respeitá-lo na requisição RSC com o `Next-Router-State-Tree` correto.

---

## Extração por chaves balanceadas (essencial para flight streams)

Regex não consegue casar chaves aninhadas de forma confiável. Quando você conhece uma chave, mas o valor é um objeto profundo, faça a varredura até o fechamento correspondente:

```python
def extract_json_after_key(text: str, key: str):
    """Return the JSON value that follows `"key":` in a noisy stream, brace-balanced."""
    i = text.find(f'"{key}"')
    if i == -1:
        return None
    j = text.find(":", i) + 1
    while text[j] in " \t\n":
        j += 1
    if text[j] not in "{[":
        return None
    open_ch, close_ch = text[j], "}" if text[j] == "{" else "]"
    depth, in_str, esc = 0, False, False
    for k in range(j, len(text)):
        c = text[k]
        if in_str:
            if esc:            esc = False
            elif c == "\\":    esc = True
            elif c == '"':     in_str = False
        else:
            if c == '"':       in_str = True
            elif c == open_ch:  depth += 1
            elif c == close_ch: depth -= 1
            if depth == 0:
                import json
                return json.loads(text[j:k+1])
    return None
```

---

## Ordem de escalonamento para um alvo Next.js

1. **Pages Router?** Use `_next/data/<buildId>/...json` — mais limpo e mais estável.
2. **App Router?** Tente o **endpoint RSC** (`Accept: text/x-component` + `RSC:1` + router-state) — você recebe o flight quase-JSON diretamente, sem parsear HTML.
3. Caso contrário, parseie o flight **inline `self.__next_f.push`** do HTML.
4. Só se tudo falhar (dados realmente renderizados no cliente a partir de estado opaco) → navegador headless + listener de rede (`browser-automation/`).

---

## Pegadinhas

- **`buildId` rotaciona no deploy** — colete novamente de um HTML fresco ao receber 404.
- **Router-state tree é obrigatório e sensível** em requisições RSC — capture um real pelo DevTools/HAR (Copy as cURL em uma navegação no cliente), não monte na mão.
- **Chunks flight são strings literais JS**, duplamente escapadas. Faça o unescape com `json.loads('"' + chunk + '"')`, não com um `replace('\\"', '"')` ingênuo.
- **Filtragem client-side vs server-side:** muitos sites Next.js retornam o *mesmo* payload independentemente dos query params `?sort=`/`?filter=` e reordenam no navegador. Confirme que um parâmetro realmente altera a resposta do servidor antes de montar a pagination em torno dele — em alguns sites de avaliações os parâmetros de nota/ordenação são puramente client-side, retornando os mesmos 25 registros toda vez.
- **Cloudflare/DataDome costumam ficar na frente** — passe pela barreira primeiro (veja `anti-bot/anti-bot-vendors.md`), depois parseie.

---

## Relacionados

- `site-patterns/spa-frameworks.md` — extração geral de estado embutido em SPAs
- `discovery/har-driven-workflow.md` — capturar a requisição RSC real + router-state
- `anti-bot/anti-bot-vendors.md` — Cloudflare/DataDome geralmente protegem esses sites
- `parsing/README.md` — transformar o JSON extraído em linhas bronze
