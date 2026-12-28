# Confiabilidade

**Escopo:** Fazer extrações sobreviverem em escala. Concorrência, retomada após falha, execuções idempotentes, políticas de retry, monitoramento de progresso.

Se você estiver fazendo scraping de >100 registros ou se o job for agendado, leia esta pasta.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `concurrency-curl-cffi.md` | Quando paralelizar, como perguntar ao usuário antes de fazer isso, padrões de ThreadPool, rate limit. Além da pegadinha específica: `curl_cffi.Session` serializa — precisa de sessões por thread com `threading.local()` para paralelismo real. |
| `resumable-extraction.md` | Sistema de checkpoint, escritas incrementais em `.jsonl`, padrões de reinício sem perda de dados. |
| `idempotent-runs.md` | Carregar IDs conhecidos do destino na inicialização, pular buscas para registros já presentes. Trade-offs entre primeira execução e execuções subsequentes. |
| `live-monitor.md` | Dashboard de progresso em tempo real via servidor HTTP da stdlib + polling no navegador. |
