# Travessia do grafo de links — encontrando dados dentro de um site

Quando o usuário fornece uma URL inicial, mas **os dados não estão diretamente nessa página** (ex.: ele passa a homepage de uma loja e o catálogo completo de produtos está três cliques abaixo, ou um site de eventos cuja programação fica atrás de vários menus), você precisa encontrar a página de dados por conta própria. Este arquivo é a receita.

Um modelo mental útil é o de "árvore binária" — descida recursiva pelos links, afunilando conforme avança. A técnica real é travessia de grafo da estrutura interna de links do site, pontuada por sinais que indicam "esta página provavelmente tem os dados".

## Quando usar isso

- O usuário respondeu à Q1 com "(b) Tenho a URL de um site e acho que os dados estão em algum lugar lá dentro"
- O checklist rápido de descoberta autônoma (`autonomous-discovery.md`) rodou sem achar nada — nenhuma entrada óbvia no sitemap nem caminho de API —, mas os dados ainda devem estar lá em algum lugar
- O site tem centenas ou milhares de páginas e você precisa encontrar aquela com a tabela / registro / lista certa

Se você já tem a URL exata dos dados, pule este arquivo e vá para `har-driven-workflow.md`.

## As quatro fases

```
Fase 1 — Atalhos baratos primeiro  (sitemap, robots.txt, caixa de busca)
Fase 2 — Semear a fronteira        (coletar páginas candidatas da URL de entrada)
Fase 3 — Travessia pontuada        (BFS com heurísticas de relevância; podar agressivamente)
Fase 4 — Identificar páginas de dados (sinais de que uma página contém os dados alvo)
```

Tente a Fase 1 primeiro — ela resolve ~60% dos casos em segundos e evita toda a travessia. Só avance para a Fase 2+ quando os atalhos falharem.

---

## Fase 1 — Atalhos baratos (tente estes primeiro, nesta ordem)

### Atalho A — robots.txt + sitemap

```python
import httpx

def quick_sitemap_check(base_url: str) -> list[str]:
    """Return all URLs declared in robots.txt + sitemap.xml chain."""
    urls: list[str] = []
    # robots.txt often points to a sitemap
    r = httpx.get(f"{base_url.rstrip('/')}/robots.txt", timeout=15, follow_redirects=True)
    sitemap_urls = []
    if r.status_code == 200:
        for line in r.text.splitlines():
            if line.lower().startswith("sitemap:"):
                sitemap_urls.append(line.split(":", 1)[1].strip())
    # Fallback to /sitemap.xml directly
    sitemap_urls = sitemap_urls or [f"{base_url.rstrip('/')}/sitemap.xml"]

    from xml.etree import ElementTree as ET
    for sm_url in sitemap_urls:
        try:
            r = httpx.get(sm_url, timeout=15, follow_redirects=True)
            if r.status_code != 200:
                continue
            root = ET.fromstring(r.text)
            # Sitemap index: contains <sitemap><loc>...</loc></sitemap> entries
            ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
            for loc in root.findall(".//sm:loc", ns):
                urls.append(loc.text)
        except Exception:
            continue
    return urls
```

Agora filtre a lista de URLs buscando correspondências com palavras-chave da descrição dos dados feita pelo usuário. Se o usuário disse "catálogo de produtos", procure caminhos contendo `product`, `catalog`, `shop`, `inventory`, `category`; se disse "um registro público", caminhos como `register`, `search`, `data`, `export`. Um único grep costuma revelar a página certa.

### Atalho B — Caixa de busca do próprio site

Se o site tiver uma caixa de busca visível na homepage, **tente usá-la antes de percorrer o grafo**. Formulários de busca costumam enviar POST ou GET para um endpoint `/search?q=...` que retorna resultados ranqueados — o próprio site faz o trabalho de descoberta para você.

```python
# Inspect the homepage HTML for a search form
from bs4 import BeautifulSoup
soup = BeautifulSoup(httpx.get(base_url).text, "html.parser")
search_forms = soup.find_all("form", attrs={"role": "search"}) + \
               soup.find_all("form", action=lambda a: a and "search" in a.lower())
```

Se encontrar, replique o GET/POST com as palavras-chave do usuário em `q=`. Os primeiros resultados têm grande chance de ser a página de dados.

### Atalho C — Consulta Google `site:` (quando os atalhos A e B falham)

Recorre ao fluxo de pesquisa profunda no Google, mas restrito ao site:

```
site:example.com "product catalog export"
site:example.com inurl:inventory
site:example.com filetype:xlsx
```

Veja os templates da Fase 3 em `google-deep-research.md`. Com `site:` aplicado, você normalmente precisa de apenas 10–30 consultas para encontrar a página de dados, não 300.

---

## Fase 2 — Semeie a fronteira

Se os atalhos não revelaram a página de dados, inicie a travessia. A "fronteira" é a fila de URLs a visitar; semeie-a com os links de saída da URL inicial mais alguns candidatos óbvios.

```python
import httpx
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

def extract_internal_links(url: str, html: str) -> set[str]:
    """All same-host hrefs from the page, normalized."""
    soup = BeautifulSoup(html, "html.parser")
    host = urlparse(url).netloc
    links: set[str] = set()
    for a in soup.find_all("a", href=True):
        absolute = urljoin(url, a["href"])
        if urlparse(absolute).netloc == host:
            # Drop fragments and query strings for dedup
            clean = absolute.split("#")[0]
            links.add(clean)
    return links

def seed_frontier(entry_url: str) -> set[str]:
    r = httpx.get(entry_url, timeout=30, follow_redirects=True)
    return extract_internal_links(entry_url, r.text)
```

Uma homepage típica gera 50–200 links internos. Esse é o conjunto inicial para a Fase 3.

**Caminhos "candidatos óbvios" comuns para injetar manualmente na fronteira** caso ainda não estejam linkados:

```
/sitemap, /sitemap.html
/site-map
/directory
/services
/data, /open-data, /datasets
/search, /find
/register, /registers
/products, /catalog, /inventory, /listings  (or whatever the data is)
/api, /api/v1, /api/v2
/feed, /rss, /atom.xml
```

---

## Fase 3 — Travessia pontuada

Faça uma busca em largura (BFS), mas **pontue cada link antes de enfileirá-lo** e visite apenas links acima de um limiar. Sem pontuação, um site grande tem 10 000+ páginas e você percorreria para sempre.

### Heurísticas de pontuação

Para cada link `<a href="X">texto âncora</a>` descoberto:

| Sinal | Pontuação | Detecção |
|---|---|---|
| Texto âncora contém uma palavra-chave do usuário | +5 | correspondência de substring |
| Caminho da URL contém uma palavra-chave do usuário | +3 | substring em `path` |
| Caminho da URL contém termos de padrão de dados (`register`, `data`, `download`, `search`, `list`, `export`) | +2 | lista estática |
| URL termina em `.csv` / `.xlsx` / `.json` / `.xml` | +10 | verificação de extensão |
| URL contém um ano (`2024`, `2025`) | +1 | regex |
| Link está em `<nav>` ou `<header>` (provável item de menu, frequentemente o caminho certo) | +1 | contexto no DOM |
| Texto âncora é genérico (`click here`, `more`, `details`) | -1 | lista estática |
| URL contém `/contact`, `/about`, `/careers`, `/news`, `/blog`, `/login` | -3 | lista estática |
| URL contém um fragmento que incrementa (`?p=1`, `?date=2024-01-15`) — armadilha de calendário / paginação | -5 | regex na query |
| Profundidade > 5 a partir da entrada | -1 por nível extra | rastrear profundidade |

Some os sinais; enfileire apenas links com **pontuação ≥ 3**. Ajuste o limiar conforme a quantidade de resultados — poucos candidatos → baixe o limiar; candidatos demais → suba o limiar.

### O loop de travessia

```python
import heapq
from collections import deque

def traverse(entry_url: str, keywords: list[str], max_pages: int = 200):
    visited: set[str] = set()
    frontier: deque = deque([(entry_url, 0)])  # (url, depth)
    candidates: list[tuple[float, str]] = []  # (score, url) for data-likely pages

    while frontier and len(visited) < max_pages:
        url, depth = frontier.popleft()
        if url in visited or depth > 5:
            continue
        visited.add(url)

        try:
            r = httpx.get(url, timeout=20, follow_redirects=True)
        except Exception:
            continue
        if r.status_code != 200 or "text/html" not in r.headers.get("content-type", ""):
            continue

        # Phase 4 — is THIS page a data page?
        page_score = score_data_page(r.text, keywords)
        if page_score >= 5:
            candidates.append((page_score, url))

        # Score and queue outbound links
        for link in extract_internal_links(url, r.text):
            if link in visited:
                continue
            link_score = score_link(link, anchor_text_for(link, r.text), keywords)
            if link_score >= 3:
                frontier.append((link, depth + 1))

    candidates.sort(reverse=True)
    return candidates[:20]
```

Isto é um esboço — código de produção deve adicionar rate limit por host, deduplicação de URLs quase idênticas (ex.: IDs de sessão na query string) e respeitar o `robots.txt`.

---

## Fase 4 — Identifique páginas de dados

Durante a travessia, pontue cada página baixada com sinais que sugerem "esta página realmente contém os dados alvo":

| Sinal | Pontuação | Detecção |
|---|---|---|
| Página contém uma `<table>` com >5 linhas de estrutura consistente | +5 | `len(soup.find_all("tr")) > 5` + contagem uniforme de `<td>` por linha |
| Página tem controles de paginação | +3 | links/botões com `page=`, `next`, "Page 2", `<nav class="pagination">` |
| Página tem cabeçalho de coluna de data (`Date`, `Published`, `Updated`, etc.) | +3 | correspondência de texto em `<th>` |
| Página tem formulário de busca/filtro | +2 | `<form>` com inputs de texto, seletores de data, dropdowns |
| Página tem densidade das palavras-chave do usuário > 1% | +2 | contagem de ocorrências / total de palavras |
| Página é uma lista de arquivos para download (`.csv`, `.xlsx`, `.pdf`) | +5 | extensões de href na lista de âncoras |
| Página é um mapa / GIS embutido (Leaflet, MapboxGL, ArcGIS) | +4 | procure `leaflet.js`, `mapboxgl`, `arcgis` nos `src` de scripts — veja `site-patterns/geojson-bbox-map-portal.md` |
| Página tem sinais de shell SPA (`__NEXT_DATA__`, `__INITIAL_STATE__`) | +3 | veja `site-patterns/spa-frameworks.md` |
| Página é uma landing genérica / "Welcome to..." (pouco texto, muita navegação) | -3 | razão texto/HTML < 5% |

Páginas com pontuação ≥ 5 são boas candidatas. Apresente as 5–10 melhores ao usuário e deixe que ele confirme antes de fazer o scraping.

---

## Saída para o usuário

Após a travessia:

```
Percorri 137 páginas a partir da URL inicial. Encontrei 4 páginas candidatas de dados:

1. https://example.com/catalog/products (pontuação 12)
   - Tem uma tabela com 50 linhas + paginação, colunas visíveis
2. https://example.com/data/inventory-export.xlsx (pontuação 10)
   - Download direto de XLSX
3. https://example.com/online/search (pontuação 8)
   - Formulário de busca com filtros
4. https://example.com/api/v1/products (pontuação 6)
   - Endpoint JSON, retorna lista paginada

Qual delas corresponde ao que você descreveu? Se forem várias, posso extrair todas.
```

Deixe o usuário escolher. Não comece automaticamente nas quatro.

---

## Pegadinhas

- **Páginas de calendário e loops infinitos** — um gerador de links `<a href="?date=2024-01-16">` pode produzir um milhão de URLs. Detecte URLs que diferem apenas pelo padrão de valor de um parâmetro de query e deduplicue ou coloque o caminho na blacklist.
- **`robots.txt` deve ser respeitado.** Mesmo estando em travessia de descoberta (não scraping em massa), acessar repetidamente caminhos em `Disallow:` a partir de um único IP traz risco de bloqueio por IP que afeta a coleta real depois.
- **Telas de login não retornam 404.** Uma página atrás de autenticação costuma retornar HTTP 200 com HTML de formulário de login — o texto da página não vai conter suas palavras-chave. A pontuação vai rebaixá-la naturalmente, mas se todas as candidatas tiverem pontuação baixa, suspeite de barreira de login e pergunte ao usuário sobre autenticação.
- **Navegação renderizada por JavaScript** — em sites SPA, links `<a href>` podem estar vazios (`href="#"`) com handlers de clique anexados via JS. O extrator de links não vê nada. Recorra a rodar a URL inicial em um navegador headless (`../browser-automation/browser-bootstrap-handoff.md`) e capturar o DOM após a hidratação.
- **Checagem de mesmo host é frágil.** `example.gov` e `data.example.gov` são hosts diferentes, mas da mesma organização. Amplie a checagem de host para "mesmo eTLD+1" (use a biblioteca `tldextract`) ou mantenha uma allow-list de subdomínios conhecidos.
- **Texto âncora != intenção.** "Click here for the full list" pode apontar para um PDF estático em vez de um banco de dados. Pontue tanto por sinais de URL quanto por texto âncora, com pesos iguais.
- **Polidez no crawl.** 1 requisição por segundo por host é um padrão seguro. Mais rápido causa rate limit; mais lento desperdiça tempo. Adicione jitter (0.5–1.5s) para evitar parecer um bot.

---

## Relacionados

- `google-deep-research.md` — quando você não tem nenhuma URL, encontre sites candidatos primeiro
- `autonomous-discovery.md` — o checklist de 5 minutos pré-travessia (tente ANTES da travessia de links)
- `har-driven-workflow.md` — uma vez encontrada a página de dados, capture como o navegador realmente busca os dados
- `../site-patterns/spa-frameworks.md` — quando a página candidata é uma SPA e a travessia precisa de um navegador
- `../browser-automation/browser-bootstrap-handoff.md` — quando links renderizados via JS exigem um navegador real
