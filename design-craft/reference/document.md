Gere um `DESIGN.md` na raiz capturando o design system visual atual para que os agentes permaneçam fiéis à marca.

`DESIGN.md` segue a [especificação oficial do formato DESIGN.md](https://raw.githubusercontent.com/google-labs-code/design.md/main/docs/spec.md): frontmatter YAML opcional carregando tokens legíveis por máquina, seguido de até oito seções markdown em ordem canônica: `## Overview`, `## Colors`, `## Typography`, `## Layout`, `## Elevation & Depth`, `## Shapes`, `## Components` e `## Do's and Don'ts`. **Os tokens no frontmatter são normativos; a prosa explica como e onde aplicá-los.** Omita seções irrelevantes em vez de inventar regras, mantenha os nomes exatos dos headings para o tooling e preserve seções desconhecidas enquanto coloca novas orientações nas seções canônicas.

## O frontmatter: schema de tokens

Mantenha o frontmatter YAML enxuto para que cada entrada corresponda a um token que o projeto realmente usa:

```yaml
---
name: <project title>
description: <one-line tagline>
colors:
  primary: "#b8422e"
  neutral-bg: "#faf7f2"
typography:
  display:
    fontFamily: "Cormorant Garamond, Georgia, serif"
    fontSize: "4.5rem"
    fontWeight: 300
    lineHeight: 1
    letterSpacing: "0em"
rounded:
  sm: "4px"
  md: "8px"
spacing:
  sm: "8px"
  md: "16px"
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.neutral-bg}"
    rounded: "{rounded.sm}"
    padding: "16px 48px"
  button-primary-hover:
    backgroundColor: "{colors.primary-deep}"
---
```

Regras do frontmatter:
- **Grupos de tokens de topo permitidos:** apenas `colors`, `typography`, `rounded`, `spacing` e `components` (nada de `motion:`, `breakpoints:` ou `shadows:` no topo; isso vai em `extensions` do sidecar).
- **Referências de tokens:** componentes podem referenciar primitivos com `{path.to.token}` (como `{colors.primary}` ou `{rounded.md}`); primitivos não podem referenciar uns aos outros.
- **Cores:** use slugs descritivos (`oxblood-deep`, não `blue-800`). Hex é portável, mas mantenha um valor vigente em `rgb()`, `hsl()`, `oklch()` ou wide-gamut quando ele for a fonte canônica do projeto, e nunca contradiga os valores do frontmatter na prosa.
- **Tipografia:** inclua apenas props reais por papel (`fontFamily`, `fontSize`, `fontWeight`, `lineHeight`, `letterSpacing`, `fontFeature`, `fontVariation`).
- **Sub-tokens de componentes:** limitados a 8 props (`backgroundColor`, `textColor`, `typography`, `rounded`, `padding`, `size`, `height`, `width`), com chaves irmãs para variantes (`button-primary`, `button-primary-hover`). Coloque sombras, motion, focus rings e `backdrop-filter` no sidecar.
- **Chaves de escala abertas:** mantenha os nomes de escala já existentes no projeto em vez de renomear para padrões do Material, e omita grupos vazios.

## Quando executar

Execute quando `new-work` encontrar um sistema vigente não documentado, quando o primeiro build de um novo world terminar, quando `DESIGN.md` tiver sofrido drift ou antes de um redesign grande.

Se `DESIGN.md` já existir, **não sobrescreva silenciosamente**. Mostre o arquivo atual ao usuário primeiro. Pergunte direto ao usuário antes de supor. Ofereça atualizar (refresh), sobrescrever ou mesclar (merge). A única exceção é o primeiro build em um world inicializado com seed, que atualiza automaticamente sem perguntar.

Um `DESIGN.md` inicializado com seed por `scripts/design-craft world` traz `world: "<id>"` no frontmatter e `seededFrom` no sidecar. Preserve ambos intactos em refreshes, sobrescritas e merges; só remova quando um redesign explícito substituir esse world (a rolagem de direção passou `--replace-world`). Elas são as únicas chaves de proveniência mantidas fora dos schemas abaixo.

## Dois caminhos

- **Modo Scan (padrão):** extrai tokens, componentes e estilos computados do código existente e depois confirma a linguagem qualitativa.
- **Modo Seed:** para projetos pré-implementação; garante que `PRODUCT.md` existe, roda o workshop de visual-world do `new-work` e grava um seed direcional até existir código.

Faça o scan primeiro (Passo 1). Só ofereça o modo Seed se não houver tokens, componentes nem site renderizado; nunca troque silenciosamente. `/design-craft document --seed` não autoriza substituir código vigente coerente: ofereça o modo Scan ou encaminhe um redesign explícito via `new-work`.

## Modo Scan

### Passo 1: Encontre os assets de design

Busque em ordem de prioridade: (1) custom properties CSS (`--color-`, `--font-`, `--spacing-`, `--radius-`, `--shadow-`, `--ease-`, `--duration-`) com arquivo e valor; (2) `theme.extend` em `tailwind.config.{js,ts,mjs}`; (3) temas CSS-in-JS (`theme.ts`, `tokens.ts`); (4) arquivos de tokens (`tokens.json`, `design-tokens.json`, Style Dictionary, formato W3C); (5) arquivos principais da biblioteca de componentes (botões, cards, inputs, nav, dialogs); (6) folha de estilos global na raiz; (7) estilos computados ao vivo via ferramentas de browser quando disponíveis, para pegar valores que os tokens não cobrem.

### Passo 2: Extraia os tokens e monte o rascunho do frontmatter

Rascunhe o frontmatter YAML e os fatos das seções a partir dos tokens encontrados:
- **Colors:** agrupe por papel (Primary, Secondary, Tertiary, Neutral); omita Secondary e Tertiary se houver apenas um accent.
- **Typography:** mapeie tamanhos e pesos observados para os papéis display, headline, title, body e label, com famílias e razão de escala.
- **Elevation, layout, shapes e components:** catalogue sombras (ou declare explicitamente se for flat com camadas tonais), grid, breakpoints, ritmo de espaçamento, raios de borda, bordas e anatomia de componentes recorrentes (forma, cor, padding e estados). Pare nos tokens realmente reutilizados e componentes reais; nunca invente tokens sem uso nem componentes inexistentes.

### Passo 3: Peça ao usuário a linguagem qualitativa

Pergunte o que não dá para auto-extrair em no máximo duas rodadas estruturadas de até três perguntas cada (respeitando limites menores do harness), aguardando entre rodadas:
- **Creative North Star:** uma metáfora nomeada (como "The Editorial Sanctuary" ou "The Lab Notebook") com 2 a 3 opções que honrem `PRODUCT.md`.
- **Voz do Overview:** adjetivos de atmosfera, 2 a 3 frases de filosofia estética e anti-referências visuais confirmadas.
- **Caráter das cores:** nomes descritivos para as cores principais (sugerindo 2 a 3 opções por cor).
- **Filosofia de elevação e componentes:** flat, layered ou lifted (sombras ambientes versus estruturais) e a sensação dos componentes em uma frase.

Traga linhas de `PRODUCT.md` apenas quando forem restrições visuais duráveis; mantenha estratégia no nível de página nos briefs de superfície.

### Passo 4: Escreva o DESIGN.md

Comece com o frontmatter YAML rascunhado e depois escreva o corpo em markdown usando exatamente os headings canônicos:

```markdown
# Design System: [Project Title]

## Overview
**Creative North Star: "[Named metaphor]"**
[2-3 paragraphs from the North Star outward, confirmed visual rejections only, ending with a short **Key Characteristics:** bullet list.]

## Colors
[One-sentence palette character.]
### Primary / Secondary (optional) / Tertiary (optional) / Neutral
- **[Descriptive Name]** (#HEX or oklch): [Specific usage context and role.]
### Named Rules (optional)
**The [Rule Name] Rule.** [Memorable visual doctrine, aiming for 1 to 3 per section.]

## Typography
**Display / Body / Label-Mono Fonts:** [Family and fallback], plus 1 to 2 sentences on character.
### Hierarchy
- **Display / Headline / Title / Body / Label** (weight, size, line-height, tracking or measure): [Purpose.]

## Layout
[Grid, container behavior, density, breakpoints, and spacing rhythm with observed values only.]

## Elevation & Depth
[Shadows, tonal layering, or explicit "no shadows", plus **Shadow Vocabulary** (`box-shadow` value and usage) and optional Named Rules.]

## Shapes
[Corner radius strategy, borders, clipping, and recurring form language.]

## Components
Lead each existing component (Buttons, Chips, Cards, Inputs, Navigation, and any Signature Component) with a character line, then shape, color roles, padding, and hover, focus, active, error, and disabled states.

## Do's and Don'ts
Grounded in the incumbent system or confirmed user choices (never task-local rules), under `### Do:` and `### Don't:`, leading each bullet with **Do** or **Don't** and exact established values.
```

### Passo 4b: Escreva o sidecar `.impeccable/design.json` (apenas extensões)

O sidecar estende o frontmatter com aquilo que o schema do Stitch não suporta: rampas tonais, tokens de sombra, motion e breakpoints, snippets autocontidos de HTML e CSS de componentes para renderização em shadow DOM e narrativa literal. Regenere sempre que regenerar `DESIGN.md` (ou atualize só o sidecar quando o usuário pedir refresh apenas do sidecar).

Depois de escrever ou revisar `.impeccable/design.json` contra o `DESIGN.md` final, grave o fingerprint do conteúdo:

```bash
scripts/design-craft design-sidecar stamp
```

Passe o mesmo `--target <path>` usado para o contexto ao documentar um workspace específico. Essa etapa da engine grava `designMdFingerprint` (SHA-256 de `DESIGN.md` com CRLF normalizado para LF); não calcule nem invente o digest manualmente, rode após a última edição em `DESIGN.md` e nunca rode apenas para dispensar um aviso de desatualização sem revisar o sidecar. O modo Seed pula tanto `.impeccable/design.json` quanto este comando.

```json
{
  "schemaVersion": 2,
  "generatedAt": "ISO-8601 string",
  "title": "Design System: [Project Title]",
  "extensions": {
    "colorMeta": {
      "primary": { "role": "primary", "displayName": "Editorial Magenta", "canonical": "oklch(60% 0.25 350)", "tonalRamp": ["...", "..."] }
    },
    "typographyMeta": {
      "display": { "displayName": "Display", "purpose": "Hero headlines only." }
    },
    "shadows": [{ "name": "ambient-low", "value": "0 4px 24px rgba(0,0,0,0.12)", "purpose": "..." }],
    "motion": [{ "name": "ease-standard", "value": "cubic-bezier(0.4, 0, 0.2, 1)", "purpose": "..." }],
    "breakpoints": [{ "name": "sm", "value": "640px" }]
  },
  "components": [
    {
      "name": "Primary Button",
      "kind": "button | input | nav | chip | card | custom",
      "refersTo": "button-primary",
      "description": "One-line what and when.",
      "html": "<button class=\"ds-btn-primary\">SAVE CHANGES</button>",
      "css": ".ds-btn-primary { background: #191c1d; color: #fff; padding: 16px 48px; border: none; transition: background 0.2s; } .ds-btn-primary:hover { background: oklch(60% 0.25 350); }"
    }
  ],
  "narrative": {
    "northStar": "The Editorial Sanctuary",
    "overview": "Overview philosophy paragraphs verbatim.",
    "keyCharacteristics": ["..."],
    "rules": [{ "name": "The One Voice Rule", "body": "...", "section": "colors|typography|elevation" }],
    "dos": ["Do use ..."],
    "donts": ["Don't use ..."]
  }
}
```

Regras do sidecar:
- **Chaves de metadados:** indexe `colorMeta` e `typographyMeta` exatamente pelo mesmo nome de token nos grupos `colors` e `typography` do frontmatter.
- **Snippets de componentes (5 a 10 componentes principais):** inclua primitivos canônicos (cada variante de botão separadamente, inputs, navegação, chips, cards) mais componentes assinatura marcantes; pule wrappers puros de layout. Se ainda não existir biblioteca de componentes, sintetize primitivos canônicos a partir dos tokens para o painel renderizar algo no dia zero.
- **Autocontenção em Shadow DOM:** expanda todos os utilitários Tailwind para CSS literal, use `var(--token)` quando exposto em `:root` (caso contrário resolva temas JS para valores literais), incorpore ícones inline como paths SVG (nunca pacotes de ícones nem `<img>`), inclua estados `:hover`, `:focus-visible` e `:active`, omita resets universais e prefixe toda classe com `ds-`.
- **Rampas tonais:** dê a cada cor uma `tonalRamp` de 8 passos, do escuro (~15% de luminosidade) ao claro (~95%), usando escalas já existentes no projeto ou síntese OKLCH com croma reduzido nas pontas.
- **Narrativa literal:** copie `northStar`, `overview`, `keyCharacteristics`, cada `**The [Name] Rule.**` (etiquetada por `section`), `dos` e `donts` diretamente do `DESIGN.md` sem reescrever.

### Passo 5: Confirme e refine

Mostre o `DESIGN.md` completo, destaque os nomes criativos e as regras, avise que `.impeccable/design.json` foi gravado para renderização ao vivo no painel e ofereça refinar qualquer seção. A sua própria escrita já é a fonte mais recente desta sessão.

## Modo Seed

Para projetos ainda sem sistema visual, produza um esqueleto direcional escolhido pelo usuário em vez de fabricar tokens.

1. Garanta que `PRODUCT.md` existe (complete [init.md](init.md) primeiro se estiver ausente). Carregue [new-work.md](new-work.md), use a primeira superfície nomeada pelo usuário (ou pergunte o que ele quer construir primeiro) e execute **Create or replace the visual world** e **Commit the world** (não pergunte de novo se `new-work` já concluiu o workshop nesta sessão; usuários simulados estruturados recebem a mesma escolha). Pare antes da implementação.
2. Escreva frontmatter mínimo (apenas `name` e `description`; pule `.impeccable/design.json`) e abra o corpo com:
   `<!-- SEED: established with the user before implementation; re-run /design-craft document once there's code to capture the actual tokens and components. -->`
3. Use as seções canônicas: coloque a tese do visual world, caráter material, postura de imagens e gramática de motion em `## Overview` (mantenha a composição da primeira superfície no brief de superfície dela); marque cores e fontes não resolvidas como `[to be resolved during implementation]`; registre `## Layout`, `## Elevation & Depth` e `## Shapes` como invariantes direcionais; omita `## Components`; registre guardrails duráveis confirmados em `## Do's and Don'ts`.
4. Mostre o `DESIGN.md` seed, avise que é um seed e recomende rodar `/design-craft document` novamente assim que houver código.

## Diretrizes de estilo

- Comece com linguagem descritiva e coloque valores técnicos exatos entre parênteses ("Cantos suavemente curvados (8px de raio)" em vez de nomes crus de classe como `rounded-lg`), explicando onde e por que cada token é usado.
- Use **Named Rules** (`**The [Name] Rule.**`) para doutrinas visuais memoráveis, linguagem firme para invariantes reais, linguagem mais suave para escolhas provisórias e testes de auditoria fundamentados em uma frase quando houver evidência sólida.
- Nunca duplique conteúdo de `PRODUCT.md` nem redefina na prosa valores de tokens que já estão no frontmatter.
