# Mobile Web e PWA no Android (Chrome / Samsung One UI)

Complementa `reference/mobile-web.md` com regras do Material Design 3 e particularidades de Chrome Android (edge-to-edge), Samsung One UI, Pixel e Xiaomi. Para apps **nativos** (Compose/Views), use `reference/android.md`.

## Edge-to-Edge, Cutouts e Barras do Sistema

No Android 15+, o Chrome desenha páginas em **edge-to-edge** atrás da barra de navegação por gestos e do recorte da câmera (*punch-hole* / *display cutout*) quando `viewport-fit=cover` está ativo.

- **Topo (punch-hole central ou lateral):** proteja headers fixos com `padding-top: max(12px, env(safe-area-inset-top))` — aparelhos Samsung, Pixel e Xiaomi variam a altura e posição da câmera frontal.
- **Base (barra de gestos ou 3 botões):** nunca ancore botões ou bottom bars rente a `bottom: 0` sem `padding-bottom: max(12px, env(safe-area-inset-bottom))`. Muitos usuários Samsung/Xiaomi ainda usam a barra clássica de 3 botões, que ocupa área fixa na base.
- **Laterais (landscape e telas curvas):** em paisagem, aplique `padding-left: max(16px, env(safe-area-inset-left))` e `padding-right: max(16px, env(safe-area-inset-right))` para evitar o cutout lateral e toques acidentais em bordas curvas (*waterfall*).

## Padrões Material 3 e Ergonomia Android

- **Margens por largura:** `16px` em telas *Compact* (`< 600px`), subindo para `24px` em tablets e dobráveis abertos (*Medium/Expanded* `≥ 600px`).
- **Alvos de toque:** mínimo **`48×48px`** com `≥8px` entre alvos adjacentes.
- **Predictive Back nas duas bordas:** diferente do iOS, o gesto de voltar do Android funciona tanto na borda **esquerda quanto na direita**; não cole controles arrastáveis ou ações críticas nas extremidades laterais.
- **Telas altas (One UI / 6.5–6.9"):** priorize navegação e ações principais na metade inferior e evite headers fixos altos que roubem área de leitura.

## Teclado Virtual e Barra de Endereço

- **Teclado:** adicione `interactive-widget=resizes-content` à meta viewport quando barras ou inputs fixos precisarem subir com o teclado no Chrome Android (o Safari ignora sem quebrar):
  ```html
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content">
  ```
- **Barra de endereço retrátil:** use `100dvh` em layouts full-height para acompanhar a barra dinâmica do Chrome e do Samsung Internet sem salto de corte.
