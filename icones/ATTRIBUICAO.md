# Atribuição

Skill montada por fusão de fontes abertas, reescrita em pt-BR e
adaptada às regras da casa (bulk padrão, saída Blade). Texto longo
verbatim em inglês não foi copiado; números, tabelas e processo
foram traduzidos e adaptados.

## Fontes MIT

- **sergiobanhos/generate-icons** — MIT, © 2026 Sergio Banhos.
  Processo completo (scan do design system → folha de estilo →
  amostra aprovada → conjunto), formato de fonte `icons.json` +
  `icon-style.json`, e os scripts `scan_design_system.py`,
  `inventory.py`, `iconlib.py`, `validate.py`, adaptados com
  atribuição no cabeçalho. O `build.py` desta skill é próprio,
  escrito sobre o `iconlib.py`, mirando Blade/sprite em vez de
  React/Vue.
- **Jaksenc/icon-design** — MIT, © 2026 Jaksen.
  Casar com conjunto existente, passagem visual ao lado de texto em
  tamanho real claro/escuro, squint pra peso ótico, tabela
  sintoma→correção, e o script `icon_tool.py` (audit/gallery),
  adaptado com atribuição no cabeçalho.
- **Paldom/icon-designer-skills** — MIT, © 2026 Paldom.
  Ícone de app: conceito que nomeia uma coisa, teste de massa,
  distintividade contra clichê e glifo de UI, crítica por render
  até 16px, export favicon/lojas. Scripts `export_app_icon.py` e
  `render_icon.py` adaptados com atribuição no cabeçalho.

## Fonte NÃO MIT — só ideias gerais

- **kubai087/kubai-icons** — licença source-available própria,
  **não é MIT** e proíbe biblioteca de ícones concorrente.
  Nenhum texto, regra detalhada ou engine dele foi copiado.
  Aproveitadas apenas ideias gerais e genéricas, que não são
  protegíveis por si: dois tons sólidos em grade pequena, animação
  de hover que age o objeto e autocheck por screenshot/render.
  Não usar o repositório dele como fonte de desenho nem de código.

## Descartado

- Estilos iniciais outline/pixel/hand-drawn/soft-3d do
  generate-icons: fora do gosto da casa (bulk/duotone padrão).
- Saídas React/Vue/Svelte/React Native do build original: stack do
  Arthur é Laravel/Blade; SVG puro cobre o resto.
- Casa visual fixa do Paldom (fundo cinza escuro obrigatório,
  squircle Apple): virou orientação, não regra — a paleta vem do
  projeto.
- Engine e biblioteca de ícones do kubai: licença proíbe.
