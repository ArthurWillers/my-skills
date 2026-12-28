# Plataforma Android

Para apps Android nativos: Jetpack Compose, Android Views, React Native, Expo, Flutter entregues em hardware Android.

No nativo, o modo de visita restringe o que a expressão pode sobrescrever. O Material Design 3 governa estrutura, navegação e interação em todos os modos; a marca se expressa pelo theming do Material (color roles, escala tipográfica, forma, motion). Um app multiplataforma Material-everywhere que também roda em iPhone ainda deve ao iOS suas garantias de sistema operacional naquele hardware: safe-area insets, Reduce Motion, edge-swipe back.

## O teste de slop do Android

Um usuário fluente de Android confiaria neste app, ou tropeçaria em componentes fora do padrão? O tell mais comum é um app de iOS vestindo a pele do Android: uma navegação apenas inferior copiada do iPhone, uma seta de voltar que ignora o gesto Back do sistema, switches e diálogos com cara de Cupertino. O Material 3 é o livro de regras; siga seus componentes e aplique o tema da marca por meio dele.

## Layout e estrutura

- **Navegação Material, casada com o tamanho.** Navigation bar (inferior, 3–5 destinos) em largura compacta; navigation rail ou drawer em largura expandida. Nunca entregue uma barra inferior de celular intocada num tablet. <!-- rule:android-layout-adaptive-nav -->
- **O Back do sistema sempre funciona.** Honre o gesto predictive Back e o botão Back; nunca prenda o usuário nem sequestre o gesto. <!-- rule:android-layout-system-back -->
- **Edge-to-edge com window insets.** Aplique os insets de status bar, navigation bar, display cutout e IME para que o conteúdo nunca se esconda atrás das barras do sistema ou do teclado. <!-- rule:android-layout-window-insets -->
- **Top app bar para contexto da tela**; combine com um FAB quando a tela tiver uma única ação principal. <!-- rule:android-layout-top-app-bar -->

## Alvos de toque

- **Mínimo de 48×48 dp** para cada alvo de toque, com pelo menos 8 dp entre eles. <!-- rule:android-touch-target-48dp -->

## Tipografia

- **Escala tipográfica Material.** Papéis Display, Headline, Title, Body, Label (large/medium/small em cada). Mapeie textos para papéis; nunca escolha tamanhos manualmente por tela. <!-- rule:android-typo-type-scale -->
- **Roboto é a fonte do sistema**; aplique uma fonte de marca pela escala tipográfica, mantendo corpo, rótulos e controles legíveis e consistentes. <!-- rule:android-typo-system-font -->
- **Unidades sp, nunca px fixo**, para que a tipografia acompanhe a configuração de tamanho de fonte do sistema. <!-- rule:android-typo-scalable-sp -->

## Cor e theming

- **Material color roles** (primary, on-primary, surface, surface-variant, secondary-container, outline, error). Tokens de papel resolvem claro/escuro e variantes de contraste automaticamente; hex cru quebra isso. <!-- rule:android-color-role-tokens -->
- **Dynamic Color (Material You)** onde couber: derive o esquema do papel de parede do usuário no Android 12+, com um fallback estático. <!-- rule:android-color-dynamic-color -->
- **Tema escuro é um esquema de primeira classe.** Projete e teste; nunca faça uma inversão rápida. <!-- rule:android-color-dark-theme -->
- **Elevação tonal.** Comunique elevação pelos níveis tonais padrão de superfície (mais sombra onde apropriado); nada de sombras projetadas arbitrárias. <!-- rule:android-color-tonal-elevation -->

## Componentes e motion

- **Componentes Material.** Botões (filled / tonal / outlined / text), FAB, switches, chips, snackbars, bottom sheets, Material dialogs, navigation bar/rail/drawer. Nunca porte controles de iOS nem invente equivalentes. <!-- rule:android-components-material -->
- **Um FAB, uma ação principal.** Nunca empilhe FABs nem gaste um numa tarefa secundária. <!-- rule:android-components-single-fab -->
- **Snackbars para feedback transitório** (com ação quando útil, nunca toast para isso); diálogos apenas para decisões que precisam interromper. <!-- rule:android-components-snackbar -->
- **Padrões de motion do Material.** Container transform, shared-axis, fade-through, com easing e durações padrão; honre a configuração Remove animations do sistema com crossfade ou corte instantâneo. <!-- rule:android-motion-material-and-reduce -->

## Verificando o build

- **Capturas de tela vêm do emulador ou de um dispositivo conectado, nunca de um navegador.** Compile e instale, depois capture com `adb exec-out screencap -p > <path>` (escolha um dispositivo com `adb -s <serial>` quando houver vários conectados). Capture todas as classes de dispositivo em que o app roda — pelo menos um celular e, quando tablets forem alvo, um tablet — e grave os arquivos onde o fluxo de revisão espera. <!-- rule:android-verify-emulator-capture -->
- **Tema escuro e escala de fonte entram na verificação.** `adb shell cmd uimode night yes` ativa o tema escuro; `adb shell settings put system font_scale 1.3` (leia ambas as configurações antes com `adb shell cmd uimode night` e `adb shell settings get system font_scale`, e restaure depois) pega rótulos cortados que um layout fixo esconde; com vários alvos conectados, o `-s <serial>` da captura vai nesses comandos também. <!-- rule:android-verify-theme-and-scale -->
- **Emuladores dão amplitude; gestos, taxas de atualização e performance exigem hardware.** Diga qual deles gerou a evidência. <!-- rule:android-verify-hardware-honesty -->
