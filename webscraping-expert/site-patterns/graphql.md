# GraphQL

Um único protocolo de transporte usado por apps de todos os tamanhos — de pequenos dashboards SaaS a redes sociais em escala planetária. Depois que você o reconhece, fazer scraping de um backend GraphQL costuma ser *mais fácil* do que de um REST: o formato da query é explícito, a pagination é padronizada e um único endpoint cobre tudo. O detalhe é que "GraphQL" no mundo real abrange três modelos de segurança bem diferentes, e o formato de transporte não é tão uniforme quanto a especificação sugere.

## Quando você vir isso

Reconheça GraphQL por qualquer um destes sinais:

- Um POST para um caminho como `/graphql`, `/api/graphql`, `/query`, `/v1/graphql` ou `/gql`
- O body da requisição contém as chaves `query`, `variables`, `operationName` ou `extensions.persistedQuery`
- A resposta é sempre HTTP **200** no formato `{"data": ..., "errors": [...]}` — erros NÃO voltam como 4xx/5xx
- O bundle do frontend referencia `apollo-client`, `relay-runtime`, `urql`, `graphql-request` ou `@apollo/client`
- Header de requisição `apollo-require-preflight: true` (prevenção de CSRF do Apollo) ou `x-apollo-operation-name`
- Conexões com edges nas respostas trazendo `pageInfo.{hasNextPage, endCursor}` (especificação Relay)

## Como funciona (o protocolo)

Uma requisição GraphQL é apenas **um POST carregando uma string em sintaxe GraphQL mais um dict de variables**. O servidor faz o parse, valida contra o schema, executa os resolvers e retorna JSON.

As três coisas de que você precisa para enviar uma query válida:

1. **`query`** — o documento GraphQL como string. Enviado literalmente ou substituído por um identificador (veja "Três modos de operação" abaixo).
2. **`variables`** — um objeto JSON com os valores tipados referenciados na query (`$id`, `$first`, `$after`, etc.).
3. **`operationName`** *(opcional)* — a operação nomeada a executar quando o documento define múltiplas.

O formato de transporte padrão é **`Content-Type: application/json`**. Alguns servidores também aceitam GET (`?query=...&variables=...`) para queries somente leitura passíveis de cache — útil porque respostas GET podem bater em uma CDN. Alguns grandes players enviam o body como `application/x-www-form-urlencoded`; veja "Variantes de formato de transporte (wire format)" abaixo.

## Três modos de operação

O modo em que o servidor opera determina o que você pode enviar.

### 1. Queries ad-hoc (API aberta)

O servidor aceita documentos GraphQL arbitrários. Você escreve a própria query e faz POST. Esse é o modo mais fácil e é comum em APIs SaaS B2B, endpoints GraphQL voltados a desenvolvedores e apps menores.

```python
import httpx

resp = httpx.post(
    "https://api.example.com/graphql",
    json={
        "query": """
            query GetUser($login: String!) {
              user(login: $login) { id name avatarUrl }
            }
        """,
        "variables": {"login": "octocat"},
        "operationName": "GetUser",
    },
    headers={"Authorization": "Bearer <token>"},
)
data = resp.json()["data"]
```

### 2. Automatic Persisted Queries (APQ)

Otimização do Apollo: o cliente primeiro envia apenas um **hash SHA-256** da query. Se o servidor a tiver em cache, executa e retorna os dados. Se não tiver, retorna `{"errors":[{"extensions":{"code":"PERSISTED_QUERY_NOT_FOUND"}}]}`. O cliente tenta mais uma vez com o hash E a query completa; o servidor guarda o mapeamento em cache para chamadas futuras.

Reconheça APQ pelo envelope `extensions.persistedQuery`:

```python
import hashlib, json, httpx

query = "query GetUser($login: String!) { user(login: $login) { id name } }"
sha = hashlib.sha256(query.encode()).hexdigest()

def call(send_query: bool):
    body = {
        "operationName": "GetUser",
        "variables": {"login": "octocat"},
        "extensions": {"persistedQuery": {"version": 1, "sha256Hash": sha}},
    }
    if send_query:
        body["query"] = query
    return httpx.post("https://api.example.com/graphql", json=body)

r = call(send_query=False)
if r.json().get("errors", [{}])[0].get("extensions", {}).get("code") == "PERSISTED_QUERY_NOT_FOUND":
    r = call(send_query=True)
print(r.json()["data"])
```

Para scraping, normalmente você pula a primeira etapa e já envia a query completa — APQ é uma otimização de cache, não um mecanismo de segurança.

### 3. Persisted queries estritas (somente registradas)

O servidor só executa queries **pré-registradas em tempo de build**. Queries ad-hoc são rejeitadas. O cliente envia apenas um identificador — às vezes um hash SHA-256, às vezes um inteiro ou string opaca (`doc_id`, `query_id`, `id`).

Esse é o modo mais difícil: você precisa **extrair o ID da query registrada** do frontend.

Onde encontrar:
- Busque o nome da operação no bundle JS (`grep -ro "GetUserProfile" dist/`) — geralmente fica ao lado do ID
- Olhe o body real da requisição no HAR/devtools — o cliente envia o ID diretamente
- Alguns frameworks embutem o manifesto completo de queries registradas em uma global como `__APOLLO_QUERY_MANIFEST__` ou similar

**Pegadinha operacional:** esses IDs estão atrelados a um build específico do frontend. Quando o site faz deploy, os IDs mudam. Scrapers em produção precisam **re-extrair os IDs no início de cada execução** (ou fixar um manifesto capturado e aceitar quebra no deploy).

## Padrão — scraper mínimo com pagination por cursor

A pagination em GraphQL é dominada pela especificação **Relay Cursor Connections**. Um campo de conexão expõe `edges[].node` mais um `pageInfo { hasNextPage endCursor }`. A pagination usa `first: N, after: <cursor>` (para frente) ou `last: N, before: <cursor>` (para trás).

```python
import httpx

QUERY = """
query Posts($username: String!, $first: Int!, $after: String) {
  user(username: $username) {
    posts(first: $first, after: $after) {
      edges { node { id title createdAt } }
      pageInfo { hasNextPage endCursor }
    }
  }
}
"""

def iter_posts(username: str, page_size: int = 50):
    after = None
    with httpx.Client(timeout=30) as client:
        while True:
            r = client.post(
                "https://api.example.com/graphql",
                json={
                    "query": QUERY,
                    "variables": {"username": username, "first": page_size, "after": after},
                },
                headers={"Authorization": "Bearer <token>"},
            )
            payload = r.json()
            if payload.get("errors"):
                raise RuntimeError(f"GraphQL errors: {payload['errors']}")
            conn = payload["data"]["user"]["posts"]
            for edge in conn["edges"]:
                yield edge["node"]
            if not conn["pageInfo"]["hasNextPage"]:
                return
            after = conn["pageInfo"]["endCursor"]
```

Menos comuns, mas você também encontrará:
- **Pagination por offset**: `query Posts($limit: Int, $offset: Int)` — APIs mais antigas ou fora do padrão Relay
- **`pageInfo.hasMore` / `nextToken`** — fora da especificação, mas funcionalmente equivalente
- **Sem wrapper de conexão**: a query retorna uma lista simples e um campo separado de "token da próxima página"

## Descoberta de schema via introspection

Servidores GraphQL podem descrever seu próprio schema por meio da query especial `__schema`:

```graphql
query { __schema { types { name fields { name type { name kind } } } } }
```

Em APIs de dev / B2B, isso normalmente fica habilitado e entrega o grafo de tipos completo — valiosíssimo para montar queries sem ler código de frontend. Em apps de consumo em produção, quase sempre fica **desabilitado** (retorna "GraphQL introspection is not allowed"), mas vale fazer esse teste gratuito de 30 segundos primeiro. Se estiver desabilitado, recorra à leitura do bundle JS ou do HAR.

## Variantes de formato de transporte (wire format)

A maioria dos servidores espera `Content-Type: application/json` com o body `{"query": "...", "variables": {...}}`. Duas variantes que vale conhecer:

**GET com query string.** Alguns servidores (especialmente os servidos por CDN com Apollo) aceitam requisições GET com `?query=...&variables=<urlencoded-json>&operationName=...`. Útil porque a resposta pode ser cacheada na CDN. Frequentemente usado junto com APQ para manter URLs curtas — apenas o hash e as variables trafegam na URL.

**Body form-urlencoded.** Algumas grandes plataformas sociais enviam GraphQL como **`application/x-www-form-urlencoded`** com o identificador da query (ex.: `doc_id` ou `query_hash`), `variables` serializado em JSON string e um campo de nome de operação — tudo embutido como campos de formulário. Continua sendo GraphQL, apenas com um formato de transporte incomum combinado a persisted queries estritas identificadas por um inteiro ou ID opaco. Reconheça por `doc_id=<integer>` (ou equivalente) e `variables=<urlencoded-JSON>` em um body de formulário onde você esperaria JSON. Quaisquer headers de auth/anti-bot enviados junto (tokens CSRF, IDs anti-spam, tokens de claim assinados) são **questões específicas do site**, não parte do contrato GraphQL — trate-os como qualquer outro desafio anti-bot daquele site, não como requisitos do GraphQL.

**`variables` encapsulado em base64.** Algumas implementações (comumente lojas de e-commerce que distribuem um SDK de frontend compartilhado) codificam `variables` como um **blob base64 de JSON** em vez de um objeto JSON literal. O body fica parecido com `variables=eyJjb3VudCI6MTAsImFmdGVyIjpudWxsfQ%3D%3D` — uma única string opaca onde você esperaria um objeto estruturado. Decodifique com `json.loads(base64.b64decode(unquote(blob)))`. A parte da query/hash persistido não muda; apenas `variables` carrega esse wrapper. Ao parametrizar para pagination, re-codifique o dict modificado de volta para base64 antes de enviar.

## GraphQL + REST híbrido

**Não presuma que um site que usa GraphQL usa apenas GraphQL.** Produtos grandes rotineiramente rodam um backend híbrido onde GraphQL atende queries de listas/grids/feeds e endpoints REST (geralmente `/api/v1/...`) cuidam de páginas de detalhe, ações de escrita e pagination por recurso. Ao inventariar um alvo, procure no HAR **tanto** `/graphql` quanto caminhos `/api/`, `/v1/`, `/rest/` — os dados que você quer podem estar em qualquer um dos dois lados, e os cursors / IDs / headers de auth usados pelo REST podem ser totalmente diferentes do fluxo GraphQL, mesmo no mesmo host.

## Pegadinhas

- **HTTP 200 + erros.** O código de status reflete apenas a saúde do transporte. `data` pode vir `null` enquanto `errors` está preenchido, ou `data` parcial pode coexistir com `errors` parciais. Sempre verifique ambos: `payload.get("errors")` primeiro, depois `payload["data"]`.
- **Limites de complexidade / custo, não limites de requisições.** Muitos servidores GraphQL aplicam rate limit pelo **custo da query** (profundidade, largura, número de nós resolvidos) em vez da contagem de requisições. Você pode ser bloqueado após uma única requisição gigante ou rodar consultas baratas sem limite. Se bater em `MAX_QUERY_COMPLEXITY` / `COST_EXCEEDED`, reduza o conjunto de campos selecionados ou divida em múltiplas queries menores — proxies e retries não vão ajudar.
- **Batching.** Alguns servidores aceitam um **array de operações** em uma única requisição: `[{query, variables}, {query, variables}]` e retornam `[{data, errors}, ...]` em ordem. Quando suportado, é um multiplicador gratuito de 5–10x no throughput sem custo extra de rate limit. Teste enviando um lote de 2 operações e veja se recebe de volta um array de 2 elementos.
- **Manifestos de persisted queries mudam a cada deploy.** Se você faz scraping de um servidor com persisted queries estritas, os IDs extraídos hoje podem ficar inválidos amanhã. Re-extraia a cada execução ou detecte `PersistedQueryNotFound` / equivalente e atualize.
- **Auth fica fora da query.** O GraphQL em si não define esquema de autenticação — tokens trafegam em headers HTTP (`Authorization: Bearer ...`) ou cookies, exatamente como em REST. SPAs costumam guardar o token no `localStorage` e anexá-lo em um interceptor; replique copiando o header de um HAR em vez de tentar fazer engenharia reversa do fluxo de login.
- **Diretivas `@defer` / `@stream`** retornam **respostas multipart** (`multipart/mixed`), não um único objeto JSON. O cliente recebe o payload inicial imediatamente e chunks adicionais via streaming. Raro em alvos de scraping, mas aparece em servidores Apollo/Relay modernos. Se `r.json()` falhar com erro de parse e a resposta for `multipart/mixed`, o motivo é esse — você precisa de um parser de streaming.
- **Subscriptions sobre WebSocket (`graphql-ws`, `graphql-transport-ws`).** Quase nunca são o alvo do scraping — são canais push em tempo real. Se vir upgrades de WebSocket para `/graphql`, são subscriptions; os dados também ficam acessíveis pelo endpoint normal de query em quase todos os casos.
- **Não confie em `operationName` para identificar a query.** É um rótulo para logging/roteamento. Duas requisições com o mesmo operationName podem carregar queries diferentes. Identifique pela própria string `query` (ou pelo hash / `doc_id` quando persistida).

## Relacionados

- `discovery/har-driven-workflow.md` — capturar operações GraphQL de uma sessão real
- `discovery/devtools-workflow.md` — localizar o endpoint `/graphql` e extrair bodies de queries
- `spa-frameworks.md` — hosts SPA são os clientes GraphQL mais comuns; tokens de auth geralmente vêm do `localStorage` da SPA
- `templated-cms-schema-drift.md` — variação de schema entre implantações também se aplica a GraphQL: o mesmo nome de operação pode retornar formatos ligeiramente diferentes entre tenants ou ambientes
