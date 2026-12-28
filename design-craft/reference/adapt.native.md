> **Contexto adicional necessário**: plataformas/dispositivos de destino e contextos de uso.

Adapte um design **nativo** existente (`ios` / `android` / `adaptive`) para um contexto diferente: outra classe de dispositivo, orientação, plataforma ou origem. A armadilha é tratar adaptação como escalonamento. O trabalho é repensar a experiência para o novo contexto, dentro das convenções de plataforma de [ios.md](ios.md) / [android.md](android.md); leia a referência da plataforma de destino antes de planejar se o Setup ainda não tiver feito isso.

## Avalie o desafio de adaptação

1. **Contexto de origem**: para que foi projetado e quais premissas assumiu? (Só celular? Só retrato? Idiomas de uma única plataforma? Um site?)
2. **Contexto de destino**: qual classe de dispositivo (celular, tablet, dobrável), orientação, plataforma e postura de uso (uma mão em movimento vs duas mãos em repouso)?
3. **O que quebra**: navegação que não cabe no destino, layouts que esticam em vez de se reestruturar, gestos ou controles que não existem lá?

## Estratégias de adaptação

### Celular → Tablet (iPad / telas grandes)

- **Reestruture, não estique.** Uma UI de celular ampliada num tablet é o modo de falha clássico. Use size classes (iOS) / window size classes (Android) para trocar a estrutura.
- **A navegação muda de forma**: a tab bar permanece ou vira uma sidebar no iPad; a navigation bar do Android vira rail ou drawer em larguras expandidas.
- **Aproveite a largura**: split view / mestre-detalhe (lista + detalhe lado a lado), grids multicoluna, popovers onde celulares usavam sheets.
- **Multitarefa é um tamanho, não um caso extremo**: Split View no iPad e multi-window no Android podem entregar uma janela com largura de celular num tablet; layout guiado por size classes resolve os dois de graça.

### Orientação e dobráveis

- A orientação paisagem reestrutura (painéis lado a lado, controles reposicionados); nunca corte nem coloque barras pretas (letterbox). Trave a orientação apenas quando a tarefa realmente exigir.
- Dobráveis (Android): reaja à postura e à dobradiça via window size classes; teste dobrado, desdobrado e em modo tabletop.

### Plataforma → plataforma (iOS ↔ Android)

Traduza os idiomas da plataforma; nunca transplante:

| iOS | Android |
|---|---|
| Tab bar | Navigation bar / rail / drawer |
| Edge-swipe back, back chevron | Gesto Predictive Back / botão |
| Switch, segmented control, system pickers | Material switch, chips, Material pickers |
| Action sheet | Bottom sheet / Material dialog |
| SF Symbols, SF Pro, Dynamic Type | Material Symbols, Roboto, escala sp |
| Cores semânticas do sistema, materiais | Material color roles, elevação tonal |
| Transições de push/sheet do sistema | Container transform, shared-axis, fade-through |

Reconstrua a navegação e os controles no vocabulário do destino; leve a camada expressiva da marca (intenção da paleta, acento tipográfico, personalidade de motion) pelo sistema de theming do destino.

### Web → nativo (portando um site ou web app)

Reconstrua nos moldes nativos, não apenas faça reflow. Troque a navegação web pelo modelo da plataforma, controles em formato HTML por controles da plataforma, affordances de hover por affordances touch-first, e tipografia em px por Dynamic Type / sp. Depois passe o resultado pela referência completa da plataforma; o teste de slop de lá é a barra de aceitação.

## Implemente e verifique

- Controle a estrutura por **size classes / window size classes**, nunca por checagens de modelo de dispositivo.
- Respeite safe areas e window insets em cada nova configuração (notch, dobradiça, barra de status, teclado).
- Teste em simuladores para amplitude, e em hardware real para a verdade: pelo menos um celular e um tablet por plataforma entregue, nas duas orientações, com tela dividida onde houver suporte.

Quando a adaptação parecer nativa em cada contexto, passe para `/design-craft polish` para a passada final.

**Evite**:
- Entregar um layout de celular esticado num tablet
- Portar controles ou navegação de uma plataforma para outra
- Ocultar funcionalidades essenciais em dispositivos menores (se importa, faça funcionar)
- Travar orientação para fugir de um bug de layout
- Confiar apenas em simuladores (postura, gestos e performance exigem hardware)
