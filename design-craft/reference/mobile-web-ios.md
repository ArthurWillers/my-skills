# Mobile Web e PWA no iOS (iPhone / Safari)

Complementa `reference/mobile-web.md` com regras da Apple HIG e particularidades reais de Safari e PWAs standalone no iPhone. Para apps **nativos** (SwiftUI/UIKit), use `reference/ios.md`.

## Safe Area (Dynamic Island, Notch, Home Indicator e cantos)

Ative `viewport-fit=cover` na meta viewport e aplique `env(safe-area-inset-*)` nos **containers estruturais** — **nunca** como padding genérico direto no `<body>` (quebra fundos full-bleed e gera faixa branca/"chin gap" em PWAs standalone).

- **Topo (Dynamic Island / Notch):** em headers fixos/sticky, estenda o fundo até `top: 0` e proteja o conteúdo interno:
  ```css
  .header { padding-top: max(12px, env(safe-area-inset-top)); }
  html { scroll-padding-top: env(safe-area-inset-top); }
  ```
- **Base (Home Indicator ~34px):** em bottom bars, toolbars, sheets e CTAs fixos, estenda o fundo até a borda inferior e empurre os controles para cima:
  ```css
  .bottom-bar { padding-bottom: max(12px, env(safe-area-inset-bottom)); }
  ```
- **Laterais (Landscape + cantos arredondados):** ao girar o iPhone, o Dynamic Island/notch vai para a lateral; proteja containers principais:
  ```css
  .shell {
    padding-left: max(16px, env(safe-area-inset-left));
    padding-right: max(16px, env(safe-area-inset-right));
  }
  ```
- **Cantos arredondados:** telas de iPhone têm raio físico alto nos 4 cantos; combine safe area com margem lateral (`16px` no iPhone padrão, `20px` em telas maiores/iPad) e use cantos concêntricos (`raio interno = raio externo − padding`) em cards/sheets próximos às bordas.

## Armadilhas do Safari e PWA Standalone

- **Manifest sincronizado:** em `display: standalone`, defina `"background_color"` igual ao fundo da tela para evitar flash ou borda branca nas áreas seguras.
- **`100dvh` em PWA standalone:** o WebKit pode oscilar ao abrir o teclado ou rotacionar, cortando a base; em shells fixos de tela cheia, valide com `min-height: calc(100dvh + env(safe-area-inset-bottom))` ou `100svh` com container interno rolável.
- **Auto-zoom em formulários:** qualquer `<input>`, `<select>` ou `<textarea>` com `font-size < 16px` dispara zoom automático no foco e não reverte ao sair.
- **Gesto de voltar pela borda esquerda:** evite carrosséis, sliders ou controles arrastáveis nos primeiros `16–20px` da borda esquerda para não conflitar com o swipe-back do Safari.
- **Feedback de toque:** só remova `-webkit-tap-highlight-color: transparent` se o controle tiver estado `:active` visível e imediato.
