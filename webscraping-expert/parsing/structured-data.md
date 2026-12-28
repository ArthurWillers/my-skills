# Dados Estruturados — JSON-LD, microdata, RDFa, OpenGraph

## Princípio central

Muitos sites publicam exatamente os dados que você quer **dentro do markup da página, já estruturados**, para que mecanismos de busca consigam lê-los. Esse é o caminho de extração mais barato e mais estável depois de uma API direta — mais estável do que CSS selectors, porque sites raramente refatoram o markup de SEO, e ele sobrevive a redesigns visuais que quebram scrapers.

**Verifique se há dados estruturados antes de escrever um único CSS selector ou XPath.** São dados gratuitos que o site entrega de propósito.

Ordem de prioridade (mais útil primeiro):

1. **JSON-LD** (`<script type="application/ld+json">`) — um objeto JSON limpo, sem percorrer o DOM. De longe o melhor caso.
2. **Microdata** (atributos `itemscope` / `itemprop`) — estruturado, mas exige percorrer o DOM.
3. **RDFa** (atributos `vocab` / `typeof` / `property`) — mesma ideia, mais raro.
4. **OpenGraph / Twitter Cards** (`<meta property="og:*">`) — título, imagem, descrição, às vezes preço/disponibilidade.
5. **`<meta>` / `<link rel>` simples** — URL canônica, paginação (`rel="next"`), autor, data de publicação.

Todos eles vêm no response HTTP de Nível 1–2. Nenhum navegador é necessário a menos que o markup seja injetado no client-side (verifique: aparece no `view-source:`? Se sim, `requests` puro resolve).

---

## Passo 1 — Existe algum?

Um único grep diz se vale a pena fazer o parse:

```python
import requests, re

r = requests.get(url, headers=HEADERS, timeout=30)
html = r.text

print("json-ld blocks:", len(re.findall(r'application/ld\+json', html)))
print("microdata:",      "itemscope" in html)
print("rdfa:",           "typeof=" in html or "vocab=" in html)
print("opengraph:",      len(re.findall(r'property=["\']og:', html)))
```

Se `json-ld blocks > 0`, vá direto para o Passo 2 e você provavelmente já resolveu.

---

## Passo 2 — JSON-LD (o caso bom)

`extruct` lida com todos os formatos de uma vez e é o padrão certo:

```python
# pip install extruct w3lib
import extruct
from w3lib.html import get_base_url

data = extruct.extract(
    html,
    base_url=get_base_url(html, url),
    syntaxes=["json-ld", "microdata", "rdfa", "opengraph"],
    uniform=True,   # normalize microdata/rdfa into the same shape as json-ld
)
# data["json-ld"] -> list of dicts, each with "@type"
```

Ou faça o parse de JSON-LD na mão quando quiser zero dependências:

```python
import json
from bs4 import BeautifulSoup

soup = BeautifulSoup(html, "html.parser")
blocks = []
for tag in soup.find_all("script", type="application/ld+json"):
    try:
        obj = json.loads(tag.string or "")
    except (json.JSONDecodeError, TypeError):
        continue
    # A block can be a dict, a list, or a {"@graph": [...]} wrapper
    if isinstance(obj, dict) and "@graph" in obj:
        blocks.extend(obj["@graph"])
    elif isinstance(obj, list):
        blocks.extend(obj)
    else:
        blocks.append(obj)

products = [b for b in blocks if b.get("@type") == "Product"]
```

### Tipos Schema.org que você vai encontrar na prática

| `@type` | Traz | Site típico |
|---|---|---|
| `Product` + `Offer` | nome, SKU, preço, moeda, disponibilidade, marca, avaliação | e-commerce |
| `ItemList` / `BreadcrumbList` | lista ordenada de URLs → **paginação / sitemap gratuito de uma categoria** | listagens, catálogos |
| `Article` / `NewsArticle` / `BlogPosting` | título, autor, datePublished, corpo, seção | notícias, blogs |
| `JobPosting` | cargo, salário, localização, employmentType, datePosted, validThrough | portais de vagas |
| `Event` | nome, startDate, localização, offers | ingressos, casas de show |
| `LocalBusiness` / `Organization` | endereço, geo, telefone, openingHours | diretórios, mapas |
| `Recipe`, `Review`, `AggregateRating`, `Person`, `RealEstateListing` | conforme o nome | verticais de nicho |

`ItemList` é o herói discreto: o JSON-LD de uma página de categoria frequentemente lista todas as URLs de itens da página, entregando uma crawl frontier sem precisar parsear nenhum card.

---

## Passo 3 — Microdata / RDFa (percorrer o DOM)

Apenas se não houver JSON-LD. Deixe o `extruct` com `uniform=True` achatar tudo no formato de JSON-LD (acima) para que o código downstream não se importe com qual sintaxe o site usou. Parsear microdata na mão significa percorrer subárvores `itemscope` e ler `itemprop` — trabalhoso; prefira `extruct`.

---

## Passo 4 — Fallback de OpenGraph / meta

Quando não houver markup schema.org, as tags OG ainda entregam os campos principais de forma barata:

```python
def meta_map(soup):
    out = {}
    for m in soup.find_all("meta"):
        key = m.get("property") or m.get("name")
        if key and m.get("content"):
            out[key] = m["content"]
    return out

m = meta_map(soup)
title = m.get("og:title") or m.get("twitter:title")
price = m.get("product:price:amount") or m.get("og:price:amount")
canon = (soup.find("link", rel="canonical") or {}).get("href")
nxt   = (soup.find("link", rel="next") or {}).get("href")   # pagination for free
```

`<link rel="next">` / `rel="prev"` e `<link rel="canonical">` são os sinais mais baratos de paginação e dedup na página — use-os antes de inventar loops de número de página.

---

## Armadilhas

- **Mentiras e defasagem.** O markup de SEO pode estar errado, arredondado ou desatualizado (preço no JSON-LD atrasado em relação ao preço no carrinho). Quando o número importar, confira um registro contra o DOM renderizado ou a API antes de confiar no campo inteiro. Registre isso na autocrítica.
- **JSON-LD injetado no client-side.** Algumas SPAs adicionam JSON-LD depois da hydration. Se o `view-source:` não tem nenhum mas o DOM renderizado tem, você precisa de um navegador (Nível 5) — ou, melhor ainda, encontre a API que o alimentou.
- **Múltiplos blocos, dados parciais.** Sites dividem os dados em vários blocos `ld+json` (um `Product`, um `BreadcrumbList`, um `Organization`). Colete todos os blocos e depois filtre por `@type`; nunca assuma que o primeiro bloco é o que você quer.
- **Wrapper `@graph` e referências `@id`.** Nós referenciam uns aos outros por `@id` (por exemplo, um `Offer` apontando para um `Product`). Resolva `@id` dentro do grafo quando um campo de que você precisa estiver em um nó referenciado.
- **Entidades HTML / vírgulas finais.** JSON-LD montado na mão às vezes é JSON inválido. O `extruct` é mais tolerante do que `json.loads`; envolva o parse manual em try/except e siga adiante em vez de derrubar a execução.

---

## Relacionados

- `../discovery/autonomous-discovery.md` — a checagem de dados estruturados pertence à mesma primeira passagem que `robots.txt` / `sitemap.xml`.
- `document-extraction.md` — depois que você tiver as URLs de registro a partir de um `ItemList`, os documentos por trás delas são extraídos aqui.
- `../reference/medallion-architecture.md` — armazene o objeto JSON-LD bruto na bronze; promova os campos parseados para a silver.
