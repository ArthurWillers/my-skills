# Abordagem — fluxos de intake por nível de experiência

**Escopo:** o Passo 0 da skill (intake) é direcionado pelo nível de experiência autodeclarado pelo usuário. Cada arquivo nesta pasta corresponde a um fluxo de intake.

`SKILL.md` sempre faz primeiro a pergunta sobre experiência (Q1, isolada) e depois carrega o fluxo correspondente daqui.

## Arquivos

| Arquivo | Quando usar | Estilo |
|---|---|---|
| `new-to-scraping.md` | Usuário escolheu "Iniciante em scraping" (primeira vez ou quase) | Uma pergunta por mensagem; explique o quê / por quê / como; defina todo termo técnico inline |
| `some-experience.md` | Usuário escolheu "Alguma experiência" (já construiu um scraper antes) | Todas as seis perguntas em uma mensagem com linhas curtas de contexto |
| `experienced.md` | Usuário escolheu "Experiente" (conhece curl, HAR, TLS impersonation, proxies) | Todas as seis perguntas em uma mensagem enxuta, sem explicações |

## O que o intake cobre

Todos os três fluxos perguntam as mesmas seis coisas (em profundidades diferentes):

1. URL alvo
2. Dados necessários
3. Volume (contagem aproximada de registros)
4. curl ou HAR (captura preferida; ou descoberta autônoma)
5. Autenticação
6. Formato de saída (CSV / JSON / Excel / banco de dados)

**O que o intake NÃO pergunta:** frequência / agendamento recorrente. Execuções recorrentes exigem infraestrutura (cron, Prefect, Airflow, GitHub Actions) que você não consegue configurar nem manter para o usuário. Construa um script one-shot; o próprio usuário cuida do agendamento.
