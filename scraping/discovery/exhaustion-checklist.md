# Checklist de exaustão — antes de alguém dizer "blocked"

## Quando você vê isto

Você está prestes a reportar que um alvo é impossível, bloqueado ou não tem rota. Pare e execute este checklist primeiro.

"Impossível" é a resposta errada mais cara que um agente de extração pode dar: ela encerra a busca e, na prática, uma rota frequentemente existe uma família abaixo (um feed que o site publica, uma cópia em dados abertos, um host irmão, um arquivo histórico ou simplesmente pedir acesso). Agentes tendem a parar depois que as rotas óbvias falham. Este checklist transforma "tentei de tudo" em uma afirmação respaldada por evidências.

## Como funciona

Três regras:

1. **Um agente nunca declara um alvo como `blocked`.** Ele pode declarar `stuck`, e apenas quando cada linha abaixo tiver evidência ou um motivo explícito de N/A. `blocked` é uma decisão de quem é dono do projeto, tomada após revisar o relatório de stuck (e, em configurações multiagente, depois que agentes novos o contestarem).
2. **Evidência significa um id de requisição, uma entrada HAR ou um timestamp + URL em um log**, não uma frase. Uma linha sem evidência é uma linha não tentada.
3. **As famílias são um mapa de cobertura, não uma ordem.** Trabalhe na ordem da escada de extração (mais barato primeiro: descoberta e cópias públicas, depois clientes HTTP, depois proxies, depois navegadores, depois unblockers pagos). O checklist apenas pergunta, no final, se todas as famílias foram cobertas.

Cada tentativa é registrada como um objeto, no mesmo formato em todas as famílias:

```json
{"attempt": "GET /items/123/history.rss", "url": "https://example.com/items/123/history.rss", "client": "curl_cffi chrome", "egress": "dc-US", "status": 403, "challenged": "datadome", "evidence": "req_0088", "outcome": "challenge page, no records"}
```

- `client`: a ferramenta e o perfil (`requests`, `curl_cffi chrome`, `patchright`, `unblocker`, `manual`).
- `egress`: o caminho de rede, ex.: `none` (nenhuma requisição enviada, como um e-mail rascunhado), `local`, `dc-US`, `res-US`, `unblocker`.
- `status`: status HTTP, ou `null` quando a requisição falhou antes de obter resposta.
- `challenged`: o fornecedor cujo marcador foi encontrado, ou `null`.

## Padrão / código

Cada família aponta para o arquivo nesta skill que contém a técnica. Faça pelo menos uma tentativa em cada família; o projeto pode definir um mínimo mais alto (tentativas, endpoints distintos, orçamento gasto).

| # | Família | Concluído quando você tiver evidência para… | Técnica |
|---|---|---|---|
| A | **Descoberta** | robots.txt e os Termos de Serviço lidos (registre-os como restrições: caminhos proibidos, cláusulas de acesso automatizado), sitemaps, JSON embutido (`__NEXT_DATA__`, `application/ld+json`, estado inline), caminhos comuns de API, a caixa de busca, link-graph a partir da página de entrada | `autonomous-discovery.md`, `link-graph-traversal.md` |
| B | **Dados em outro lugar** | portais de dados abertos (CKAN/Socrata/ArcGIS/OData), downloads em massa, o portal da organização matriz ou irmã, agregadores/registros oficiais, busca pelo nome do conjunto de dados fora do site, cópias arquivadas (Wayback Machine CDX, índice Common Crawl) | `google-deep-research.md`, `../site-patterns/README.md` |
| C | **API oculta** | as XHRs que a página **realmente faz**, encontradas e reproduzidas: cada Fetch/XHR no DevTools ou em um HAR, GraphQL, payloads RSC/flight, APIs de paginação e facetas, postbacks de formulário | `devtools-workflow.md`, `har-driven-workflow.md`, `../site-patterns/` |
| D | **Lacunas de proteção** | variantes de uma rota bloqueada que a página **não chama**: a matriz de sufixo/formato, irmão, host/versão, sindicação, exportação e superfície de app, com cada acerto classificado sob a regra de aprovação (sign-off) | `../anti-bot/protection-gaps.md` |
| E | **Fingerprint de cliente** | requisições simples com headers realistas, `curl_cffi` com aliases `chrome`/`safari`/`firefox`, um cliente alternativo (`primp`/`rnet`) | `../anti-bot/tls-http-clients.md`, `../anti-bot/browser-impersonation.md` |
| F | **Caminho de rede** | proxy de datacenter, com segmentação geográfica para o país do site, residencial, sessão sticky, ritmo mais lento, um horário diferente do dia | `../networking/` |
| G | **Navegador real** | navegador stealth (`patchright`/`camoufox`), renderização por unblocker gerenciado com captura de resposta, coleta de token/cookie reproduzida em HTTP | `../anti-bot/modern-stealth-browsers.md`, `../browser-automation/` |
| H | **Tratamento de desafios** | fornecedor anti-bot identificado; tipo de CAPTCHA identificado; solver ou intervenção humana tentada onde o projeto permite | `../anti-bot/anti-bot-vendors.md`, `../anti-bot/captcha-solvers.md` |
| I | **Limites rígidos** | Login, pagamento, acordo assinado e bypass de origem (IP de origem ou host de origem não listado contornando a CDN) são paradas rígidas: registre a página exata e o requisito, não ultrapasse. Um aviso de isenção de responsabilidade com clique (click-through disclaimer): registre o texto; se proibir acesso automatizado, marque a rota como `needs_signoff` | pare aqui — nunca ultrapasse um login |
| J | **Pedir acesso** | uma chave de API oficial ou solicitação de dados, um pedido de registros públicos/FOIA quando o dono for um órgão público, contato com o dono do site, licenciamento junto a um agregador ou fornecedor de dados. Evidência: a solicitação rascunhada (para o dono do projeto enviar) ou enviada, com data e destinatário | — |

C e D diferem pela origem da URL: C reproduz requisições que a própria página emite; D constrói requisições que a página nunca emite. Um acerto em D cai sob a regra de sign-off em `../anti-bot/protection-gaps.md`; um acerto em C normalmente não.

### O relatório de stuck

Quando todas as linhas estiverem cobertas, reporte `stuck` neste formato. Ele é a entrada para quem revisar ou contestar o resultado:

```json
{
  "target": "https://example.com/items/123/history",
  "status": "stuck",
  "families": {
    "A": [{"attempt": "GET /sitemap.xml", "url": "https://example.com/sitemap.xml", "client": "curl_cffi chrome", "egress": "dc-US", "status": 200, "challenged": null, "evidence": "req_0012", "outcome": "no data URLs"}],
    "B": [{"attempt": "Wayback CDX query", "url": "https://web.archive.org/cdx/search/cdx?url=example.com/items/*", "client": "requests", "egress": "local", "status": 200, "challenged": null, "evidence": "cdx_q_03", "outcome": "snapshots stop two years back"}],
    "D": [{"attempt": "GET /items/123/history.rss", "url": "https://example.com/items/123/history.rss", "client": "curl_cffi chrome", "egress": "dc-US", "status": 403, "challenged": "datadome", "evidence": "req_0088", "outcome": "challenge page"}],
    "J": [{"attempt": "data request to the site's data team", "url": "mailto:data@example.com", "client": "manual", "egress": "none", "status": null, "challenged": null, "evidence": "draft_01", "outcome": "drafted, awaiting project owner to send"}]
  },
  "best_partial": "list endpoint works for 10 pages; detail blocked",
  "blocking": {"layer": "JS challenge", "vendor": "DataDome", "marker": "captcha-delivery", "where": "/items/*/history"},
  "not_tried": [{"idea": "mobile app API", "why": "no app traffic available"}],
  "spent": {"requests": 412, "proxy_requests": 180, "proxy_usd": 0.62, "minutes": 95}
}
```

## Pegadinhas

- **Um único 403 não é um bloqueio.** Nem um bloqueio a partir de um IP ou de um país — um alvo "bloqueado" do exterior frequentemente está aberto a partir de um IP no próprio país.
- Um `200` com uma página de desafio no body é uma falha, e um `403` na página HTML não diz nada sobre suas XHRs. Registre os marcadores de header e body.
- *Páginas* exclusivas para login não tornam o *site* inteiro exclusivo para login. Verifique se os mesmos registros aparecem em uma superfície pública.
- Uma rota parcial (listagem funciona, detalhe bloqueado; páginas recentes funcionam, histórico limitado) é progresso — reporte-a como `best_partial`, nunca como "blocked".
- Um contestador revisando um relatório de stuck não deve repetir tentativas já registradas; o trabalho dele são as famílias e ideias que o primeiro agente não cobriu.
- Anote por que uma linha é N/A. "Não aplicável" sem motivo soa como "pulado".
- Um agente rascunha pedidos de acesso (família J); o dono do projeto decide se e por quem eles serão enviados.

## Relacionados

- `../anti-bot/protection-gaps.md` — família D em profundidade e a regra de sign-off
- `../anti-bot/ban-detection.md` — ler um bloqueio corretamente antes de escalar
- `../reference/README.md` — checklist de autocrítica e especificação do relatório de reconhecimento para o final de uma execução
