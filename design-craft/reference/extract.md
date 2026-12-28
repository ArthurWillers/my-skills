# Fluxo de Extract

Identifique padrões, componentes e design tokens reutilizáveis, e depois extraia e consolide tudo no design system para reuso sistemático.

## Passo 1: Descubra o design system

Encontre o design system, a biblioteca de componentes ou o diretório de UI compartilhada. Entenda a estrutura: organização de componentes, convenções de nomes, estrutura de design tokens e convenções de import/export.

Se não existir nenhum design system, não crie um ainda. Pergunte direto ao usuário antes de supor. Entenda primeiro o local e a estrutura preferidos.

## Passo 2: Identifique padrões

Procure oportunidades de extração na área-alvo:

- **Componentes repetidos**: padrões de UI semelhantes usados 3+ vezes (botões, cards, inputs)
- **Valores hardcoded**: cores, espaçamentos, tipografia e sombras que deveriam ser tokens
- **Variações inconsistentes**: múltiplas implementações do mesmo conceito
- **Padrões de composição**: padrões de layout ou interação que se repetem (linhas de formulário, grupos de toolbar, empty states)
- **Estilos tipográficos**: combinações repetidas de font-size + weight + line-height
- **Padrões de animação**: combinações repetidas de easing, duração ou keyframes

Avalie o valor: só extraia o que for usado 3+ vezes com a mesma intenção. Abstração prematura é pior do que duplicação.

## Passo 3: Planeje a extração

Crie um plano sistemático:

- **Componentes a extrair**: quais elementos de UI viram componentes reutilizáveis?
- **Tokens a criar**: quais valores hardcoded viram design tokens?
- **Variantes a suportar**: quais variações cada componente precisa?
- **Convenções de nomes**: nomes de componentes, tokens e props que sigam os padrões existentes
- **Caminho de migração**: como refatorar os usos existentes para consumir as novas versões compartilhadas

Design systems crescem de forma incremental. Extraia o que é claramente reutilizável agora, não tudo que talvez seja reutilizável algum dia.

## Passo 4: Extraia e enriqueça

Construa versões melhoradas e reutilizáveis:

- **Componentes**: API de props clara com padrões sensatos, variantes adequadas para diferentes casos de uso, acessibilidade embutida (ARIA, navegação por teclado, gerenciamento de foco), documentação e exemplos de uso
- **Design tokens**: nomenclatura clara (primitivo vs. semântico), hierarquia e organização adequadas, documentação de quando usar cada token
- **Padrões**: quando usar este padrão, exemplos de código, variações e combinações

## Passo 5: Migre

Substitua os usos existentes pelas novas versões compartilhadas:

- **Encontre todas as ocorrências**: busque pelos padrões que você extraiu
- **Substitua sistematicamente**: atualize cada uso para consumir a versão compartilhada
- **Teste a fundo**: garanta paridade visual e funcional
- **Delete código morto**: remova as implementações antigas

## Passo 6: Documente

Atualize a documentação do design system:

- Adicione os novos componentes à biblioteca de componentes
- Documente o uso e os valores dos tokens
- Adicione exemplos e diretrizes
- Atualize o Storybook ou catálogo de componentes, se houver

**Evite**:
- Extrair implementações pontuais e presas a um contexto sem generalização
- Criar componentes tão genéricos que ficam inúteis
- Extrair sem considerar as convenções do design system existente
- Pular tipagem TypeScript adequada ou documentação de props
- Criar tokens para cada valor isolado (tokens devem ter significado semântico)
- Extrair coisas com intenções diferentes (dois botões parecidos que cumprem propósitos distintos devem continuar separados)
