# Sticky proxy sessions (conceito universal)

Uma "sticky session" fixa todas as suas requisições por meio de um proxy residential em um **único IP de saída** durante a duração da sessão. Sem ela, o proxy rotaciona IPs a cada requisição — o que quebra qualquer alvo que vincule cookies de sessão, tokens CSRF ou estado de autenticação ao IP do cliente.

## Quando você precisa de uma sticky session

- O alvo usa cookies de sessão (a maioria dos aplicativos legados — ASP.NET, ColdFusion, JSP)
- O alvo usa proteção anti-falsificação estilo CSRF / VIEWSTATE / `_token`
- O alvo usa o cookie `cf_clearance` da Cloudflare (vinculado ao IP)
- O alvo faz geo-block: um proxy rotativo cujos IPs ocasionalmente caem fora da região permitida vai falhar de forma intermitente
- Sempre que mudar de IP no meio da sessão produzir HTTP 421, 403 ou 200+Error

Se o seu alvo é uma API JSON simples sem cookies, você normalmente não precisa de sticky — IPs rotativos resolvem.

## Como os provedores implementam

O mecanismo varia, mas a semântica é a mesma. Para criar uma sessão: peça uma ao proxy. Para reutilizá-la: inclua o ID da sessão nas requisições subsequentes.

| Provedor | Como iniciar a sessão | Como fixar requisições seguintes |
|---|---|---|
| **Zyte / Crawlera** | Envie o header `X-Crawlera-Session: create` na primeira requisição; capture o SID retornado | Envie `X-Crawlera-Session: <SID>` nas requisições seguintes |
| Bright Data | Sufixo no username `-session-<random_id>` (você gera o ID) | Mesmo sufixo nas requisições seguintes |
| Oxylabs | Sufixo no username `-sessid-<id>` | Mesmo sufixo |
| Smartproxy | Sufixo no username `-session-<id>` | Mesmo sufixo |
| Webshare | Sem sticky explícito no plano básico; mesmo IP se você reutilizar o mesmo endpoint de proxy | N/A |

Para o playbook completo do Zyte, veja `proxy-zyte.md`.

## TTL de sessão

Sticky sessions têm um TTL — geralmente 10-30 minutos de inatividade, às vezes 1-2 horas no total. Após a expiração, o ID da sessão retorna um erro (conforme o provedor — veja o decodificador em `proxy-zyte.md`).

Para crawls de longa duração (horas), renove a sessão de forma oportunista:
- Após cada lote de páginas
- Após qualquer resposta 5xx
- Periodicamente por tempo de relógio (a cada ~20 min)

## Quantas sessões

- **Uma sessão global** para fluxos stateful (busca → paginação → detalhe). Todas as requisições devem compartilhar o mesmo IP de saída.
- **Uma sessão por worker** se você paralelizar múltiplos fluxos de busca independentes. Cada um pode ter sua própria sessão.
- **Evite**: uma sessão por requisição. Isso anula o propósito — você volta a rotacionar IPs.

Coletas concorrentes **dentro** de uma única sessão (ex.: buscas paralelas de detalhes em um crawl paginado) funcionam bem; elas compartilham o mesmo ID de sessão e IP de saída. Veja `../reliability/concurrency-curl-cffi.md`.

## Considerações de custo

Sticky sessions não custam a mais na maioria dos provedores, mas reduzem sua rotação efetiva. Se um alvo aplica rate limit por IP em 100 req/min, uma única sticky session nunca poderá ultrapassar isso — mesmo com 50 threads concorrentes.

Soluções:
- Use múltiplas sticky sessions paralelas (cada uma com seu próprio ID de sessão)
- Renove sessões de forma mais agressiva para cair em IPs diferentes

## Relacionados

- `proxy-zyte.md` — playbook completo de sticky session no Zyte
- `proxy-providers.md` — cola rápida entre provedores
- `../reliability/concurrency-curl-cffi.md` — compartilhando uma sessão entre threads
- `../anti-bot/error-decoders.md` — como é o erro de "sessão expirada" em cada provedor
