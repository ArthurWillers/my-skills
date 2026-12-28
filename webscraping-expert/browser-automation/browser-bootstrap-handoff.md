# Browser bootstrap → HTTP handoff

Um padrão de otimização de custos: suba um navegador real **uma vez** para passar por um desafio inicial (cookies renderizados via JS, sonda anti-bot, Cloudflare Turnstile, token de sessão opaco), capture os cookies/headers resultantes, feche o navegador e faça todas as requisições subsequentes com um cliente HTTP barato (`curl_cffi`, `httpx`, `requests`).

Navegadores são caros — RAM, tempo de inicialização, limites de paralelismo, superfície de detecção. Clientes HTTP são baratos. Quando a proteção do site só dispara no carregamento inicial da página (ou em uma página específica de "Aceitar termos") e os endpoints de dados reais são JSON simples, esse padrão entrega o melhor dos dois mundos.

## Quando isso se aplica

Procure por um destes sinais — quando o site apresentar *qualquer* um deles, é provável que esse padrão funcione:

- O primeiro GET retorna uma página de desafio apenas em JS (script rotativo, cookie criptografado, tela intermediária "Checking your browser"); requisições subsequentes com o cookie definido se comportam normalmente
- A entrada inicial define um cookie de token de sessão opaco (`__cf_bm`, `incap_ses_*`, `_abck`, `XSRF-TOKEN`, ID de sessão customizado) que o endpoint da API exige; depois que você o tem, a API não desafia novamente
- Página de termos de serviço / verificação de idade precisa ser aceita via POST (estilo `__doPostBack` ou clique em botão) antes que os endpoints de dados fiquem acessíveis
- Um header de sessão customizado ou token CSRF gravado no DOM via JS precisa ser capturado ao vivo, mas não expira durante o tempo de vida da sessão
- TLS / fingerprint passam pelo Chrome real — útil quando a personificação do `curl_cffi` sozinha não basta, mas uma cópia manual de cookies resolve

Se a proteção desafiar novamente a cada requisição, ou se os dados forem calculados no client-side após um pipeline JS, esse padrão não vai funcionar — use automação completa de navegador (`browser-techniques.md`).

## Padrão

Três etapas: **bootstrap** em um navegador real, **handoff** dos cookies/headers para um cliente HTTP e **bulk** de todas as requisições de dados via HTTP.

```python
from playwright.sync_api import sync_playwright
from curl_cffi import requests as cffi_requests

def bootstrap_session(entry_url: str) -> dict:
    """Drive a real browser through the initial challenge and return the
    cookies + extra headers needed to replay as cheap HTTP."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                       "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
            viewport={"width": 1920, "height": 1080},
        )
        page = context.new_page()

        # Capture any custom session header the server emits in a response
        captured_headers: dict[str, str] = {}
        def on_response(resp):
            for h_name in ("x-example-session", "x-example-csrf"):
                if v := resp.headers.get(h_name):
                    captured_headers[h_name] = v
        page.on("response", on_response)

        page.goto(entry_url, wait_until="networkidle", timeout=60_000)
        # Optional: dismiss a terms-accept modal, click into the data section, etc.
        # page.click("button:has-text('Accept')")
        # page.wait_for_selector(".search-form", timeout=30_000)

        cookies = context.cookies()
        ua = page.evaluate("navigator.userAgent")
        browser.close()

    return {
        "cookies": {c["name"]: c["value"] for c in cookies},
        "user_agent": ua,
        "extra_headers": captured_headers,
    }

def bulk_fetch(api_url: str, session_state: dict, params: dict | None = None):
    """Use the cheap HTTP path with the captured state."""
    return cffi_requests.get(
        api_url,
        cookies=session_state["cookies"],
        headers={
            "User-Agent": session_state["user_agent"],
            **session_state["extra_headers"],
        },
        params=params,
        impersonate="chrome",
        timeout=60,
    )
```

## Escolhendo o que capturar

Três coisas viajam do navegador → cliente HTTP:

1. **Cookies.** Sempre. Tanto first-party quanto third-party (alguns desafios gravam cookies em um domínio de CDN).
2. **User-Agent.** Leia de `navigator.userAgent` em vez de fixar no código — alguns desafios verificam isso.
3. **Headers customizados.** Qualquer coisa que o servidor retornou e que o JS lê e ecoa de volta em seguida. Descubra via `page.on("response")` ou inspecionando as chamadas XHR pós-desafio em um HAR.

NÃO leve adiante: o `localStorage` completo do Playwright (o cliente HTTP não consegue replicar o estado JS em tempo de execução), service workers ou estado de fingerprint do navegador. Se a API acabar precisando disso, o padrão não se aplica e você precisa de automação completa de navegador.

## Quando o tempo de vida da sessão importa

Sessões capturadas expiram. Estratégias conforme a duração:

- **Longa duração (horas+):** faça o bootstrap uma vez no início da execução, colete tudo em uma única sessão e descarte. Este é o caso comum.
- **Média (~30 min, ex.: Cloudflare `__cf_bm`):** faça o bootstrap, colete até receber 4xx e refaça o bootstrap. Envolva o fetch HTTP em lógica de retry que reexecute `bootstrap_session()` em 403/401.
- **Curta ou por página:** se cada página exige um novo desafio, o padrão não economiza dinheiro — vá direto para navegador completo.

Para detectar expiração no meio da execução, observe se o cliente HTTP passa subitamente a receber de volta o HTML original do desafio (em vez de JSON), ou respostas 403/401 que passam a funcionar após um novo bootstrap.

## Paralelização

Uma sessão capturada geralmente pode ser reutilizada entre **threads** (os cookies + headers são stateless do ponto de vista do servidor). Mas:

- A maioria dos sites vincula a sessão ao **IP** que executou o bootstrap. Passe todas as requisições HTTP pelo mesmo proxy/IP que executou o navegador, não por um pool rotativo.
- Alguns poucos sites vinculam a sessão a um **ID de sessão** server-side que permite no máximo N requisições concorrentes (frequentemente 1 ou 5). Ao atingir o limite, você recebe erros 5xx serializados. Teste o paralelismo com um lote pequeno antes de escalar.
- Se precisar de escala horizontal de verdade, execute **múltiplos bootstraps de navegador** em paralelo (cada um em um IP sticky distinto) e monte um pool com as sessões capturadas.

## Pegadinhas

- **Cookies têm um campo `expires` — respeite-o.** Uma sessão capturada ao meio-dia com cookies que expiram às 13h vai começar a falhar silenciosamente às 13h. Leia `c["expires"]` e renove antes disso.
- **Alguns cookies são `httpOnly` e não aparecem em `document.cookie`** — mas `context.cookies()` do Playwright os retorna. Se você ficar tentado a ler cookies via avaliação de JS, vai perder os mais importantes. Use a API de contexto.
- **Detecção de headless acontece durante o bootstrap.** O Chromium padrão do Playwright é detectável (`navigator.webdriver === true`). Use `patchright`, `playwright-stealth` ou `playwright.chromium.launch_persistent_context(channel="chrome")` para vencer as sondas comuns. Veja `browser-techniques.md`.
- **O navegador pode adicionar headers que seu cliente HTTP não adiciona.** `Sec-Fetch-Site`, `Sec-Ch-Ua`, `Accept-Language` — estes são definidos automaticamente pelo Chrome e um servidor pode exigi-los. O `impersonate="chrome"` do `curl_cffi` reproduz o conjunto comum; se a API ainda retornar 403, capture os headers reais da chamada XHR pós-desafio no HAR e copie-os literalmente.
- **Incompatibilidade de fingerprint TLS é o assassino silencioso.** O navegador do bootstrap apresenta o fingerprint JA3/JA4 do Chrome; `requests` ou `httpx` apresentam o do Python. Algumas stacks anti-bot (notadamente Akamai) registram o JA3 da requisição que definiu o cookie e rejeitam requisições subsequentes com um JA3 diferente carregando o mesmo cookie. Use sempre `curl_cffi.requests` com `impersonate="chrome<version>"` compatível com a versão do navegador, nunca `httpx` puro.
- **Desafio JavaScript dispara novamente após navegação.** Cookies definidos em `/login` podem não valer para `/api/v1/data` se o desafio rodar por rota. Faça o bootstrap visitando a URL mais *profunda* possível sem autenticação, não apenas a página inicial.
- **O custo de re-bootstrap se acumula.** Se a sessão expira a cada 5 minutos e você refaz o bootstrap toda vez, a economia desaparece. Faça o perfil de ponta a ponta antes de se comprometer com esse padrão.

## Relacionados

- `browser-techniques.md` — automação completa de navegador; use quando este handoff não funcionar
- `session-cache.md` — fazer cache da sessão capturada entre execuções para evitar re-bootstrap quando os cookies ainda estiverem válidos
- `../anti-bot/error-decoders.md` — reconhecer quando um 4xx significa "sua sessão expirou" vs "a API realmente rejeitou você"
- `../networking/sticky-sessions.md` — fixar requisições HTTP no mesmo IP que executou o bootstrap
