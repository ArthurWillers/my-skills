# Automação de Navegador

**Escopo:** Quando requisições HTTP sozinhas não bastam. Use um navegador real para: resolver um desafio JS, coletar cookies autenticados, capturar requisições XHR que você não conseguiria prever de outra forma ou clicar por um fluxo que não tem equivalente em API.

**Prefira sempre HTTP primeiro** (veja `../discovery/` e `../site-patterns/`). Navegadores são lentos, frágeis, caros e mais fáceis de detectar do que um cliente HTTP bem personificado.

## Quando você realmente precisa de um navegador

| Necessidade | Arquivo |
|---|---|
| Capturar um token de autenticação / cookie de sessão e continuar com HTTP barato | `browser-bootstrap-handoff.md` |
| Capturar requisições XHR para fazer engenharia reversa de uma API | `browser-techniques.md` (network listener, interceptação de rotas) |
| Persistir cookies entre execuções (evitar fazer login novamente) | `session-cache.md` |
| Site exige execução de JS + sinais comportamentais (mouse, temporização) | `browser-techniques.md` (seção modo stealth: `playwright-stealth`, `patchright`) |

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `browser-techniques.md` | Injeção de requisições, network listener, interceptação de rotas, truques de modo stealth. |
| `browser-bootstrap-handoff.md` | Use um navegador real uma vez para passar por um desafio / capturar um token de sessão e faça o handoff de cookies + headers para um cliente HTTP barato no trabalho em massa. |
| `session-cache.md` | Cache JSON de cookie/sessão com TTL; coleta automática de cookies novos via navegador headless quando expirados. |
