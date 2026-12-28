Reduza um design à sua essência. Remova tudo que não justifique o espaço que ocupa: elementos redundantes, informação repetida, ruído decorativo e complexidade cosmética.


---

## Avalie o estado atual

Analise o que faz o design parecer complexo ou carregado:

1. **Identifique as fontes de complexidade**:
   - **Elementos demais**: botões competindo entre si, informação redundante, poluição visual
   - **Variação excessiva**: cores, fontes, tamanhos e estilos demais sem propósito
   - **Sobrecarga de informação**: tudo visível ao mesmo tempo, sem progressive disclosure
   - **Ruído visual**: bordas, sombras, fundos e decorações desnecessárias
   - **Hierarquia confusa**: não fica claro o que importa mais
   - **Feature creep**: opções, ações ou caminhos demais ao mesmo tempo

2. **Encontre a essência**:
   - Qual é o objetivo principal do usuário? (Deve existir UM)
   - O que é realmente necessário vs. desejável?
   - O que pode ser removido, ocultado ou combinado?
   - Qual é os 20% que entregam 80% do valor?

Se algo disso não estiver claro no código, não adivinhe. Pergunte direto ao usuário antes de supor.

Simplicidade não é remover funcionalidades. É remover obstáculos entre o usuário e o objetivo dele. Todo elemento precisa justificar a própria existência.

## Planeje a simplificação

Crie uma estratégia de edição implacável:

- **Propósito central**: qual é a ÚNICA coisa que isso precisa resolver?
- **Elementos essenciais**: o que é realmente indispensável para cumprir esse propósito?
- **Progressive disclosure**: o que pode ficar oculto até ser necessário?
- **Oportunidades de consolidação**: o que pode ser combinado ou integrado?

Conte com dizer não a boas ideias para abrir espaço para uma execução excelente.

## Simplifique o design

Remova complexidade de forma sistemática nestas dimensões:

### Arquitetura da informação
- **Reduza o escopo**: remova ações secundárias e informação redundante
- **Progressive disclosure**: esconda complexidade atrás de pontos de entrada claros (acordeões, modais, fluxos em etapas)
- **Combine ações relacionadas**: junte botões parecidos, consolide formulários, agrupe conteúdo relacionado
- **Hierarquia clara**: UMA ação primária, poucas ações secundárias, todo o resto terciário ou oculto
- **Remova redundância**: se já está dito em outro lugar, não repita aqui

### Simplificação visual
- **Reduza a paleta de cores**: mantenha 1-2 cores decorativas ou de marca mais neutros, não 5-7; mantenha cores semânticas (sucesso, alerta, erro) e acompanhe cada uma de um sinal que não dependa só de cor
- **Limite a tipografia**: uma família tipográfica, no máximo 3-4 tamanhos, 2-3 pesos
- **Remova decorações**: elimine bordas, sombras e fundos que não sirvam à hierarquia nem à função
- **Achate a estrutura**: reduza aninhamento, remova containers desnecessários; nunca aninhe cards dentro de cards
- **Remova cards desnecessários**: cards não são obrigatórios para layout básico; use espaçamento e alinhamento no lugar
- **Espaçamento consistente**: use uma única escala de espaçamento e remova gaps arbitrários

### Simplificação de layout
- **Fluxo linear**: troque grids complexos por fluxo vertical simples sempre que possível
- **Remova sidebars**: traga conteúdo secundário para o fluxo principal ou oculte
- **Largura total**: use o espaço disponível com generosidade em vez de layouts complexos de múltiplas colunas
- **Alinhamento consistente**: escolha esquerda ou centro e mantenha
- **Espaço em branco generoso**: deixe o conteúdo respirar, não aperte tudo junto

### Simplificação de interação
- **Reduza escolhas**: menos botões, menos opções, caminho mais claro (o paradoxo da escolha é real)
- **Padrões inteligentes**: automatize escolhas comuns, só pergunte quando necessário
- **Ações inline**: troque fluxos em modal por edição inline sempre que possível
- **Remova etapas**: o fluxo consegue perder um passo?
- **Próxima ação clara**: UMA próxima ação óbvia, não cinco competindo

### Simplificação de conteúdo
- **Texto mais curto**: corte enchimento, não significado
- **Voz ativa**: "Salvar alterações" em vez de "As alterações serão salvas"
- **Remova jargão**: linguagem direta sempre vence
- **Estrutura escaneável**: parágrafos curtos, listas com bullets, títulos claros
- **Só o essencial**: corte texto de marketing e rodeios
- **Remova texto redundante**: sem títulos repetindo a introdução, sem explicações repetidas — diga uma vez

### Simplificação de código
- **Remova código não usado**: CSS morto, componentes sem uso, arquivos órfãos
- **Achate árvores de componentes**: reduza a profundidade de aninhamento
- **Consolide estilos**: junte estilos parecidos, use utilitários de forma consistente
- **Reduza variantes**: esse componente precisa mesmo de 12 variações, ou 3 cobrem 90% dos casos?

**Evite**:
- Remover funcionalidade necessária (simplicidade ≠ falta de recursos)
- Sacrificar acessibilidade em nome da simplicidade (labels claros e ARIA continuam obrigatórios)
- Simplificar tanto que fique obscuro (mistério ≠ minimalismo)
- Remover informação que o usuário precisa para tomar decisões
- Eliminar a hierarquia por completo (algumas coisas precisam se destacar)
- Simplificar demais domínios complexos (ajuste a complexidade à complexidade real da tarefa)

## Verifique a simplificação

Garanta que a simplificação melhora a usabilidade:

- **Conclusão de tarefa mais rápida**: o usuário alcança o objetivo mais depressa?
- **Menor carga cognitiva**: ficou mais fácil entender o que fazer?
- **Continua completo**: todas as funcionalidades necessárias continuam acessíveis?
- **Hierarquia mais clara**: está óbvio o que importa mais?
- **Melhor performance**: o design mais simples carrega mais rápido?

## Documente a complexidade removida

Se você removeu funcionalidades ou opções:
- Documente por que foram removidas
- Avalie se precisam de pontos de acesso alternativos
- Anote qualquer feedback de usuário que mereça acompanhamento

Quando os cortes estiverem no ponto certo, passe para `/design-craft polish` para o acabamento final. Como disse Antoine de Saint-Exupéry: "A perfeição é alcançada não quando não há mais nada a acrescentar, mas quando não há mais nada a retirar."
