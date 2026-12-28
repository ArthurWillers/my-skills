# Lacunas de proteção — superfícies que o anti-bot não cobre

## Quando você vê isso

As páginas principais de um site estão atrás de uma barreira anti-bot (challenge JS, bloqueio DataDome/Akamai/PerimeterX, managed challenge) e o escalonamento padrão (`curl_cffi` → navegador stealth → residencial) continua falhando. Antes de pagar por um desbloqueador gerenciado (managed unblocker) ou declarar o alvo bloqueado, sonde as superfícies que normalmente **não** estão sob a mesma regra.

Cenário típico: um site grande e antigo com muitas superfícies construídas ao longo dos anos (feeds, widgets, exportações, API móvel, hosts legados). A rota HTML está protegida; uma rota irmã que serve os mesmos registros não está.

## Como funciona

Produtos anti-bot são configurados por **padrão de caminho (path), host e content-type**, não por conjunto de dados:

- **Exclusões de ativos estáticos são padrões de integração dos vendors.** A exclusão padrão de URI do DataDome pula requisições que parecem JavaScript, CSS, imagens e fontes; a Cloudflare não pontua recursos estáticos a menos que a proteção de recursos estáticos esteja ativada. Alguns roteadores ignoram o sufixo (ou o leem como dica de formato) e ainda renderizam a página dinâmica, de modo que a borda vê um ativo enquanto a aplicação retorna dados. Isso faz de `.js` o candidato de sufixo mais forte; sufixos `.css` e de imagem raramente chegam a um handler de dados.
- **Feeds e sitemaps ficam abertos por motivos de sindicação.** RSS/Atom, sitemaps, oEmbed e widgets incorporáveis permanecem acessíveis para que motores de busca, agregadores e parceiros continuem funcionando. `.rss`, `.xml` e `.json` funcionam quando o site já publica naquele formato, não porque um vendor isenta a extensão.
- **Regras têm escopo por caminho e host.** DataDome, Akamai e Cloudflare protegem tráfego XHR/API quando configurados para isso. Um XHR ou host irmão difere da página HTML porque o conjunto de regras difere: a Akamai protege uma lista definida de endpoints, regras da Cloudflare casam hostnames e caminhos específicos, e um módulo do lado do servidor pode estar instalado em alguns backends e não em outros.
- **APIs que servem apps móveis, integrações de parceiros ou frontends antigos** ficam frequentemente em outro host ou versão, fora do conjunto de regras escrito para o site principal.
- **Endpoints de exportação e relatórios** ("baixar resultados", CSV/XLSX/PDF) costumam ser adicionados mais tarde e conectados fora da lista de caminhos protegidos.

A barreira é uma propriedade da rota, não dos dados. Encontre uma rota que entregue os mesmos registros com uma regra mais fraca e depois decida se você pode usá-la (veja a regra de aprovação abaixo).

## Padrão / código

Sonde uma matriz de variantes a partir do **mesmo cliente e egress que foi bloqueado**, para que a comparação isole a rota:

| Família | Variantes para testar contra uma URL bloqueada `P` |
|---|---|
| Sufixo / formato | `P.js`, `P.json`, `P.rss`, `P.atom`, `P.xml`, `P.csv` (sufixo no caminho, query mantida), `P?format=json`, `P/feed`, header `Accept: application/json` |
| Endpoints irmãos | os XHRs da página (DevTools Network → Fetch/XHR, ou um HAR), `…/partial`, `…/fragment`, endpoints de "carregar mais" / rolagem infinita |
| Versões de API e hosts | `/api/v1` vs `/api/v2`, `api.`, `m.`, `mobile.`, `legacy.`, `old.`, `beta.`, hosts regionais ou por país |
| Sindicação | `/rss`, `/feed`, `sitemap*.xml`, oEmbed, AMP (`/amp`, `?amp=1`), visualizações de impressão (`?print=1`, `/print`) |
| Exportações | botões de "download"/"export", `Export*.ashx`, `/export?format=csv`, endpoints de relatórios (ferramentas de BI, `/reports/`) |
| Superfícies de app | a API do app móvel (a partir do tráfego do app, se o projeto permitir), endpoints de widgets de parceiros/incorporação |

A sonda abaixo monta a família de sufixo/formato para uma URL, registra cada requisição como uma linha JSONL (a evidência para o checklist de exaustão) e classifica cada resposta.

```python
import json
import random
import re
import time
import uuid
from urllib import robotparser
from urllib.parse import parse_qsl, quote, urlencode, urlsplit, urlunsplit

from curl_cffi import requests

CLIENT = "curl_cffi chrome"
FEED_SUFFIXES = (".json", ".rss", ".atom", ".xml")
# Variants that ask for a data format: a 200 text/html answer there is a catch-all or soft 404.
SUSPECT_LABELS = {".json", ".rss", ".atom", ".xml", ".csv", "/feed", "?format=json", "accept_json"}


def with_path_suffix(url: str, suffix: str) -> str:
    """Append to the path only; the query string is kept as is."""
    p = urlsplit(url)
    return urlunsplit(p._replace(path=p.path.rstrip("/") + suffix))


def with_query(url: str, **params: str) -> str:
    """Set params on the existing query, replacing any key already there."""
    p = urlsplit(url)
    query = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True) if k not in params]
    return urlunsplit(p._replace(query=urlencode(query + list(params.items()), quote_via=quote)))


def variants(url: str) -> list[dict]:
    v = [{"label": "base", "url": url, "headers": {}}]
    v.append({"label": "accept_json", "url": url, "headers": {"Accept": "application/json"}})
    if urlsplit(url).path not in ("", "/"):  # "/.json" on a root URL is not a format variant
        for s in (".js", *FEED_SUFFIXES, ".csv"):
            v.append({"label": s, "url": with_path_suffix(url, s), "headers": {}})
    v.append({"label": "/feed", "url": with_path_suffix(url, "/feed"), "headers": {}})
    for k, val in (("format", "json"), ("amp", "1"), ("print", "1")):
        v.append({"label": f"?{k}={val}", "url": with_query(url, **{k: val}), "headers": {}})
    return v


def detect_challenge(status: int, headers: dict, body: str) -> str | None:
    """Return the vendor whose challenge/block this response looks like, or None."""
    h = {k.lower(): str(v) for k, v in headers.items()}
    if h.get("cf-mitigated") == "challenge" or "Just a moment..." in body or "Attention Required!" in body:
        return "cloudflare"
    if status == 403 and h.get("server", "").lower() == "cloudflare" and "cf-ray" in h:
        return "cloudflare"  # WAF block page: no challenge marker, only the edge headers
    # x-datadome also appears on allowed responses; only a 4xx with it is a block.
    if "captcha-delivery" in body or ("x-datadome" in h and status >= 400):
        return "datadome"
    if "Reference #" in body and "You don't have permission" in body:
        return "akamai"
    if "x-amzn-waf-action" in h or (status == 202 and "challenge.js" in body):
        return "aws_waf"
    if status == 429 and any(k.startswith("x-kpsdk") for k in h):
        return "kasada"
    if "_Incapsula_" in body:
        return "imperva"
    if "px-captcha" in body:
        return "perimeterx"
    return None


def is_suspect(label: str, status: int | None, content_type: str) -> bool:
    """A 200 text/html on a data-format variant is usually a catch-all route or soft 404."""
    return label in SUSPECT_LABELS and status == 200 and content_type.startswith("text/html")


def visible_text(body: str) -> str:
    """Page text with volatile parts removed, so two renders of one page compare equal."""
    text = re.sub(r"(?is)<(script|style)\b.*?</\1\s*>", " ", body)
    text = re.sub(r"(?s)<[^>]+>", " ", text)
    text = re.sub(r"\b[0-9a-fA-F]{16,}\b|\d{6,}", "#", text)  # tokens, nonces, timestamps
    return " ".join(text.split())


def robots_allowed(robots_txt: str | None, url: str, user_agent: str = "*") -> bool | None:
    if robots_txt is None:
        return None  # robots.txt could not be fetched: unknown, not allowed
    rp = robotparser.RobotFileParser()
    rp.parse(robots_txt.splitlines())
    return rp.can_fetch(user_agent, url)


def fetch_robots(session: requests.Session, url: str) -> str | None:
    p = urlsplit(url)
    try:
        r = session.get(urlunsplit((p.scheme, p.netloc, "/robots.txt", "", "")), impersonate="chrome", timeout=30)
    except Exception:
        return None
    if detect_challenge(r.status_code, dict(r.headers), r.text[:50000]):
        return None  # a challenge page is not a robots.txt
    if r.status_code == 404:
        return ""  # no robots.txt: everything allowed
    if r.status_code != 200 or not r.headers.get("content-type", "").startswith("text/plain"):
        return None
    return r.text


def probe(session: requests.Session, v: dict, egress: str) -> dict:
    p = urlsplit(v["url"])
    rec = {"attempt": f"GET {p.path or '/'}{'?' + p.query if p.query else ''} [{v['label']}]",
           "url": v["url"], "client": CLIENT, "egress": egress,
           "evidence": uuid.uuid4().hex[:12],  # probe id: the JSONL line is the evidence
           "outcome": None,  # filled after you review the body
           "ts": time.time(), "label": v["label"], "headers_sent": v["headers"]}
    try:
        r = session.get(v["url"], headers=v["headers"], impersonate="chrome", timeout=30, allow_redirects=True)
    except Exception as e:
        return rec | {"status": None, "challenged": None, "error": repr(e)}
    body = r.text[:50000]
    ctype = r.headers.get("content-type", "")
    return rec | {
        "status": r.status_code,
        "final_url": r.url,
        "bytes": len(r.content),
        "content_type": ctype,
        "challenged": detect_challenge(r.status_code, dict(r.headers), body),
        "suspect": is_suspect(v["label"], r.status_code, ctype),
        "text": visible_text(body),
    }


def run(url: str, egress: str, evidence_path: str = "probes.jsonl", user_agent: str = "*") -> list[dict]:
    """egress names the network path, e.g. "local", "dc-US", "res-US" (exhaustion-checklist schema)."""
    session = requests.Session()
    robots = fetch_robots(session, url)
    results = []
    with open(evidence_path, "a") as fh:
        for v in variants(url):
            rec = probe(session, v, egress)
            rec["robots_allowed"] = robots_allowed(robots, v["url"], user_agent)
            base = results[0] if results else None
            comparable = base is not None and all(
                r["status"] is not None and r["challenged"] is None for r in (base, rec))
            rec["same_as_base"] = rec.get("text") == base.get("text") if comparable else None
            results.append(rec)
            fh.write(json.dumps({k: x for k, x in rec.items() if k != "text"}) + "\n")
            fh.flush()  # a crash or Ctrl-C keeps every probe already sent
            time.sleep(random.uniform(1, 3))
    return results


# results = run("https://example.com/items/123/history?page=2", egress="dc-US")
# A hit: status 200, challenged None, not suspect, same_as_base not True, and a body
# that carries records.
```

Cada linha de sonda permanece no arquivo JSONL, acertos e falhas igualmente. Um resultado negativo é evidência para o checklist de exaustão, não desperdício. Cada linha é um objeto de tentativa no formato do checklist de exaustão: `evidence` é o id da sonda e `outcome` fica `null` até você ler o corpo e preenchê-lo.

`same_as_base` só é definido quando tanto a base quanto a variante retornaram sem challenge (caso contrário `null`), e compara texto visível (scripts e estilos removidos, espaços colapsados, sequências longas de hex/dígitos mascaradas) para que nonces e timestamps não quebrem a igualdade. `true` significa que o roteador ignorou a variante e serviu a mesma página. `false` não é evidência de que o roteador leu o sufixo: a página pode simplesmente variar entre duas renderizações.

Se uma variante `.js` com query receber challenge, tente novamente a página 1 sem a query antes de descartar o sufixo.

Assim que uma lacuna retornar registros, verifique: ela pagina? aceita os mesmos filtros/ordenação? qual é o limite máximo por consulta? Em seguida, planeje a cobertura fatiando (filtros × ordenações × janelas de data) em torno do limite.

### Regra de aprovação (sign-off)

Uma rota que retorna registros não é automaticamente utilizável. Classifique-a:

| Classe | Exemplos | Regra |
|---|---|---|
| **Pública intencional** | feeds linkados a partir da página, exportações e APIs documentadas, sitemaps, cópias de dados abertos | Pode usar em ritmo cortês |
| **Não intencional** | truque de sufixo em rota protegida, endpoint irmão sem link, caminho proibido no `robots.txt` | `needs_signoff`: registre e obtenha aprovação explícita do responsável pelo projeto antes do uso em produção |
| **Limite rígido** | alcançar a origem contornando a CDN (IP de origem, host de origem não listado), qualquer coisa atrás de login | Pare. Não é item de aprovação: não use, mesmo com permissão para "tentar de tudo" |

## Armadilhas

- Lacunas fecham sem aviso. Mantenha uma rota de fallback e gere alerta em caso de queda súbita nos registros ou marcador de challenge na resposta.
- Um `200` ainda pode ser uma página de challenge. Sempre verifique headers e corpo em busca de marcadores, nunca apenas o status.
- Um `200 text/html` em `.json` ou `.rss` normalmente é a rota catch-all do site ou um soft 404, não dados. A flag `suspect` pega isso; abra o corpo antes de contabilizar como acerto.
- Nunca sonde um site protegido a partir de um IP pessoal/residencial próprio; um banimento ali custa mais do que uma requisição via proxy.
- Rotas desprotegidas frequentemente não são dimensionadas para escala: nunca foram preparadas para tráfego de crawler. Mantenha o ritmo bem abaixo do que o site principal tolera e nunca dispare rajadas contra uma lacuna.
- Um `robots.txt` que não pôde ser obtido é desconhecido, não permissão. Registre `robots_allowed: null` e trate a rota como não intencional até verificar.
- Antes do Python 3.14, `urllib.robotparser` não expande `*` nem `$` (ele casa apenas prefixos de caminho). Quando as regras usarem esses caracteres, leia-as manualmente antes de confiar em `robots_allowed: true`.

## Relacionados

- `anti-bot-vendors.md` — identifique o vendor primeiro; as regras dele têm escopo por caminho e host, e é por isso que algumas rotas irmãs e sufixos ficam fora delas
- `ban-detection.md` — diferencie um bloqueio de WAF/IP de um challenge JS antes de sondar lacunas
- `../discovery/autonomous-discovery.md` — sitemaps, JSON embutido e caminhos comuns de API
- `../discovery/exhaustion-checklist.md` — este arquivo é a família D do checklist
