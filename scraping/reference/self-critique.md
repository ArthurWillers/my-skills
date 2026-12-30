# Autocrítica — antes de declarar concluído

Uma disciplina para executar **ao final de todo scrape**, antes de dizer ao usuário "bronze entregue" / "concluído" / "extração completa". O objetivo é sinalizar o que você pode ter deixado passar — explicitamente — em vez de deixar o usuário descobrir depois.

Isto não é opcional. Mesmo em um scrape trivial, faça o roteiro de 5 minutos abaixo.

## Quando executar

- Depois que bronze foi gravado e validado de ponta a ponta (linha de amostra inspecionada, contagens fazem sentido)
- Antes de enviar a mensagem final de entrega ao usuário
- Antes de gerar o relatório de recon (veja `recon-report.md` — a autocrítica vira a Seção 8 do relatório)

Se você está no meio de um ciclo iterativo ("corrigir este seletor, reexecutar"), a autocrítica só dispara quando você estiver prestes a declarar o ciclo concluído. Não precisa rodar a cada iteração.

## As cinco categorias (cubra sempre todas as cinco, nesta ordem)

### 1. Lacunas

Pontos de dados que o usuário pediu e você **não** capturou, ou capturou parcialmente. Para cada um:
- Qual campo está ausente / incompleto
- Por que você não conseguiu capturá-lo (atrás de autenticação? ausente em qualquer resposta? exigiria outra técnica de extração?)
- O que seria necessário para recuperar (outro endpoint, navegador, proxy pago, segunda passada)

Exemplo:
> **Lacuna:** `published_date` está ausente em ~12% dos registros. Causa: esses registros estão na categoria "Arquivados", onde a fonte omite o campo por completo. Para recuperar: cruzar com o resumo anual em PDF do site (scrape separado).

Se não houver lacunas, escreva "**Lacunas:** nenhuma — todos os campos solicitados foram capturados." Não pule a seção.

### 2. Afirmações não validadas

Qualquer coisa que você reportou como "funcionando", mas não chegou a testar de ponta a ponta. Casos comuns:
- Seletores encontrados no HTML, mas nunca extraídos com um parser
- Endpoints de API encontrados no HAR, mas nunca reexecutados com uma requisição nova
- Caminhos JSON identificados, mas não parseados contra uma resposta real
- Paginação "deve funcionar" porque o padrão de URL é consistente — mas você só buscou as páginas 1 e 2

Para cada item: dê nome, diga qual nível de validação foi feito e diga o que a validação completa exigiria.

Exemplo:
> **Não validado:** paginação além da página 5 não foi testada. Páginas 1 e 2 confirmadas; páginas 3–5 inferidas pelos metadados da resposta. Validação completa = percorrer todas as páginas e confirmar `len(results) == reported_total`.

### 3. Premissas

Coisas que você tomou como certas sem verificar. As grandes recorrentes:
- "A paginação segue o mesmo padrão para todas as consultas" — só testou uma consulta
- "O schema é consistente entre categorias" — só testou uma categoria
- "Os rótulos dos campos são estáveis" — a mesma família de fontes ([[templated-cms-schema-drift]]) frequentemente varia rótulos por tenant
- "Acesso público" — só testou sem login, não testou logado (o que pode expor mais dados ou dados diferentes)
- "Estável ao longo do tempo" — só rodou hoje; frontends antes/depois de deploy podem emitir formatos diferentes

Liste as premissas críticas. Se uma falhar em produção, o que quebra?

Exemplo:
> **Premissa:** parser testado em 5 registros da categoria "Livros". Outras categorias (Eletrônicos, Roupas, Móveis) assumidas como consistentes — não verificado. Risco: uma categoria diferente pode emitir nomes de campos diferentes.

### 4. Risco de obsolescência

O que nos dados / na extração é **sensível ao tempo ou ao contexto** e pode invalidar o scraper depois:
- Conteúdo bloqueado geograficamente (preços em $USD quando executado de IP dos EUA, diferentes da UE)
- Estado dependente de sessão (visualização logada vs. anônima)
- Layouts de teste A/B (DOM diferente para buckets de usuários diferentes)
- IDs de build de frontend (persisted queries de [[graphql]] mudam a cada deploy; caminhos `_next/data/<buildId>` de [[spa-frameworks]] são invalidados)
- Conteúdo baseado em data (o "mais recente" de hoje não é o de amanhã)
- Contagens/totais capturados em um instante específico

Exemplo:
> **Obsolescência:** os preços são bloqueados geograficamente. Esta execução usou um proxy sticky dos EUA; o mesmo scrape a partir de um IP da UE retorna valores em EUR por meio de um cookie `currency` diferente. Se o usuário precisar de múltiplas regiões, parametrize a região do proxy.

### 5. Recomendações

Próximos passos **específicos** que resolveriam lacunas / afirmações não validadas / premissas. Não diga "reexecute tudo" — aponte a menor ação que fecha a maior incerteza.

Formate como uma lista objetiva:
- Um bullet por recomendação
- Cada uma com escopo definido (qual lacuna/premissa ela endereça)
- Cada uma com custo estimado (1 linha de código, 1 hora, 1 dia)

Exemplo:
> **Recomendações:**
> - Para fechar a premissa de "consistência de schema": reexecutar o parser contra uma amostra de 10 registros das categorias Eletrônicos + Móveis. ~5 minutos.
> - Para fechar a lacuna de "paginação além da página 5": rodar o scraper existente até o fim (todas as 47 páginas) uma vez e comparar a contagem de linhas com o total reportado. ~30 minutos.
> - Para lidar com a invalidação de `doc_id` em deploys de frontend: adicionar um hook de inicialização que extrai o `doc_id` atual do bundle JS em produção. ~1 hora. Veja `../site-patterns/graphql.md`.

## Como apresentar

A autocrítica é uma **seção na mensagem final de entrega** — não um artefato separado. Para os três níveis de abordagem:

**Iniciante em scraping** — Versão em linguagem simples, sem jargão. Apresente como "coisas para conferir do seu lado":
> Antes de usar isso, alguns pontos para saber:
> - Capturei 87 registros de um total esperado de ~90. Três estavam em uma categoria que não consegui ler porque a fonte ocultou o campo de data. Talvez valha conferir esses manualmente.
> - Testei o parser especificamente em uma categoria de produtos. Se você rodar isso em outras categorias, confira algumas linhas para garantir que as colunas ficaram certas.
> - Os preços deste site variam por país. Fiz o scrape a partir de uma conexão dos EUA — se precisar de outras regiões, me avise.

**Alguma experiência** — Use a estrutura de 5 categorias com títulos simples. Evite jargões como "premissa crítica":
> ## Autocrítica
> **Lacunas:** ...
> **Não validado:** ...
> **Premissas:** ...
> **Obsolescência:** ...
> **Recomendações:** ...

**Experiente** — Versão técnica enxuta com vocabulário completo:
> ## Autocrítica
> - **Lacunas:** `created_at` ausente em 12% (categoria Discontinued)
> - **Não validado:** paginação além da página 5; `len(results) == total` não validado com assert
> - **Premissas:** parser testado apenas na categoria Books; schema drift não testado em Electronics/Clothing/Furniture
> - **Obsolescência:** preços geo-locked (IP dos EUA); `doc_id` fixado para o build atual do frontend
> - **Recomendações:** testar amostra de outras categorias (~5min); adicionar hook de refresh do `doc_id` (~1h)

## Antipadrões específicos da autocrítica

- **Não encha linguiça.** Cinco seções vazias ficam piores do que três seções honestas + duas "nenhuma". Seja específico ou pule.
- **Não liste trivialidades como lacunas.** "Não extraí o rodapé da página" não é uma lacuna, a menos que o usuário tenha pedido o rodapé da página.
- **Não se recuse a entregar por causa da autocrítica.** A autocrítica existe para expor risco, não para travar a entrega. Entregue bronze + autocrítica juntos; deixe o usuário priorizar.
- **Não peça desculpas.** "Infelizmente não consegui..." soa como relatório de esforço seu. O usuário se importa com os dados e o que fazer a seguir, não com o quanto você tentou.

## Relacionados

- `medallion-architecture.md` — a autocrítica faz parte da entrega de bronze; propostas de silver/gold vêm depois
- `anti-patterns.md` — a maioria das "lacunas" mapeia para um dos antipadrões listados (ex.: "validação de um único registro" → lacuna de schema drift)
