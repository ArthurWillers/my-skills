# Relatório e nota (modo completo)

## Nota 0–100 ponderada
Heurística de checklist pra priorizar correção — declare isso no
relatório. Não é previsão de ranking nem comparável entre sites
diferentes.

| Área | Peso |
|---|---|
| Rastreabilidade e indexação | 25 |
| On-page (title, meta, headings, links) | 20 |
| Conteúdo e E-E-A-T | 20 |
| Dados estruturados | 10 |
| Performance e mobile | 15 |
| GEO / entidade / descoberta | 10 |

Área opcional (local, e-commerce, backlinks) só entra se o site for
disso; aí redistribua o peso e diga que redistribuiu.

## Formato do relatório
1. Resumo em 3 linhas: estado geral, maior risco, maior ganho fácil.
2. Achados por prioridade, cada um com: evidência medida, impacto,
   correção na fonte, como rechecar.
3. Nota por área com o que derrubou cada uma.
4. Plano de ação: agora / depois / ignorar de propósito, com esforço
   estimado honesto.
5. Não verificado: lista explícita do que faltou medir e por quê.
6. Baseline: guarde o JSON do scanner com data pra próxima comparação
   (drift). Mudança sem baseline é opinião.

## Prioridade
Bloqueio de indexação > apresentação quebrada no resultado > conteúdo
fraco > polimento técnico. Correção que piora leitura não entra,
mesmo se "ajudar SEO" segundo algum checklist.
