# Parser e Análise de Arquivos HAR

## O que é um arquivo HAR

HAR (HTTP Archive) é um formato JSON que registra **toda requisição e resposta de rede** feita pelo navegador durante uma sessão. É a forma mais completa de compartilhar a atividade de rede do navegador.

Um arquivo HAR contém, para cada requisição:
- URL completa da requisição, método, parâmetros de query
- Todos os headers da requisição (User-Agent, Cookie, Authorization, sec-ch-ua, sec-fetch-*, etc.)
- Corpo da requisição (dados POST, payload JSON)
- Todos os headers da resposta (Set-Cookie, Content-Type, Cache-Control, etc.)
- Corpo completo da resposta (HTML, JSON, CSS, etc.)
- Dados de tempo (blocked, DNS, SSL, connect, wait, receive)
- Cookies enviados e recebidos

**Quando pedir um HAR em vez de um curl:**
- O site faz múltiplas requisições para funcionar (login → token → dados)
- Você precisa ver todas as requisições, incluindo assets estáticos (revela a estrutura da API)
- O usuário não tem perfil técnico suficiente para encontrar uma requisição específica no DevTools
- Você quer verificar quais tokens de autenticação o site usa

---

## Como exportar um HAR

Peça ao usuário:
```
Para capturar todas as requisições de rede, por favor:
1. Abra o Chrome → DevTools (F12) → aba Network
2. ☑ Marque "Preserve log"
3. Navegue até a página alvo e interaja com ela (carregue dados, aplique filtros, etc.)
4. Clique no **ícone de download** (↓) na barra do Network → **"Export HAR (sanitized)..."**
   - Se a sanitização remover algo de que eu preciso (ex.: headers `Cookie` / `Authorization`), clique com o botão direito em qualquer lugar da lista de requisições → **"Save all as HAR with content"** para obter a versão sem sanitização
5. Salve o arquivo .har e compartilhe comigo

O HAR vai conter cada requisição + resposta, incluindo tokens de autenticação e cookies (ao usar a exportação sem sanitização).
```

---

## Analisador de HAR — extraia todas as requisições úteis

```python
import json
from pathlib import Path
from dataclasses import dataclass

@dataclass
class HarEntry:
    url: str
    method: str
    status: int
    content_type: str
    request_headers: dict
    request_cookies: dict
    query_params: dict
    post_data: str | None
    response_headers: dict
    response_body: str | None
    response_size: int
    time_ms: float

    def to_curl(self) -> str:
        """Reconstruct curl command from this entry."""
        parts = [f"curl -X {self.method} '{self.url}'"]
        skip = {"host", "content-length", "accept-encoding"}
        for name, value in self.request_headers.items():
            if name.lower() not in skip:
                parts.append(f"  -H '{name}: {value}'")
        if self.post_data:
            parts.append(f"  --data-raw '{self.post_data}'")
        return " \\\n".join(parts)

    def is_api(self) -> bool:
        return "json" in self.content_type or "xml" in self.content_type

    def is_html(self) -> bool:
        return "html" in self.content_type

    def has_auth(self) -> bool:
        headers_lower = {k.lower(): v for k, v in self.request_headers.items()}
        return bool(
            self.request_cookies
            or "authorization" in headers_lower
            or "x-api-key" in headers_lower
            or "x-auth-token" in headers_lower
        )


class HarParser:
    def __init__(self, har_path: Path):
        data = json.loads(har_path.read_text(encoding="utf-8"))
        self.entries = [self._parse_entry(e) for e in data["log"]["entries"]]
        self.creator = data["log"].get("creator", {})
        self.har_path = har_path

    def _parse_entry(self, e: dict) -> HarEntry:
        req = e["request"]
        resp = e["response"]
        return HarEntry(
            url=req["url"],
            method=req["method"],
            status=resp["status"],
            content_type=resp["content"].get("mimeType", ""),
            request_headers={h["name"]: h["value"] for h in req.get("headers", [])},
            request_cookies={c["name"]: c["value"] for c in req.get("cookies", [])},
            query_params={q["name"]: q["value"] for q in req.get("queryString", [])},
            post_data=req.get("postData", {}).get("text"),
            response_headers={h["name"]: h["value"] for h in resp.get("headers", [])},
            response_body=resp["content"].get("text"),
            response_size=resp["content"].get("size", 0),
            time_ms=e.get("time", 0),
        )

    def api_calls(self) -> list[HarEntry]:
        return [e for e in self.entries if e.is_api() and e.status < 400]

    def html_pages(self) -> list[HarEntry]:
        return [e for e in self.entries if e.is_html() and e.status < 400]

    def auth_requests(self) -> list[HarEntry]:
        return [e for e in self.entries if e.has_auth()]

    def find_data(self, search_text: str) -> list[HarEntry]:
        """Find entries whose response body contains a specific string."""
        results = []
        for e in self.entries:
            if e.response_body and search_text.lower() in e.response_body.lower():
                results.append(e)
        return results

    def get_cookies(self) -> dict:
        """Collect all cookies from all Set-Cookie headers."""
        cookies = {}
        for e in self.entries:
            for name, value in e.response_headers.items():
                if name.lower() == "set-cookie":
                    # Parse cookie: "name=value; Path=...; ..."
                    parts = value.split(";")[0].split("=", 1)
                    if len(parts) == 2:
                        cookies[parts[0].strip()] = parts[1].strip()
        return cookies

    def get_auth_headers(self) -> dict:
        """Extract Authorization headers found across all requests."""
        auth = {}
        for e in self.entries:
            for name, value in e.request_headers.items():
                if name.lower() in ("authorization", "x-api-key", "x-auth-token", "bearer"):
                    auth[name] = value
        return auth

    def summary(self) -> None:
        print(f"HAR: {self.har_path.name}")
        print(f"  Total entries: {len(self.entries)}")
        print(f"  API calls (JSON/XML): {len(self.api_calls())}")
        print(f"  HTML pages: {len(self.html_pages())}")
        print(f"  Auth-carrying requests: {len(self.auth_requests())}")
        print(f"  Cookies found: {list(self.get_cookies().keys())}")
        print(f"  Auth headers found: {list(self.get_auth_headers().keys())}")
        print()
        print("API calls:")
        for e in self.api_calls():
            print(f"  [{e.status}] {e.method} {e.url[:100]}")
            print(f"         {e.response_size:,} bytes | {e.time_ms:.0f}ms")
```

---

## Fluxo de uso

```python
from pathlib import Path

# 1. Parse the HAR
har = HarParser(Path("data/acer/raw/aegis.acer.europa.eu.har"))
har.summary()

# 2. Find requests containing specific data
results = har.find_data("Netherlands")
for r in results:
    print(r.url)
    print(r.to_curl())

# 3. Extract cookies and auth headers to replicate
cookies = har.get_cookies()
auth_headers = har.get_auth_headers()

# 4. Build a requests session from HAR data
import requests
session = requests.Session()
session.cookies.update(cookies)
session.headers.update(auth_headers)

# 5. Replicate the API call
api_entry = har.api_calls()[0]
r = session.request(
    method=api_entry.method,
    url=api_entry.url,
    headers={k: v for k, v in api_entry.request_headers.items()
             if k.lower() not in ("host", "content-length", "accept-encoding")},
    data=api_entry.post_data,
    timeout=30,
)
```

---

## O que um HAR captura vs. um único curl

| Informação | HAR | curl |
|---|---|---|
| Todas as requisições da sessão | ✅ | ❌ (apenas uma requisição) |
| Corpo da resposta | ✅ | ❌ |
| Todos os cookies (requisição + Set-Cookie) | ✅ | Parcial |
| Extração de token de autenticação | ✅ | ❌ |
| Timing das requisições | ✅ | ❌ |
| Todos os headers | ✅ | ✅ |
| Fluxo de sessão (login → dados) | ✅ | ❌ |
| Fácil de compartilhar | ✅ | ✅ |

**Conclusão:** o HAR é estritamente mais informativo do que um curl. Sempre prefira HAR quando:
- O site exige uma sessão em múltiplas etapas (login → token → dados)
- Você não tem certeza de qual entre muitas requisições contém os dados
- Você quer extrair cookies e replicar a sessão

---

## Nota de privacidade

Arquivos HAR contêm **todos os cookies e tokens da sessão**, incluindo credenciais de autenticação. Lembre o usuário:

> "Arquivos HAR contêm seus cookies de sessão. Não os compartilhe publicamente nem faça commit no git. Vou usá-los localmente para construir o extrator e depois descartá-los da conversa."
