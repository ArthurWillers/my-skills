# Mobile Web e PWA

Base comum para sites mobile e PWAs (iOS e Android). Carregue junto `reference/mobile-web-ios.md` (iPhone/Safari/PWA) e/ou `reference/mobile-web-android.md` (Android/Chrome/One UI) conforme o alvo.

## Espaçamento compacto (base 4/8px)

No mobile, **paddings e margens são sempre menores que no desktop** para aproveitar a largura estreita sem sufocar o conteúdo:

| Papel | Valor típico | Uso |
|---|---|---|
| **Micro** | `4–8px` | Ícone + rótulo, título + subtítulo |
| **Entre cards / itens** | `10–12px` | Gap vertical entre cards ou blocos irmãos (ex.: `11–12px`) |
| **Interno de card** | `12–16px` | Padding interno sem aninhar containers extras |
| **Margem lateral da tela** | `16px` | Padrão iPhone (HIG) e Android Compact (Material 3); `20px` só em telas maiores |
| **Entre seções** | `24–32px` | Quebra clara entre grupos distintos |

- **Evite padding empilhado:** não some padding de página + wrapper + card no mesmo eixo horizontal.
- **Full-bleed quando fizer sentido:** listas, divisores e mídia podem ir de borda a borda mantendo o texto interno em `16px`.

## Toque e ergonomia

- **Alvos mínimos:** `44×44px` (iOS) / `48×48px` (Android) com `≥8px` entre alvos adjacentes; use `48px` como piso universal quando o espaço permitir.
- **Zona do polegar:** ações frequentes e navegação principal ficam na metade inferior (bottom bar, bottom sheet, CTAs acessíveis com uma mão).
- **Resposta imediata:** aplique `touch-action: manipulation` em botões/links/controles para eliminar o atraso de double-tap sem desativar zoom.
- **Sem dependência de hover:** trate `:hover` apenas como melhoria dentro de `@media (hover: hover)`.

## Tipografia e formulários

- **Inputs sempre `≥16px`:** impede auto-zoom indesejado do Safari no foco (nunca use `maximum-scale=1` ou `user-scalable=no`).
- **Leitura:** corpo em `16px` (`14px` para metadados; evite texto funcional abaixo de `12px`).

## Viewport, rolagem e barra do sistema

- **Viewport meta padrão:**
  ```html
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  ```
- **Altura dinâmica:** prefira `100dvh` ou `100svh` a `100vh` para não cortar conteúdo sob a barra de endereço retrátil (ver ressalva de PWA iOS em `reference/mobile-web-ios.md`).
- **Overscroll:** use `overscroll-behavior: contain` em modais, drawers e sheets para não acionar pull-to-refresh nem bounce na página atrás.
- **Cor da barra do sistema:** declare `<meta name="theme-color" content="..." media="(prefers-color-scheme: light|dark)">` alinhado ao topo da tela.
- **Fluidez no hardware mobile:** celulares têm CPU/GPU e rede mais limitados — evite `backdrop-filter: blur()`, filtros e sombras pesadas em listas roláveis, use imagens responsivas com `loading="lazy"` abaixo da dobra e dê feedback visual imediato (≤100ms) a cada toque.
