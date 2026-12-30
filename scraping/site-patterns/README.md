# Padrões de Sites

**Escopo:** Playbooks para stacks de sites reconhecíveis. Quando o alvo usa uma tecnologia conhecida, dá para pular grande parte da engenharia reversa seguindo o padrão documentado.

Cada arquivo segue o mesmo esqueleto: **Quando você vir isso** → **Como funciona** → **Padrão / código** → **Pegadinhas** → **Relacionados**.

## Arquivos

| Arquivo | Reconheça por |
|---|---|
| `arcgis-feature-server.md` | Caminho contém `/arcgis/rest/services/<service>/{FeatureServer,MapServer}/<N>/query`, resposta `{features:[{attributes,geometry}], exceededTransferLimit}`. |
| `aspnet-webforms.md` | URL termina em `.aspx`, campo oculto `__VIEWSTATE`, função JS `__doPostBack`, IDs de controle como `ctl00$Main$...` |
| `ckan-dkan.md` | Endpoints `/api/3/action/{package_search,package_show,datastore_search}`, envelope `{success, result:{results,count}}`. Rodapé menciona CKAN/DKAN. |
| `datatables-server-side.md` | POST com `draw/start/length/columns[N][data]`, resposta `{draw, recordsTotal, recordsFiltered, data:[...]}`. |
| `embedded-bi-dashboard.md` | Embeds públicos de BI (Power BI `app.powerbi.com/view?r=`, Tableau Public, Looker Studio, Metabase). Canvas + DOM virtualizado + payload binário de query. |
| `geojson-bbox-map-portal.md` | API espacial customizada consultada por bounding box, retornando features GeoJSON; descubra o schema a partir das requisições do mapa. |
| `graphql.md` | POST para `/graphql` (ou `/api/graphql`, `/query`) com body contendo `query`/`variables`/`operationName` ou `extensions.persistedQuery`. HTTP 200 + formato `{"data": ..., "errors": [...]}`. |
| `legacy-cms.md` | ColdFusion (`.cfm`), ASP clássico (`.asp`), JSP (`.jsp`), ou qualquer portal que retorne `HTTP 200 + "Error"` em sessões inválidas. |
| `nextjs-app-router-rsc.md` | `self.__next_f.push([...])` no HTML, ou requisições com `RSC: 1` + `Accept: text/x-component`. Dados flight de React Server Component — o formato moderno do Next.js (vs Pages Router `__NEXT_DATA__`). |
| `odata.md` | `$metadata`, `$filter`/`$select`/`$top`/`$skip`, envelope `{"value":[...],"@odata.nextLink":...}` (v4) ou `{"d":{"results":...}}` (v2/v3). Institutos de estatística (CBS). |
| `paginated-facet-search-api.md` | Endpoint com `rows/start`, `refine.<field>=<value>`, resposta `{records, nhits, facet_groups}`. Limite rígido de offset (~10k) → fatie por facet. OpenDataSoft Explore. |
| `pxweb.md` | Caminho `/api/v1/<lang>/...` em um instituto de estatística; faça POST de uma seleção de variáveis e receba JSON-stat de volta. StatFi / SCB / SSB (institutos nórdicos). |
| `salesforce-experience-cloud.md` | URL contém `.my.site.com` ou `/s/sfsites/aura`, `aura.context` no body da requisição, headers `x-sfdc-*` |
| `sdmx-jsonstat.md` | APIs de institutos de estatística. Resposta é `{dimension, size, value}` (JSON-stat) ou `{dataSets, structure}` (SDMX-JSON); faça query por filtro de dimensão, não por offset de linha. OECD / Eurostat / ECB. |
| `spa-frameworks.md` | App React/Next/Vue/Svelte. Procure `__NEXT_DATA__`, `__INITIAL_STATE__`, `__APOLLO_STATE__`, `__NUXT__` no código-fonte da página. |
| `tableau-public.md` | Requisições `bootstrapSession`, `tsConfigContainer`, gráficos em canvas. Inicialize uma sessão no navegador, repasse para o `tableauscraper`, enumere filtros. |
| `templated-cms-schema-drift.md` | Mesmo template de CMS implantado em várias instâncias — os nomes dos campos variam por instância mesmo quando o layout é idêntico. |
