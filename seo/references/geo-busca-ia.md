# GEO / busca de IA

Posição oficial do Google: otimizar pra busca generativa **é** SEO.
Não existe disciplina separada com truque próprio. llms.txt, fatiar
texto em pedaços, reescrever "pra IA" e caçar menção são mitos que o
próprio Google rejeita. O que funciona é o fundamento bem feito.

## O que realmente ajuda a ser citado
- Página indexável e elegível a snippet (sem `noindex`, sem bloqueio).
- Entidade clara: quem é a pessoa/projeto, nome consistente no site,
  GitHub e perfis, `Person`/`sameAs` apontando certo.
- Passagem que responde direto: afirmação completa, com contexto, que
  se sustenta fora da página. Quem lê só o trecho entende.
- Estrutura escaneável: heading descritivo, lista quando é lista,
  tabela quando é comparação.
- Fato com fonte e data; experiência própria que ninguém mais tem.

## Crawlers de IA: controle por produto
Bloquear "robô de IA" no atacado mistura coisas diferentes:
- Treino (GPTBot, ClaudeBot): bloquear não afeta busca.
- Busca (OAI-SearchBot, PerplexityBot, Claude-SearchBot): bloquear
  tira da busca daquele produto.
- Busca a pedido do usuário (ChatGPT-User, Claude-User): bloquear
  impede a leitura quando alguém pede.
- Google-Extended: controla uso em Gemini, não afeta Google Search.

Decida por produto, confira o nome atual na documentação do fornecedor
antes de escrever regra, e registre a decisão no robots.txt com
comentário. Pra site pessoal que quer ser achado, o padrão sensato é
permitir busca e decidir treino separadamente.

## Honestidade
- Ninguém mede citação de forma completa; não prometa aparecer em
  AI Overview nem invente percentual de visibilidade.
- Correlação de menção de marca com citação não é receita: não
  fabrique menção.
- Recheque periódico vale mais que otimização especulativa: mesma
  pergunta, mesma ferramenta, compare com a baseline guardada.
