# Descoberta

**Escopo:** Como descobrir *o que* extrair e *onde* os dados realmente vivem — antes de escrever uma única linha de código de extração.

Ao encarar um novo alvo, comece por aqui.

## Arquivos

| Arquivo | Quando ler |
|---|---|
| `autonomous-discovery.md` | Antes de perguntar qualquer coisa ao usuário. Checklist de 5 minutos (robots.txt, sitemaps, JSON embutido, caminhos comuns de API) para encontrar os dados por conta própria. |
| `google-deep-research.md` | Quando o usuário não tem uma URL — apenas um tema. Fluxo em 4 fases: 2–10 palavras-chave do usuário → expandir para ≥12 → ≥300 consultas no Google → triagem de candidatos. |
| `link-graph-traversal.md` | Quando o usuário fornece uma URL de entrada, mas os dados estão enterrados dentro do site. Travessia BFS pontuada para encontrar a página de dados; tenta atalhos baratos (sitemap, caixa de busca, `site:` no Google) primeiro. |
| `devtools-workflow.md` | Quando a descoberta autônoma falha. Passo a passo para pedir ao usuário que inspecione o DevTools e copie um curl. |
| `devtools-prompts.md` | Templates para pedir ao usuário que extraia uma requisição específica do DevTools — sempre ancore em um valor visível na página. |
| `har-parser.md` | Como fazer parse de um arquivo `.har` em Python: filtrar a entrada relevante, extrair URL/headers/body, reconstruir o curl. |
| `har-driven-workflow.md` | O fluxo completo de 8 passos usado para inicializar um novo scraper a partir de um arquivo HAR. |
| `exhaustion-checklist.md` | Antes de reportar um alvo como bloqueado ou impossível. Dez famílias de rotas (A–J, incluindo arquivos históricos e pedido de acesso), cada uma exigindo evidência registrada em um formato fixo de tentativa; agentes só podem reportar `stuck`, usando o formato de relatório de stuck. |
