# Fluxo orientado a HAR

O caminho mais rápido de "o usuário tem um site alvo" para "scraper funcionando" é quase sempre: peça um arquivo `.har` e faça engenharia reversa de forma mecânica. Este fluxo economiza horas consistentemente em comparação a testar às cegas.

## Quando usar este fluxo

- O alvo exige login, navegação em múltiplas etapas ou tem autenticação oculta
- Um `requests` simples retorna 403 / Cloudflare / página de "Error"
- O site é uma SPA em que as chamadas de API não ficam visíveis na URL
- O alvo usa qualquer tipo de sessão stateful (cookies, tokens CSRF, VIEWSTATE)
- Você não consegue prever a URL da API de antemão

Para sites simples de GET na página, você não precisa de um HAR — basta `requests` + BeautifulSoup.

## Passo 1 — Peça ao usuário para gerar um HAR

Seja específico sobre o que capturar:

```
Por favor, grave um arquivo HAR dos dados que você quer extrair:

1. Abra o alvo no Chrome (ou Firefox)
2. DevTools → aba Network → ☑ Preserve log → ☐ Disable cache
3. Recarregue a página uma vez com o DevTools aberto
4. Execute exatamente a interação que deseja extrair (aplicar filtros, clicar em um registro, etc.)
5. Clique no **ícone de download** (↓) na barra do Network → **"Export HAR (sanitized)..."**
   - Se precisar preservar cookies brutos / headers `Authorization`, clique com o botão direito na lista de requisições → **"Save all as HAR with content"**
6. Envie o arquivo .har para mim
```

Um bom HAR captura tudo: cada requisição, cada corpo de resposta, todos os cookies, todos os headers, informações completas de TLS. Estritamente mais útil do que um único curl.

## Passo 2 — Inventário inicial

Abra o HAR em Python e liste as requisições únicas ao servidor (filtre assets):

```python
import json
from urllib.parse import urlparse

with open("site.har") as f:
    har = json.load(f)

seen = []
for entry in har["log"]["entries"]:
    url = entry["request"]["url"]
    host = urlparse(url).hostname or ""
    method = entry["request"]["method"]
    status = entry["response"]["status"]
    # Filter to target site, exclude assets
    if "target.example.com" not in host:
        continue
    if any(url.endswith(ext) for ext in (".css", ".js", ".png", ".jpg", ".gif", ".svg", ".woff", ".woff2", ".ico")):
        continue
    path = urlparse(url).path
    qs = urlparse(url).query.split("&")[0] if urlparse(url).query else ""
    key = (method, path, qs)
    if key not in seen:
        seen.append(key)
        print(f"  {method:5s} {status:3d}  {path}  ?{qs[:60]}")
```

Você vai obter uma lista limpa de 3–15 endpoints. Os dados desejados geralmente estão atrás de um ou dois deles.

## Passo 3 — Localize o endpoint de dados

Para cada endpoint candidato, verifique o corpo da resposta:

```python
def find_data(har, contains: str):
    for entry in har["log"]["entries"]:
        body = entry["response"]["content"].get("text", "") or ""
        if contains in body:
            return entry
    return None

entry = find_data(har, "<some unique value visible on the page>")  # e.g. an app number, product SKU
print(entry["request"]["url"])
print(entry["request"]["method"])
```

Ancore em um valor único visível na página — isso é mais rápido do que adivinhar nomes de endpoints.

## Passo 4 — Extraia o payload de POST (quando relevante)

Se o endpoint de dados for um POST, extraia o corpo de formulário / JSON:

```python
def extract_post(entry):
    post = entry["request"].get("postData", {})
    print("--- params ---")
    for p in post.get("params", []):
        n, v = p.get("name", ""), p.get("value", "")
        if len(v) > 80:
            v = v[:60] + f"... ({len(v)}b)"
        print(f"  {n} = {v}")
    print()
    print("--- raw ---")
    print(post.get("text", "")[:1000])

extract_post(entry)
```

Para payloads codificados como formulário (`application/x-www-form-urlencoded`), a lista `params` é sua aliada. Preste atenção em:
- Campos ocultos (`__VIEWSTATE`, tokens CSRF) — veja `../site-patterns/aspnet-webforms.md`
- Campos com autenticação (`aura.token`, `authToken`) — veja `../site-patterns/salesforce-experience-cloud.md`
- Nomes de campos dinâmicos (IDs de controle que podem variar por implantação)

Para payloads JSON, apenas inspecione a estrutura e encontre os parâmetros que você controla.

## Passo 5 — Extraia os headers obrigatórios

Muitos endpoints rejeitam requisições sem headers específicos. Capture-os:

```python
def headers_of(entry):
    return {h["name"]: h["value"] for h in entry["request"]["headers"]}

h = headers_of(entry)
for k, v in h.items():
    if k.lower() not in ("user-agent", "accept", "accept-language", "accept-encoding"):
        # Show only the interesting ones (auth, csrf, custom)
        if len(v) > 100:
            v = v[:80] + "..."
        print(f"  {k}: {v}")
```

Headers que frequentemente importam e precisam ser replicados:
- `Referer` — muitos sites legados exigem isso
- `Origin` — comum em APIs protegidas por CORS
- `X-CSRF-Token`, `X-Requested-With`, `X-Auth-Token`
- `Cookie` (faça o parse separadamente, veja o passo 6)
- Específicos do site: `x-sfdc-lds-endpoints` (Salesforce), `X-Crawlera-Session` (proxy Zyte)

## Passo 6 — Extraia cookies e estado de autenticação

```python
# Initial cookies (set before the first request)
cookies = {c["name"]: c["value"] for c in har["log"]["entries"][0]["request"]["cookies"]}

# Or: cookies set during the session
for entry in har["log"]["entries"]:
    for c in entry["response"]["cookies"]:
        print(f"  {c['name']} = {c['value'][:40]}...  ({c.get('domain', '')})")
```

Se o endpoint de dados depender de um cookie específico definido durante o login, seu scraper vai precisar:
- Replicar o fluxo de login com `requests`
- Ou coletar os cookies via Playwright uma vez e reutilizá-los (veja `../browser-automation/session-cache.md`)

## Passo 7 — Reconstrua em Python e faça smoke test

Monte a requisição mínima e teste:

```python
from curl_cffi import requests as cffi_requests

r = cffi_requests.post(
    "https://target.example.com/api/search",
    data={...},  # from step 4
    headers={...},  # from step 5
    cookies={...},  # from step 6, if needed
    impersonate="chrome",
    timeout=30,
)
r.raise_for_status()
data = r.json()
print(f"Got {len(data.get('records', []))} records")
```

Se o smoke test retornar o mesmo formato de dados da resposta gravada no HAR, você replicou a requisição com sucesso. Daqui em diante, o resto é paginação e parsing.

## Passo 8 — Faça diff se falhar

Se a requisição reconstruída não retornar os dados esperados, compare com o HAR:

1. **Headers** — imprima os seus vs. os do HAR lado a lado; um header faltando costuma ser o culpado
2. **Corpo** — garanta que o URL encoding bate (caracteres de aspas, codificado vs. literal)
3. **Cookies** — verifique se todos os cookies da requisição do HAR estão presentes na sua
4. **Perfil TLS** — se der 403 / bloqueio: tente outros perfis de `impersonate` (`chrome120`, `safari17_0`)
5. **Ordem das operações** — alguns endpoints exigem o carregamento prévio de uma página para definir estado no servidor; reproduza as N requisições anteriores primeiro

## Antipadrões

- ❌ **Compartilhar um HAR em um canal de chat sem redigir tokens de autenticação** — HARs frequentemente contêm headers `Authorization: Bearer ...`. Trate-os como segredos.
- ❌ **Fazer hardcode de IDs vinculados à sessão vindos do HAR** — IDs numéricos internos no HAR (ex.: `?Id=12345`) frequentemente expiram junto com a sessão. Refaça a busca a partir da etapa de pesquisa do HAR.
- ❌ **Pular uma requisição anterior "sem graça"** — às vezes um GET aparentemente inócuo para `/page/init` define um cookie de sessão crítico. Na dúvida, reproduza tudo.

## Checklist de saída

Ao terminar a engenharia reversa de um HAR, você deve ter:

1. A sequência mínima de requisições HTTP necessária para chegar aos dados
2. Para cada requisição: URL, método, headers, corpo e formato esperado da resposta
3. Uma lista de campos que precisam ser descobertos dinamicamente por sessão (VIEWSTATE, CSRF, fwuid, etc.)
4. Uma lista de campos que variam por implantação (IDs de controle, IDs de lista), mas são estáveis dentro de uma implantação
5. O mecanismo de paginação (parâmetro de URL? evento de POST? cursor?)

Essa saída se traduz diretamente em um módulo de crawler.

## Relacionados

- `../discovery/devtools-workflow.md` — variante interativa quando o HAR não é possível
- `har-parser.md` — referência do schema JSON de HAR
- `../site-patterns/aspnet-webforms.md` — padrões comuns para reconhecer durante o parsing
- `../site-patterns/salesforce-experience-cloud.md` — assinaturas de HAR específicas do Aura
