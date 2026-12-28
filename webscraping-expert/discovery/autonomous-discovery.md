# Checklist de Descoberta Autônoma

Antes de pedir ajuda ao usuário, tente estes passos em ordem. Cada um deve levar <30 segundos.

## 1. Robots & sitemap (30s)

```bash
curl https://site.com/robots.txt
curl https://site.com/sitemap.xml
```

Procure por:
- Linhas `Sitemap:` → encontre as URLs de dados
- Linhas `Disallow:` → frequentemente vazam caminhos de API que o site não quer indexados, mas ainda usa
- Caminhos de API como `/api/v1/`, `/graphql`, `/data/`

## 2. Convenções comuns de API

Tente estas URLs (via GET com `Accept: application/json`):

```
/api
/api/v1
/api/v2
/api/health
/api/docs
/openapi.json
/swagger.json
/swagger/ui
/graphql
/_next/data/
/wp-json/wp/v2/
/wp-json/         # WordPress
/.well-known/     # OIDC, etc.
```

Se alguma retornar JSON, inspecione o formato.

## 3. Fingerprint de plataforma

Detecte o backend via response headers, meta tags ou nomes de cookie:

| Sinal | Plataforma provável | Padrão de API |
|--------|-----------------|-------------|
| `X-Powered-By: Next.js` | Next.js | `/_next/data/{buildId}/...json` |
| tag script `__NEXT_DATA__` | Next.js | o mesmo |
| `wp-content/` no HTML | WordPress | `/wp-json/wp/v2/` |
| `Shopify.theme` | Shopify | `/products.json`, `/collections.json` |
| `window.__NUXT__` | Nuxt.js | API na Network tab |
| Drupal.settings | Drupal | `/jsonapi/` |
| `ckan` em meta | Portal de dados CKAN | `/api/3/action/package_search` |
| Socrata | Dados abertos | `/resource/{id}.json` |

## 4. Ver código-fonte + buscar por JSON

```
view-source:https://site.com/page
```

Ctrl+F por:
- `__NEXT_DATA__` — payload inicial do Next.js
- `__INITIAL_STATE__` — estado do Redux
- `window.__preloadedData` — Ember/Angular
- `<script type="application/ld+json">` — dados estruturados
- `<script type="application/json">` — JSON embutido genérico

Esses geralmente já contêm todos os dados iniciais da página — nenhuma chamada de API necessária.

## 5. Verificar se os dados estão em um arquivo estático

Inspecione `<a href="">` e `<link>` em busca de:
- `.csv`, `.xlsx`, `.json`, `.zip`, `.xml`, `.pdf`
- URLs de CDN (`cdn.site.com`, `s3.amazonaws.com`)

Muitos sites "interativos" baixam um conjunto de dados completo uma única vez e o renderizam no client-side.

## 6. GitHub / repositórios públicos

Se o site for de dados abertos ou governamental:
- Busque no GitHub pelo nome da organização
- Os dados frequentemente estão no GitHub ou GitLab, não no site
- Data.world e Kaggle também espelham conjuntos de dados públicos

## 7. Google dorks

```
site:site.com filetype:csv
site:site.com filetype:xlsx
site:site.com filetype:json
"api.site.com" OR "site.com/api"
```

## 8. Wayback Machine

Se o site atual bloqueia scraping ou removeu os dados:
- `https://web.archive.org/web/*/site.com/*`
- Às vezes o HTML antigo é mais fácil de fazer parse do que a SPA renderizada atual

## Orçamento de tempo

Gaste no máximo 5 minutos na descoberta autônoma. Se nada funcionar, mude para o fluxo de DevTools guiado pelo usuário — não perca tempo chutando.

## Quando parar e perguntar

Peça ajuda ao usuário quando:
- Você tentou 3+ padrões comuns de API sem sucesso
- A resposta é uma barreira de login
- Os dados são claramente dinâmicos (filtros interativos, tooltips ao passar o mouse) e a API não é óbvia pelos padrões de URL
- Você precisa de cookies específicos de sessão que não consegue gerar
