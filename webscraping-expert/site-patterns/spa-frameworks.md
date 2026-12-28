# Frameworks SPA — React / Next / Vue / Svelte

Aplicações web modernas renderizam quase inteiramente no lado do cliente. A resposta HTML inicial é uma casca quase vazia; tudo o que você vê no navegador chega depois via execução de JS e chamadas a APIs JSON. Fazer scraping de uma SPA ingenuamente (dar GET na URL e parsear o HTML) não retorna nada — os dados ainda não estão no documento.

A boa notícia: SPAs costumam ser **mais fáceis** de fazer scraping do que sites renderizados no servidor depois que você encontra o ponto de entrada certo. Quase sempre existe um payload JSON embutido no HTML inicial (dados de hydration) ou buscado em uma API interna limpa. O trabalho é encontrá-lo.

## Quando você vê isso

- O view-source mostra um `<body>` quase vazio com um único ponto de montagem: `<div id="root">` (React/CRA), `<div id="__next">` (Next.js), `<div id="app">` (Vue/Nuxt), `<div id="svelte">` (Svelte) ou similar
- A resposta HTML contém um bloco `<script>` grande definindo um destes: `__NEXT_DATA__`, `__NUXT__`, `__INITIAL_STATE__`, `__APOLLO_STATE__`, `__REDUX_STATE__`, `window.__data = ...`
- A aba Network do DevTools mostra requisições para `/api/...`, `/_next/data/<buildId>/...json`, `/graphql` ou similar após o carregamento do documento inicial
- Nomes de arquivos de bundle em `<script src>` incluem hashes (`main.a1b2c3.chunk.js`) — saída típica de build de SPA

## Três caminhos até os dados, em ordem de custo

Tente nesta ordem — vence o mais barato que funcionar.

### (a) Payload de hydration embutido no HTML — um único GET

O caminho mais rápido. O documento inicial frequentemente traz todo o estado necessário para renderizar a primeira tela, serializado como JSON dentro de uma tag `<script>`. Recupere-o com um único GET e um parser regex/HTML:

```python
import re, json, httpx
from bs4 import BeautifulSoup

html = httpx.get("https://app.example.com/path", timeout=30).text
soup = BeautifulSoup(html, "html.parser")

# Next.js: id="__NEXT_DATA__" with type="application/json"
tag = soup.find("script", id="__NEXT_DATA__")
if tag:
    data = json.loads(tag.string)
    page_props = data["props"]["pageProps"]

# Generic globals: window.__INITIAL_STATE__ = {...};
m = re.search(r"window\.__INITIAL_STATE__\s*=\s*(\{.*?\});", html, re.DOTALL)
if m:
    state = json.loads(m.group(1))

# Apollo cache hydration: window.__APOLLO_STATE__
m = re.search(r"__APOLLO_STATE__\s*=\s*(\{.*?\});?</script>", html, re.DOTALL)
```

Quando isso funciona, é uma única requisição, sem replay de API, sem auth, sem rate limiting. Tente sempre primeiro.

### (b) API JSON interna descoberta via HAR — replay limpo

Quando o HTML inicial não tem o que você precisa (ex.: feeds de scroll infinito, resultados de busca, qualquer coisa que exija ação do usuário para carregar), a SPA busca os dados em um endpoint JSON após a hydration. Capture um HAR do fluxo real do usuário e procure por:

- `/api/v1/...`, `/api/v2/...`, `/graphql`, `/rpc/<method>` — os caminhos típicos
- `/_next/data/<BUILD_ID>/<page-path>.json` — endpoint de dados SSG/SSR do Next.js; a resposta é `{"pageProps": {...}, "__N_SSG": true}`
- `/trpc/<procedure>` — apps tRPC
- `/api/edge/<path>` — edge functions da Vercel/Cloudflare

Reproduza com httpx/curl_cffi usando apenas os cookies e o header `Authorization` do HAR. Se o endpoint for `GET` e a resposta tiver o formato desejado, está resolvido. Para POST + corpo JSON, copie a estrutura literalmente e parametrize o que muda.

### (c) Navegador headless — último recurso

Quando (a) e (b) falham — normalmente porque os dados são computados no JS do cliente (ex.: descriptografando um payload, calculando estado derivado no cliente) ou porque a autenticação é complexa demais para replicar sem rodar o JS de login — recorra a um navegador real via Playwright/patchright. Veja `../browser-automation/browser-techniques.md`. Esse é o caminho lento, frágil e caro; use apenas quando forçado.

## Particularidades do Next.js

Apps Next.js são o alvo SPA mais comum e têm uma peculiaridade importante: o caminho da API de dados inclui um **build ID** que muda a cada deploy.

- Formato do caminho: `/_next/data/<BUILD_ID>/<route>.json?<query-params>`
- O build ID fica no `__NEXT_DATA__` do HTML inicial: `data["buildId"]`
- Após cada deploy, seu caminho hardcoded retorna 404

```python
def extract_build_id(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    tag = soup.find("script", id="__NEXT_DATA__")
    return json.loads(tag.string)["buildId"]
```

Em um scraper de longa duração, **extraia novamente o build ID** de um GET fresco na página inicial no começo de cada execução (ou sempre que receber 404 do endpoint de dados).

> **`__NEXT_DATA__` e `/_next/data/` são do *Pages Router* (Next.js mais antigo).** O Next.js moderno usa o **App Router** por padrão, que faz streaming de dados "flight" de React Server Components via scripts inline `self.__next_f.push([...])` e um endpoint RSC `text/x-component` — uma extração completamente diferente. Se você não vir `__NEXT_DATA__` mas vir `self.__next_f.push`, vá para **`nextjs-app-router-rsc.md`**.

## Autenticação em SPAs

SPAs quase nunca usam autenticação baseada em cookie. Em vez disso, o token fica no `localStorage` (ou `sessionStorage`) e o interceptor de fetch da aplicação o anexa como `Authorization: Bearer <token>` em toda chamada de API.

Para scraping você não precisa replicar o fluxo de login — capture o header `Authorization` de um HAR e use-o diretamente. O token normalmente dura de 1 a 24 horas; renove rodando o login novamente quando o scraping quebrar com 401.

```python
headers = {
    "Authorization": "Bearer eyJhbGciOi...",   # from HAR
    "Content-Type": "application/json",
    "Accept": "application/json",
}
```

Algumas SPAs também enviam um header CSRF ou de requisição assinada (`X-CSRF-Token`, `X-Requested-With: XMLHttpRequest`) — copie esses do HAR também.

## Pagination em APIs de SPA

Os três formatos comuns:

- **Cursor (mais comum em stacks modernas):** `?cursor=<opaque>&limit=20` → a resposta tem o campo `nextCursor` ou `next_token`
- **Offset/limit:** `?offset=20&limit=20` → a resposta tem uma contagem `total`
- **Número de página:** `?page=2&per_page=20` → a resposta tem `total_pages` ou `has_next`

Se a API for GraphQL, veja `graphql.md` — conexões com cursor no estilo Relay dominam.

## Roteamento em SPAs e o que isso significa para scraping

Rotas de SPA não disparam recarregamentos completos de página — elas apenas trocam componentes e puxam um novo JSON. **Você não pode "rastrear URLs"** do mesmo jeito que faria em um site renderizado no servidor. Duas opções:

1. **Identifique o endpoint de API** por trás de cada rota e chame-o diretamente (preferível — veja o caminho (b) acima)
2. **Conduza um navegador até cada rota** e leia o DOM renderizado (lento — veja o caminho (c))

Tentar dar GET na URL de uma rota interna de SPA com httpx vai retornar a mesma casca quase vazia da página inicial — a rota é interpretada no cliente.

## Pegadinhas

- **Skeleton loaders enganam heurísticas de "esperar carregar".** Uma página que renderiza caixas cinzas de placeholder durante o fetch vai parecer "carregada" para `page.wait_for_load_state("networkidle")`, mas os dados reais ainda não estão lá. Espere por um seletor específico que só aparece quando os dados populam, não por um timeout genérico.
- **Avisos de mismatch de hydration ≠ sinal de scraping.** Frameworks modernos imprimem avisos no console sobre mismatches de hydration mesmo em páginas saudáveis. Não use a saída do console como critério de falha.
- **`__NEXT_DATA__` pode ser enorme.** O payload de hydration de uma página complexa pode ter 1–5 MB de JSON. Parseie de forma incremental se memória importar; os dados que você realmente quer costumam ser uma pequena fatia de `props.pageProps.<something>`.
- **Service workers fazem cache agressivo.** Um scraper abrindo um navegador real pode cair em uma resposta em cache desatualizada servida pelo service worker da SPA. Desative service workers no contexto do navegador (no Playwright: `context.set_offline(False)` não basta; use `context.add_init_script` para neutralizar `navigator.serviceWorker`).
- **Não dê grep no view-source por uma string que você vê no DOM renderizado.** Se a string foi adicionada por JS após a hydration, ela não está no HTML. Use o DOM renderizado (`page.content()` do Playwright) ou rastreie até a chamada de API que a produziu.
- **Hash-routing (`/#/route`).** SPAs mais antigas usam rotas com hash; o fragmento nunca chega ao servidor, então logs server-side e filtros por URL no HAR parecem errados. A API de dados ainda usa caminhos normais — foque nas entradas XHR/fetch.

## Relacionados

- `graphql.md` — SPAs modernas frequentemente usam GraphQL como API interna
- `../discovery/har-driven-workflow.md` — capturar as chamadas de API reais por trás de uma UI SPA
- `../discovery/devtools-workflow.md` — encontrar payloads de hydration e endpoints de API em uma sessão ao vivo
- `../browser-automation/browser-techniques.md` — quando você realmente precisa conduzir um navegador real
- `nextjs-app-router-rsc.md` — extração de dados flight do App Router / RSC (o formato moderno do Next.js)
- `embedded-bi-dashboard.md` — uma subespécie de SPA (analytics embutido)
