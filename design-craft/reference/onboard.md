> **Contexto adicional necessário**: o "momento aha" que você quer que os usuários alcancem e o nível de experiência deles.

Leve os usuários ao primeiro valor o mais rápido possível. O papel do onboarding não é ensinar o produto. O papel dele é levar as pessoas ao momento que prova que o produto vale o tempo delas.

## Avaliar necessidades de onboarding

Entenda o que os usuários precisam aprender e por quê:

1. **Identifique o desafio**:
   - O que os usuários estão tentando realizar?
   - O que está confuso ou pouco claro na experiência atual?
   - Onde os usuários travam ou abandonam?
   - Qual é o "momento aha" que queremos que alcancem?

2. **Entenda os usuários**:
   - Qual é o nível de experiência? (Iniciantes, usuários avançados, misto?)
   - Qual é a motivação? (Animados explorando? Obrigados pelo trabalho?)
   - Qual é o tempo disponível? (5 minutos? 30 minutos?)
   - Quais alternativas conhecem? (Vindo de concorrente? Novos na categoria?)

3. **Defina sucesso**:
   - Qual é o mínimo que precisam aprender para ter sucesso?
   - Qual é a ação-chave que queremos que tomem? (Primeiro projeto? Primeiro convite?)
   - Como sabemos que o onboarding funcionou? (Taxa de conclusão? Tempo até valor?)

O onboarding deve levar os usuários a valor o mais rápido possível, não ensinar tudo que existe.

## Princípios de onboarding

Siga estes princípios centrais:

### Mostre, não conte
- Demonstre com exemplos funcionais, não apenas descrições
- Entregue funcionalidade real no onboarding, não um modo tutorial separado
- Use revelação progressiva, ensine uma coisa por vez

### Torne opcional (quando possível)
- Deixe usuários experientes pularem o onboarding
- Não bloqueie o acesso ao produto
- Ofereça opções como "Pular" ou "Vou explorar por conta própria"

### Tempo até valor
- Leve os usuários ao "momento aha" o quanto antes
- Coloque na frente os conceitos mais importantes
- Ensine os 20% que entregam 80% do valor
- Deixe recursos avançados para descoberta contextual

### Contexto acima de cerimônia
- Ensine recursos quando o usuário precisar deles, não antes
- Estados vazios são oportunidades de onboarding
- Tooltips e dicas no ponto de uso

### Respeite a inteligência do usuário
- Não trate como criança nem explique demais
- Seja conciso e claro
- Assuma que os usuários conseguem entender padrões comuns

## Desenhar experiências de onboarding

Crie o onboarding certo para o contexto:

### Onboarding inicial do produto

**Tela de boas-vindas**:
- Proposta de valor clara (o que é este produto?)
- O que o usuário vai aprender/realizar
- Estimativa de tempo (honesta sobre o esforço)
- Opção de pular (para usuários experientes)

**Configuração de conta**:
- Informações mínimas obrigatórias (colete o resto depois)
- Explique por que está pedindo cada informação
- Padrões inteligentes onde possível
- Login social quando fizer sentido

**Introdução aos conceitos centrais**:
- Apresente 1–3 conceitos centrais (não tudo)
- Use linguagem simples e exemplos
- Interativo sempre que possível (fazer, não só ler)
- Indicação de progresso (passo 1 de 3)

**Primeiro sucesso**:
- Guie o usuário a realizar algo real
- Exemplos ou templates pré-preenchidos
- Celebre a conclusão (sem exagero)
- Próximos passos claros

### Descoberta e adoção de recursos

**Estados vazios**:
Em vez de espaço em branco, mostre:
- O que vai aparecer ali (descrição + captura/ilustração)
- Por que isso tem valor
- CTA claro para criar o primeiro item
- Opção de exemplo ou template

Exemplo:
```
Nenhum projeto ainda
Projetos ajudam você a organizar seu trabalho e colaborar com sua equipe.
[Criar primeiro projeto] ou [Começar de um template]
```

**Tooltips contextuais**:
- Aparecem no momento relevante (primeira vez que o usuário vê o recurso)
- Apontam direto para o elemento de UI relevante
- Explicação curta + benefício
- Dispensáveis (com opção "Não mostrar novamente")
- Link opcional "Saiba mais"

**Anúncios de recursos**:
- Destaque novos recursos quando forem lançados
- Mostre o que há de novo e por que importa
- Deixe o usuário testar imediatamente
- Dispensáveis

**Onboarding progressivo**:
- Ensine recursos quando o usuário cruzar com eles
- Badges ou indicadores em recursos novos/não usados
- Libere complexidade aos poucos (não mostre todas as opções de cara)

### Tours guiados e walkthroughs

**Quando usar**:
- Interfaces complexas com muitos recursos
- Mudanças significativas em produto existente
- Ferramentas específicas de setor que exigem conhecimento de domínio

**Como desenhar**:
- Destaque elementos específicos de UI (escureça o resto da página)
- Mantenha passos curtos (máximo de 3–7 passos por tour)
- Permita que o usuário clique livremente durante o tour
- Inclua opção "Pular tour"
- Permita rever depois (menu de ajuda)

**Boas práticas**:
- Interativo acima de passivo (deixe o usuário clicar em botões reais)
- Foco no fluxo de trabalho, não nos recursos ("Crie um projeto", não "Este é o botão de projeto")
- Forneça dados de exemplo para que as ações funcionem

### Tutoriais interativos

**Quando usar**:
- Usuários precisam de prática mão na massa
- Conceitos são complexos ou pouco familiares
- Alto risco (melhor praticar em ambiente seguro)

**Como desenhar**:
- Ambiente sandbox com dados de exemplo
- Objetivos claros ("Crie um gráfico mostrando vendas por região")
- Orientação passo a passo
- Validação (confirme que fizeram certo)
- Momento de formatura (você está pronto!)

### Documentação e ajuda

**Ajuda dentro do produto**:
- Links de ajuda contextual espalhados pela interface
- Referência de atalhos de teclado
- Central de ajuda pesquisável
- Tutoriais em vídeo para fluxos complexos

**Padrões de ajuda**:
- Ícone `?` perto de recursos complexos
- Links "Saiba mais" em tooltips
- Dicas de atalho de teclado (`⌘K` exibido na caixa de busca)

## Design de estado vazio

Um estado vazio de primeiro uso carrega todas as cinco partes abaixo. Os outros tipos listados depois precisam de menos: um estado limpo pelo usuário fica leve, e um estado sem resultados precisa sobretudo de uma saída.

### O que vai aparecer aqui
"Seus projetos recentes aparecerão aqui"

### Por que importa
"Projetos ajudam você a organizar seu trabalho e colaborar com sua equipe"

### Como começar
[Criar projeto] ou [Importar de template]

### Interesse visual
Ilustração ou ícone (não só texto numa página em branco)

### Ajuda contextual
"Precisa de ajuda para começar? [Assistir tutorial de 2 min]"

**Tipos de estado vazio**:
- **Primeiro uso**: Nunca usou este recurso (enfatize o valor, ofereça template)
- **Limpo pelo usuário**: Apagou tudo intencionalmente (toque leve, fácil de recriar)
- **Sem resultados**: Busca ou filtro não retornou nada (sugira outra consulta, limpe filtros)
- **Sem permissão**: Não pode acessar (explique o motivo e como pedir acesso)
- **Estado de erro**: Falhou ao carregar (explique o que houve, opção de tentar de novo)

## Padrões de implementação

### Abordagens técnicas:

**Bibliotecas de tooltip**: Floating UI, Tippy.js
**Bibliotecas de tour**: Driver.js, React Joyride (ambas MIT)
**Padrões de modal**: Focus trap, backdrop, ESC para fechar
**Rastreamento de progresso**: LocalStorage para estados "vistos"
**Analytics**: Acompanhe conclusão e pontos de abandono

**Padrões de armazenamento**:
```javascript
// Namespace keys by account id + onboarding version, so a shared browser
// doesn't let one account's progress hide onboarding for another.
localStorage.setItem('onboarding-completed:v1:' + userId, 'true');
localStorage.setItem('feature-tooltip-seen-reports:v1:' + userId, 'true');
```

Mostre o onboarding uma vez: acompanhe a conclusão e respeite dispensas.

**Evite**:
- Forçar usuários a passar por um onboarding longo antes de poder usar o produto
- Tratar usuários com condescendência com explicações óbvias
- Mostrar o mesmo tooltip repetidamente (respeite dispensas)
- Bloquear toda a UI durante o tour (deixe explorar)
- Criar modo tutorial separado desconectado do produto real
- Sobrecarregar com informação logo de início (revelação progressiva!)
- Esconder "Pular" ou dificultar encontrá-lo
- Esquecer usuários recorrentes (não mostre o onboarding inicial de novo)

## Verificar a qualidade do onboarding

Teste com usuários reais:

- **Tempo de conclusão**: Os usuários conseguem concluir o onboarding rápido?
- **Compreensão**: Os usuários entendem depois de concluir?
- **Ação**: Os usuários dão o próximo passo desejado?
- **Taxa de pulo**: Usuários demais estão pulando? (Talvez esteja longo ou sem valor)
- **Taxa de conclusão**: Os usuários estão concluindo? (Se estiver baixa, simplifique)
- **Tempo até valor**: Quanto tempo até o usuário obter o primeiro valor?

Quando os usuários atingirem o momento aha rápido e não abandonarem, passe para `/design-craft polish` para o acabamento final.
