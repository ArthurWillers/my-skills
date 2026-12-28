# Profundidade do modo Operate (e notas de Read)

Quando o design SERVE ao produto: UIs de app, dashboards administrativos, painéis de configuração, tabelas de dados, ferramentas, superfícies autenticadas, qualquer lugar onde o usuário está numa tarefa. O modo é por superfície, não por projeto: a landing page de uma ferramenta ainda é Persuade; a documentação de uma casa de moda ainda é Read; um índice de docs é Read, não Persuade. O essencial está nos modos do SKILL.md e em [craft-floor.md](craft-floor.md); este arquivo é aprofundamento, escrito para superfícies Operate. Superfícies Read (docs, guias, textos longos) usam o modo Read do SKILL.md mais as regras de tipografia e consistência deste arquivo; sua medida de prosa e navegação importam mais que densidade de componentes.

## O teste do slop de produto

Familiaridade aqui costuma ser virtude. O teste é se um usuário fluente na categoria consegue confiar na interface de imediato ou precisa hesitar em cada componente sutilmente torto.

O modo de falha de UI de produto não é ser plana, é ser estranha sem propósito: botões superdecorados, controles de formulário desalinhados, movimento gratuito, fontes de display onde deveriam haver rótulos, affordances inventadas para tarefas padrão. A régua é familiaridade conquistada. A ferramenta deve desaparecer na tarefa.

## Tipografia

- **Uma família costuma ser a certa.** UIs de produto não precisam de par display/corpo. Uma sans bem ajustada carrega títulos, botões, rótulos, corpo e dados. <!-- rule:product-typo-one-family -->
- **Escala fixa em rem, não fluida.** Títulos com `clamp()` não servem bem a UI de produto. Usuários veem em DPI consistente, e um h1 fluido que encolhe numa sidebar fica pior, não melhor. <!-- rule:product-typo-fixed-rem-scale -->
- **Razão de escala mais justa.** 1.125–1.2 entre degraus é o típico. Há mais elementos tipográficos aqui do que em superfícies de marca; contraste exagerado cria ruído. <!-- rule:product-typo-tighter-ratio -->
- **Comprimento de linha ainda vale para prosa** (65–75ch). Dados e UI compacta podem correr mais densos; tabelas com 120ch+ vão bem. <!-- rule:product-typo-line-length -->

## Cor

Produto parte de Restrained. Uma superfície isolada pode merecer Committed (um dashboard onde uma cor de categoria carrega um relatório, um fluxo de onboarding com tela de boas-vindas drenched), mas Restrained é o piso. <!-- rule:product-color-restrained-default -->

- Vocabulário semântico rico em estados: hover, focus, active, disabled, selected, loading, error, warning, success, info. Padronize todos. <!-- rule:product-color-state-vocab -->
- Cor de acento usada só para ações primárias, seleção atual e indicadores de estado, não para decoração. <!-- rule:product-color-accent-only -->
- Uma segunda camada neutra para sidebars, barras de ferramentas e painéis (ligeiramente mais fria ou mais quente que a superfície de conteúdo). <!-- rule:product-color-second-neutral -->

## Layout

- Comportamento responsivo é estrutural (recolher sidebar, tabela responsiva, colunas guiadas por breakpoint), não tipografia fluida. <!-- rule:product-layout-responsive-structural -->

## Componentes

Todo componente interativo tem: default, hover, focus, active, disabled, loading, error. Não entregue com metade disso. <!-- rule:product-components-all-states -->

- Estados skeleton para carregamento, não spinners no meio do conteúdo. <!-- rule:product-components-skeleton-loading -->
- Estados vazios que ensinam a interface, não "nada aqui". <!-- rule:product-components-empty-states -->
- Affordances consistentes por toda a superfície. Mesmo formato de botão. Mesmo vocabulário de controle de formulário. Mesmo estilo de ícone. <!-- rule:product-components-consistent-affordances -->
- Overlays escapam do próprio container. Um dropdown com posição absoluta dentro de um ancestral com `overflow: hidden` ou `overflow: auto` é cortado; use `<dialog>`, a API de popover, `position: fixed` ou um portal. <!-- rule:skill-interaction-dropdown-clipping -->

## Movimento

- Morph é o padrão para mudanças rastreadas de estado/layout (250–450 ms); veja [morph.md](morph.md). <!-- rule:product-motion-quick-transitions -->
- O único freio é função: corte movimento que não mostra origem, destino nem mudança de estado. <!-- rule:product-motion-state-not-decoration -->
- Nada de coreografia decorativa de carregamento de página em chrome estático. <!-- rule:product-motion-no-page-load-sequence -->

## Restrições de produto

- Movimento decorativo que não comunica estado. <!-- rule:product-ban-decorative-motion -->
- Vocabulário de componentes inconsistente entre telas. Se o botão "salvar" parece diferente em dois lugares, um dos dois está errado. <!-- rule:product-ban-inconsistent-components -->
- Fontes de display em rótulos de UI, botões e dados. <!-- rule:product-ban-display-fonts-ui -->
- Reinventar affordances padrão por estilo (scrollbars customizadas, controles de formulário esquisitos, modais fora do padrão). <!-- rule:product-ban-reinvented-affordances -->
- Cor pesada ou acentos em saturação total em estados inativos. <!-- rule:product-ban-heavy-inactive-color -->
- Modal como primeira ideia. Modais costumam ser preguiça. Esgote alternativas inline / progressivas primeiro. <!-- rule:product-ban-modal-first-thought -->

## Permissões de produto

Produto pode se dar a certas liberdades que superfícies de marca não podem.

- Fontes de sistema e padrões sans familiares.
- Padrões clássicos de navegação: barra superior + nav lateral, breadcrumbs, abas, paletas de comando.
- Densidade. Tabelas com muitas linhas, painéis com muitos rótulos, informação densa quando o usuário precisa.
- Consistência acima de surpresa. O mesmo vocabulário visual de tela em tela é virtude; deleite fica guardado para momentos, não páginas.
