# Plataforma iOS

Para apps nativos iOS / iPadOS: SwiftUI, UIKit, React Native, Expo, Flutter publicados para hardware Apple.

No nativo, o modo do visitante restringe o que a expressão visual pode sobrescrever. A conformidade com a HIG governa estrutura, navegação e interação em todo modo; a marca se expressa na camada que a plataforma deixa aberta (tint, tipografia, motion, conteúdo).

## O teste de slop do iOS

Um usuário fluente de iPhone confiaria neste app, ou hesitaria diante de controles fora do padrão? O tell é "portado de um site": barras de navegação reinventadas, gestos de voltar customizados, botões com cara de web, affordances dependentes de hover. Use os componentes da plataforma por padrão; saia deles apenas por um motivo pelo qual o usuário agradeceria.

## Layout e estrutura

- **Safe area.** Monte o layout dentro dos insets de safe area. Nenhum controle sob o notch, Dynamic Island, indicador de início ou cantos arredondados. <!-- rule:ios-layout-safe-area -->
- **Navegação do sistema.** Tab bar para 2–5 seções de primeiro nível (seções, nunca ações), navigation stack para hierarquia, sheet para tarefas autocontidas. Sem navegação global customizada, sem misturar metáforas. <!-- rule:ios-layout-standard-navigation -->
- **Edge-swipe back permanece ativo.** O gesto de voltar pela borda esquerda é memória muscular; nunca o desative nem o sobreponha. <!-- rule:ios-layout-edge-swipe-back -->
- **Large titles** nas telas de primeiro nível, colapsando para inline ao rolar. Telas de detalhe profundas permanecem inline. <!-- rule:ios-layout-large-titles -->

## Alvos de toque

- **Mínimo de 44×44 pt** para todo controle clicável, com respiro entre alvos adjacentes. <!-- rule:ios-touch-target-44pt -->

## Tipografia

- **Dynamic Type.** Use os estilos de texto do sistema (de Large Title até Caption) para que o texto acompanhe o tamanho de leitura do usuário. Sem tamanhos em pt fixos no código. <!-- rule:ios-typo-dynamic-type -->
- **San Francisco carrega a UI.** Corpo, rótulos e controles ficam em SF Pro / SF Compact; uma fonte da marca pode aparecer em momentos de display. <!-- rule:ios-typo-system-font -->
- **Piso de 11 pt**; Body tem 17 pt. <!-- rule:ios-typo-minimum-size -->

## Cor e materiais

- **Cores semânticas do sistema** (label, secondaryLabel, systemBackground, separator, tint). Elas se adaptam automaticamente ao Dark Mode e ao contraste aumentado; hex puro quebra nesses modos. <!-- rule:ios-color-semantic-system -->
- **Dark Mode é aparência de primeira classe.** Projete e teste ambos. <!-- rule:ios-color-dark-mode -->
- **Uma cor de tint** conduz elementos interativos; decoração não é papel dela. <!-- rule:ios-color-single-tint -->
- **Materiais do sistema** para blur e translucidez atrás de barras e sheets; nada de glassmorphism feito na mão. <!-- rule:ios-color-system-materials -->

## Componentes e controles

- **Controles da plataforma.** Switch, segmented control, stepper, pickers do sistema, action sheets, alerts, menus de contexto, swipe actions. Reinventar isso para dar personalidade é o slop nativo mais comum. <!-- rule:ios-components-native-controls -->
- **SF Symbols** para iconografia: alinhados à linha de base, cientes do Dynamic Type, com variantes de peso e escala. Não misture com pacote de ícones web. <!-- rule:ios-components-sf-symbols -->
- **Modalidade deliberada.** Sheet para subtarefa focada e dispensável, full-screen cover para imersão. Cancel/Done claros; respeite swipe-to-dismiss a menos que perda de dados exija proteção. <!-- rule:ios-components-modality -->
- **Listas agrupadas/inset** para conteúdo no formato de configurações; sem pilhas de cards sob medida. <!-- rule:ios-components-grouped-lists -->

## Motion

- **Transições do sistema.** Push desliza, sheets sobem, dismiss inverte a entrada. Transições customizadas que brigam com o modelo de navegação desorientam. <!-- rule:ios-motion-system-transitions -->
- **Respeite Reduce Motion.** Crossfade em vez de parallax e deslizamentos amplos. <!-- rule:ios-motion-reduce-motion -->

## Verificando o build

- **Screenshots vêm do Simulator, nunca de um navegador.** Compile e execute, depois capture com `xcrun simctl io booted screenshot <path>` (com vários rodando, troque `booted` pelo UDID do alvo obtido em `xcrun simctl list devices booted`; nomes de exibição podem colidir, o UDID nunca colide). Capture cada classe de dispositivo para a qual o app é publicado, ao menos um iPhone e, quando iPad for alvo, um iPad, e salve os arquivos onde o fluxo de revisão espera. <!-- rule:ios-verify-simulator-capture -->
- **Dark Mode e Dynamic Type entram na checagem.** `xcrun simctl ui booted appearance dark` alterna a aparência, reutilizando o UDID da captura quando vários estiverem iniciados; uma checagem em tamanho grande de Dynamic Type pega truncamentos que um layout fixo esconde. <!-- rule:ios-verify-appearance-and-type -->
- **Simuladores dão amplitude; postura, gestos e performance exigem hardware.** Diga qual deles produziu a evidência. <!-- rule:ios-verify-hardware-honesty -->
