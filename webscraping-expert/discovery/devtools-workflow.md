# Fluxo de Inspeção no DevTools

Como encontrar a requisição de API certa quando os dados de um site carregam via XHR/Fetch.

## Princípio central

**Comece por um valor visível, não pela lista de requisições.** Tentar adivinhar qual das 80 XHRs tem seus dados é perda de tempo. Em vez disso, busque por um texto que você consegue ver na página — ele vai apontar para a resposta exata.

## Passo a passo

### 1. Escolha um texto âncora único

Algo visível na página que seja:
- **Único** (não vai bater com outras requisições por acidente)
- **Específico para os dados que você quer** (se quer pontuações de países, escolha um país + pontuação; não um rótulo de interface)
- **Improvável de ser renderizado no client-side** (números brutos são melhores que texto formatado, porque a formatação pode acontecer em JS)

Boas âncoras:
- Nome de um país + um valor específico: `Netherlands 2.05`
- Um timestamp que aparece na tela: `2024-11-15 14:30`
- Um preço ou contagem específica: `131.87 EUR/MWh`
- Um ID de artigo único

Âncoras ruins:
- "Download" (rótulo de botão, aparece em todo lugar)
- "Results" (título de seção da página)
- Símbolo de moeda sozinho (`€`)

### 2. Abra o DevTools Network com persistência

1. F12 (ou Cmd+Opt+I no Mac)
2. Vá para a **Network tab**
3. Marque ☑ **Preserve log** (para sobreviver a recarregamentos/navegação de página)
4. Clique em 🚫 para limpar as requisições existentes
5. Recarregue a página (Cmd+R / Ctrl+R)

### 3. Filtre para XHR/Fetch

Na barra de ferramentas da Network tab:
- Clique no chip de filtro **Fetch/XHR** (oculta assets estáticos)
- Ou digite `is:xhr` na caixa de filtro

### 4. Busque pelo texto âncora

- Clique no ícone 🔍 **Search** no canto superior esquerdo do DevTools (NÃO na caixa de filtro)
- Ou pressione Ctrl+F / Cmd+F dentro do painel Network
- Cole seu texto âncora
- Pressione Enter

O DevTools vai buscar nos **corpos das respostas (response bodies)** e destacar correspondências. Cada correspondência leva você à requisição exata e à linha da resposta.

### 5. Escolha a melhor requisição

Se múltiplas requisições corresponderem, prefira nesta ordem:
1. **API JSON limpa** — resposta `application/json`, pequena, estruturada
2. **GraphQL** — geralmente POST para `/graphql`, body JSON com campo `query`
3. **Fragmento HTML com seus dados** — viável se estruturado
4. **Página HTML renderizada** — faça parse com BeautifulSoup (último recurso)

Evite requisições que:
- Tenham uma resposta enorme composta majoritariamente de analytics ou dados de rastreamento
- Sejam upgrades de WebSocket
- Retornem os mesmos dados em múltiplos formatos (escolha a de JSON)

### 6. Copy as cURL

Clique com o botão direito na requisição → **Copy** → **Copy as cURL (bash)** (no Windows use a variante "cmd" apenas se necessário)

### 7. Limpe o curl

Antes de executar:
- Remova headers de autenticação de que você não precisa (rastreadores, cookies de teste A/B)
- Mantenha os obrigatórios: `Authorization`, `Cookie` (auth), `Referer`, `Origin`, `X-Requested-With`
- Converta para Python:
  ```python
  # curl --data-raw '{"a":1}' -H 'Content-Type: application/json' ...
  import requests
  r = requests.post(URL, json={"a": 1}, headers=HEADERS, cookies=COOKIES)
  ```

## Casos especiais

### Single-page app (Next.js, React, Vue)

Verifique:
- `/api/v1/*` — padrão comum de API interna
- `/_next/data/{buildId}/{path}.json` — dados SSG/SSR do Next.js
- `__NEXT_DATA__` no HTML da página (`view-source:`) — payload inicial embutido

### Exige login

O curl do DevTools inclui seu cookie de sessão. Duas opções:
1. **Curta duração:** use o curl diretamente (válido enquanto a sessão estiver ativa)
2. **Longa duração:** replique o fluxo de login programaticamente (endpoint de login → armazene cookies → use a sessão)

```python
s = requests.Session()
s.post(LOGIN_URL, data={"user": U, "pass": P})
# s.cookies now has session — use for subsequent requests
r = s.get(API_URL)
```

### Paginação

Procure por query params na requisição correspondente:
- `?page=2&limit=50`
- `?offset=100&limit=50`
- `?cursor=eyJ...` (cursor opaco, normalmente em um campo da resposta como `next_cursor`)
- header `Link` com `rel="next"` (estilo GitHub)

Implemente:
```python
page = 1
while True:
    r = s.get(URL, params={"page": page})
    data = r.json()
    if not data["items"]: break
    yield from data["items"]
    page += 1
```

### GraphQL

A resposta mostra a `query` e as `variables`:
```python
r = requests.post(
    "https://site.com/graphql",
    json={"query": "query($id:ID!){ user(id:$id){ name } }", "variables": {"id": 42}},
    headers={"x-api-key": "..."}
)
```

### Botões de download

O download de arquivo geralmente dispara um GET que retorna binário (frequentemente `application/octet-stream` ou `application/pdf`). O DevTools mostra da mesma forma — faça Copy as cURL, use:
```python
r = requests.get(URL, stream=True)
with open("file.pdf", "wb") as f:
    for chunk in r.iter_content(8192):
        f.write(chunk)
```

## O que enviar de volta

Ao pedir ajuda ao usuário, seja específico:

> "Na página você consegue ver `2.05` ao lado de Germany para water stress.
> Por favor:
> 1. Abra o DevTools → Network tab → ☑ Preserve log
> 2. Recarregue a página
> 3. Filtre para Fetch/XHR
> 4. Clique em 🔍 Search → cole `2.05`
> 5. Ele vai destacar as requisições correspondentes
> 6. Clique com o botão direito na resposta JSON com esse valor → Copy → Copy as cURL
> 7. Cole aqui"
