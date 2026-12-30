# Salesforce Experience Cloud (Aura / Lightning Community)

Portais Salesforce voltados ao público — usados por empresas, governos, ONGs e fornecedores SaaS no mundo todo para sites de clientes/comunidades. Formato comum de URL: `<tenant>.my.site.com` ou `<tenant>.force.com`.

O ponto interessante: a maioria desses portais expõe **métodos Apex acessíveis sem autenticação** via framework Aura. Se você encontrar o método certo, obtém JSON limpo.

## Quando você vê isso

- A URL contém `.my.site.com`, `.force.com`, `.lightning.force.com` ou um login com marca Salesforce
- A aba Network do DevTools mostra requisições para `/s/sfsites/aura?...&aura.ApexAction.execute=1`
- O corpo da requisição contém os campos de formulário `aura.context` e `aura.token`
- Os headers de resposta incluem `X-SFDC-*` (ex.: `X-SFDC-Request-Id`)
- O código-fonte da página menciona `Aura.initApplication` ou `forceCommunity`

## Como funciona

Aura é o framework de Lightning Components da Salesforce. O navegador envia POST de "actions" serializadas para um único endpoint:

```
POST https://<tenant>.my.site.com/s/sfsites/aura?r=5&aura.ApexAction.execute=1
Content-Type: application/x-www-form-urlencoded

message=<urlencoded JSON describing the action>
&aura.context=<urlencoded JSON: { mode, fwuid, app, loaded, ... }>
&aura.pageURI=<urlencoded current page path>
&aura.token=<auth token, or "null" for public actions>
```

Cada `action` referencia:
- `descriptor`: geralmente `aura://ApexActionController/ACTION$execute`
- `params.classname`: nome de uma classe Apex (ex.: `MyAppController`)
- `params.method`: um método nessa classe (ex.: `searchRecords`)
- `params.params`: um objeto JSON passado como argumentos do método

A resposta envolve o valor de retorno em duas camadas:
```json
{
  "actions": [{
    "state": "SUCCESS",
    "returnValue": {
      "returnValue": { "records": [...], "totalRecords": 400 },
      "cacheable": false
    }
  }]
}
```

## Padrão — requisição mínima

```python
import json
from urllib.parse import quote
import curl_cffi.requests as cffi_requests

BASE = "https://tenant.my.site.com"
AURA_URL = f"{BASE}/s/sfsites/aura?r=5&aura.ApexAction.execute=1"
PAGE_URI = "/s/some-page/inner-route"

# Aura context — `fwuid` and `loaded` come from the live site (see "fwuid" section below)
FWUID = "<copy from a live DevTools request>"
APP_LOADED = "<also from DevTools>"

AURA_CONTEXT = quote(json.dumps({
    "mode": "PROD",
    "fwuid": FWUID,
    "app": "siteforce:communityApp",
    "loaded": {"APPLICATION@markup://siteforce:communityApp": APP_LOADED},
    "dn": [], "globals": {}, "uad": True,
}, separators=(",", ":")), safe="")


def build_message(classname: str, method: str, params: dict) -> str:
    payload = {"actions": [{
        "id": "77;a",
        "descriptor": "aura://ApexActionController/ACTION$execute",
        "callingDescriptor": "UNKNOWN",
        "params": {
            "namespace": "",
            "classname": classname,
            "method": method,
            "params": params,
            "cacheable": False,
            "isContinuation": False,
        },
    }]}
    return quote(json.dumps(payload, separators=(",", ":")), safe="")


def call_apex(classname: str, method: str, params: dict) -> dict:
    body = (
        f"message={build_message(classname, method, params)}"
        f"&aura.context={AURA_CONTEXT}"
        f"&aura.pageURI={quote(PAGE_URI, safe='')}"
        f"&aura.token=null"
    )
    r = cffi_requests.post(
        AURA_URL,
        data=body,
        headers={
            "content-type": "application/x-www-form-urlencoded; charset=UTF-8",
            "origin": BASE,
            "referer": f"{BASE}{PAGE_URI}",
            "x-sfdc-lds-endpoints": f"ApexActionController.execute:{classname}.{method}",
        },
        impersonate="chrome",
        timeout=30,
    )
    r.raise_for_status()
    action = r.json()["actions"][0]
    if action.get("state") != "SUCCESS":
        raise RuntimeError(f"Aura {action.get('state')}: {action.get('error')}")
    return action["returnValue"]["returnValue"]


# Usage
result = call_apex(
    classname="MyAppController",
    method="searchRecords",
    params={"pageNumber": 1, "pageSize": 250, "from": "2024-01-01", "to": "2024-12-31"},
)
records = result["records"]
total = result["totalRecords"]
```

## Descobrindo a classe Apex + método

O `classname` e o `method` vêm do site em execução. Três formas confiáveis:

1. **Aba Network do DevTools** → clique em qualquer POST de action → corpo da requisição. O `classname` e o `method` ficam visíveis (URL-decoded) nos dados do formulário.
2. **O header de requisição `x-sfdc-lds-endpoints`** é a fonte mais limpa. Ele contém `ApexActionController.execute:MyController.myMethod`.
3. **Arquivo HAR** → busque com grep por `descriptor.*ApexAction` ou `x-sfdc-lds-endpoints`.

## `fwuid` — UID do framework, rotaciona em upgrades da org

`fwuid` é um hash que identifica a versão do framework Aura implantada nessa org Salesforce. **Ele rotaciona quando a Salesforce atualiza a org do cliente** (a cada poucas semanas/meses).

**Sintomas de `fwuid` expirado:** a resposta é:
```json
{"actions": [{"state": "INCOMPLETE", "error": [{"exceptionType": "aura:ClientOutOfSync"}]}]}
```
ou contém a string `aura:fwuidNotFound`.

**Recuperação:** busque um `fwuid` fresco em uma página ao vivo. Mais simples: faça GET na URL da página, parseie a resposta HTML, encontre o JS inline que define `Aura.initApplication({...})` ou similar e extraia `fwuid`. Ou tenha um helper de fallback que busca novamente quando vê o erro e refaz a tentativa.

**Mitigação em produção:** não deixe `fwuid` hardcoded no código-fonte. Leia de variável de ambiente ou de um cache atualizável, com atualização automática ao receber o erro `ClientOutOfSync`.

## Limites silenciosos de `pageSize`

Métodos Apex da Salesforce frequentemente têm um limite hardcoded no servidor para `pageSize`. Você pode pedir 1000 e receber 250. **Sempre teste o limite real antes de desenhar o loop de pagination:**

```python
result = call_apex(..., params={"pageNumber": 1, "pageSize": 1000})
actual_cap = len(result["records"])  # likely much less than 1000
```

Limites comuns observados na prática: 200, 250, 500. Planeje de acordo.

## Padrões de pagination

APIs Aura geralmente usam `pageNumber` + `pageSize`. Dois estilos:

**Estilo 1 — total conhecido:**
```python
total = first_page["totalRecords"]
pages = math.ceil(total / page_size)
for p in range(1, pages + 1):
    yield from call_apex(..., params={"pageNumber": p, "pageSize": page_size})["records"]
```

**Estilo 2 — buscar até página incompleta:**
```python
page = 1
while True:
    records = call_apex(..., params={"pageNumber": page, "pageSize": page_size})["records"]
    if not records:
        break
    yield from records
    if len(records) < page_size:
        break  # last page
    page += 1
```

O Estilo 2 é mais seguro quando `totalRecords` tem bugs ou está ausente.

## Fatiamento por ano quando os resultados excedem limites de consulta

O SOQL da Salesforce tem limite rígido de 50.000 linhas por consulta (e métodos Apex frequentemente impõem limites próprios ainda menores). Se o seu conjunto completo de resultados exceder o limite, fatie por um campo de data e concatene:

```python
seen = set()
for year in range(2015, today.year + 1):
    params = {"from": f"{year}-01-01", "to": f"{year}-12-31", ...}
    for rec in iter_paginated(params):
        if rec["Id"] in seen:
            continue  # cross-slice dedup
        seen.add(rec["Id"])
        yield rec
```

O conjunto `seen` é essencial porque fatias adjacentes podem retornar o mesmo registro se uma fronteira de data cruzar sua lógica de filtro.

## Autenticação — quando você precisa dela

A maioria dos portais públicos de comunidade Salesforce expõe pelo menos um método Apex anônimo (tipicamente um método de "search" ou "list"). Envie `aura.token=null` e funciona.

Se o método exigir login, você receberá `"state": "ERROR"` com `"exceptionType": "AuraHandledException"` e uma indicação de redirecionamento para login. Nesse caso:

1. Execute um fluxo de login via Playwright uma vez
2. Capture o cookie `sid` + o `aura.token` de uma resposta de rede
3. Reutilize ambos em `requests` para coletas em volume (veja `../browser-automation/`)

## Pegadinhas

- A URL do endpoint precisa incluir `?r=<small_int>` e `aura.ApexAction.execute=1`. O valor de `r` é um contador; reutilizar `5` funciona bem.
- `message`, `aura.context`, `aura.pageURI`, `aura.token` precisam todos de URL-encoding. Use `urllib.parse.quote(..., safe='')` por segurança.
- A resposta é JSON, mas o formato externo é `{"actions": [...]}` — mesmo em chamadas de ação única. Sempre navegue até `["actions"][0]["returnValue"]["returnValue"]`.
- `state` pode ser `SUCCESS`, `ERROR` ou `INCOMPLETE`. Apenas `SUCCESS` é utilizável.
- `cacheable: false` geralmente deve permanecer false para scraping — cache é para UX do navegador, irrelevante aqui.
- O header `Referer` deve corresponder à página de onde a ação se originaria naturalmente. Alguns sites validam isso ocasionalmente.

## Relacionados

- `../discovery/har-driven-workflow.md` — extrair `classname`, `method`, `fwuid` e o formato completo da requisição a partir de um arquivo HAR
- `../browser-automation/session-cache.md` — capturar cookie `sid` + `aura.token` via login com Playwright
