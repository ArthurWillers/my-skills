> **Contexto adicional necessário**: plataformas/dispositivos de destino e contextos de uso.

Adapte um design existente para um contexto diferente: outro tamanho de tela, dispositivo, plataforma ou caso de uso. A armadilha é tratar adaptação como escalonamento. O trabalho é repensar a experiência para o novo contexto.

**Apenas web** (mobile web incluso). Plataformas nativas (`ios` / `android` / `adaptive`) seguem [adapt.native.md](adapt.native.md); se o projeto for nativo, mude para ele agora.

---

## Avalie o desafio de adaptação

Entenda o que precisa de adaptação e por quê:

1. **Identifique o contexto de origem**:
   - Para que foi projetado originalmente? (Web desktop? App mobile?)
   - Quais premissas foram assumidas? (Tela grande? Mouse? Conexão rápida?)
   - O que funciona bem no contexto atual?

2. **Entenda o contexto de destino**:
   - **Dispositivo**: Mobile, tablet, desktop, TV, relógio, impressão?
   - **Método de entrada**: Toque, mouse, teclado, voz, gamepad?
   - **Restrições de tela**: Tamanho, resolução, orientação?
   - **Conexão**: Wi-Fi rápido, 3G lento, offline?
   - **Contexto de uso**: Em movimento vs na mesa, olhada rápida vs leitura focada?
   - **Expectativas do usuário**: O que os usuários esperam nessa plataforma?

3. **Identifique os desafios de adaptação**:
   - O que não cabe? (Conteúdo, navegação, funcionalidades)
   - O que não funciona? (Estados de hover no toque, alvos de toque minúsculos)
   - O que é inadequado? (Padrões de desktop no mobile, padrões de mobile no desktop)

Adaptação é repensar a experiência para o novo contexto, não escalar pixels.

## Planeje a estratégia de adaptação

Crie uma estratégia adequada ao contexto:

### Adaptação para mobile (Desktop → Mobile)

**Estratégia de layout**:
- Coluna única em vez de múltiplas colunas
- Empilhamento vertical em vez de lado a lado
- Componentes em largura total em vez de larguras fixas
- Navegação inferior em vez de navegação superior/lateral

**Estratégia de interação**:
- Alvos de toque de no mínimo 44x44px (sem depender de hover)
- Gestos de deslizar (swipe) onde fizer sentido (listas, carrosséis)
- Bottom sheets em vez de dropdowns
- Design pensado para o polegar (controles ao alcance do polegar)
- Áreas de toque maiores com mais espaçamento

**Estratégia de conteúdo**:
- Divulgação progressiva (não mostre tudo de uma vez)
- Priorize o conteúdo principal (conteúdo secundário em abas/acordeões)
- Texto mais curto (mais conciso)
- Texto maior (16px no mínimo)

**Estratégia de navegação**:
- Menu hambúrguer ou navegação inferior
- Reduza a complexidade da navegação
- Cabeçalhos sticky para manter contexto
- Botão voltar no fluxo de navegação

### Adaptação para tablet (Abordagem híbrida)

**Estratégia de layout**:
- Layouts de duas colunas (nem uma nem três colunas)
- Painéis laterais para conteúdo secundário
- Visões mestre-detalhe (lista + detalhe)
- Adaptável conforme a orientação (retrato vs paisagem)

**Estratégia de interação**:
- Suporte tanto a toque quanto a ponteiro
- Alvos de toque de 44x44px, permitindo layouts mais densos que no celular
- Gavetas de navegação laterais
- Formulários em múltiplas colunas onde fizer sentido

### Adaptação para desktop (Mobile → Desktop)

**Estratégia de layout**:
- Layouts em múltiplas colunas (aproveite o espaço horizontal)
- Navegação lateral sempre visível
- Múltiplos painéis de informação simultâneos
- Larguras fixas com limites de max-width (não estique até 4K)

**Estratégia de interação**:
- Estados de hover para informações adicionais
- Atalhos de teclado
- Menus de contexto no clique direito
- Drag and drop onde ajudar
- Seleção múltipla com Shift/Cmd

**Estratégia de conteúdo**:
- Mostre mais informações de cara (menos divulgação progressiva)
- Tabelas de dados com muitas colunas
- Visualizações mais ricas
- Descrições mais detalhadas

### Adaptação para impressão (Tela → Impressão)

**Estratégia de layout**:
- Quebras de página em pontos lógicos
- Remova navegação, rodapé e elementos interativos
- Preto e branco (ou cor limitada)
- Margens adequadas para encadernação

**Estratégia de conteúdo**:
- Expanda conteúdo encurtado (mostre URLs completas, seções ocultas)
- Adicione números de página, cabeçalhos e rodapés
- Inclua metadados (data de impressão, título da página)
- Converta gráficos para versões amigáveis para impressão

### Adaptação para e-mail (Web → E-mail)

**Estratégia de layout**:
- Largura estreita (600px máx.)
- Apenas coluna única
- CSS inline (sem folhas de estilo externas)
- Layouts baseados em tabelas (para compatibilidade com clientes de e-mail)

**Estratégia de interação**:
- CTAs grandes e óbvios (botões, não links de texto)
- Sem estados de hover (não são confiáveis)
- Deep links para o web app em interações complexas

## Implemente as adaptações

Aplique as mudanças de forma sistemática:

### Breakpoints responsivos

Escolha breakpoints adequados:
- Mobile: 320px-767px
- Tablet: 768px-1023px
- Desktop: 1024px+
- Ou breakpoints guiados pelo conteúdo (onde o design quebra)

### Técnicas de adaptação de layout

- **CSS Grid/Flexbox**: Reorganize layouts automaticamente
- **Container Queries**: Adapte com base no container, não no viewport
- **`clamp()`**: Dimensionamento fluido entre mínimo e máximo
- **Media queries**: Estilos diferentes para contextos diferentes
- **Propriedades de display**: Mostre/oculte elementos por contexto

### Adaptação para toque

- Aumente o tamanho dos alvos de toque (44x44px no mínimo)
- Adicione mais espaçamento entre elementos interativos
- Remova interações que dependem de hover
- Adicione feedback de toque (ripples, destaques)
- Considere zonas do polegar (mais fácil alcançar embaixo do que em cima)

### Adaptação de conteúdo

- Use `display: none` com parcimônia (o recurso ainda é baixado)
- Aprimoramento progressivo (conteúdo essencial primeiro, melhorias em telas maiores)
- Lazy loading para conteúdo fora da tela
- Imagens responsivas (`srcset`, elemento `picture`)

### Adaptação de navegação

- Transforme navegação complexa em hambúrguer/gaveta no mobile
- Barra de navegação inferior para mobile web
- Navegação lateral persistente no desktop
- Breadcrumbs em telas menores para dar contexto

Teste em dispositivos reais. A emulação do DevTools é um bom primeiro passo, mas deixa escapar toque real, performance e o chrome do navegador.

**Evite**:
- Ocultar funcionalidades essenciais no mobile (se importa, faça funcionar)
- Assumir desktop = dispositivo potente (considere acessibilidade e máquinas antigas)
- Usar arquitetura de informação diferente entre contextos (confunde)
- Quebrar expectativas do usuário na plataforma (quem está no mobile espera padrões mobile)
- Esquecer a orientação paisagem em mobile/tablet
- Usar breakpoints genéricos no piloto automático (use breakpoints guiados pelo conteúdo)
- Ignorar toque no desktop (muitos desktops têm tela sensível ao toque)

## Verifique as adaptações

Teste a fundo entre contextos:

- **Dispositivos reais**: Teste em celulares, tablets e desktops de verdade
- **Orientações diferentes**: Retrato e paisagem
- **Navegadores diferentes**: Safari, Chrome, Firefox, Edge
- **Sistemas operacionais diferentes**: iOS, Android, Windows, macOS
- **Métodos de entrada diferentes**: Toque, mouse, teclado
- **Casos extremos**: Telas muito pequenas (320px), telas muito grandes (4K)
- **Conexões lentas**: Teste com rede limitada (throttled)

**Controles customizados** (sliders, superfícies de drag, faixas de controle roláveis): um slider antes/depois pode passar em todas as checagens de largura acima e ainda se recusar a arrastar no iOS, então exercite cada controle do escopo na mesma bateria de testes acima:

- **Gesto principal**: Toque nele e confirme que responde como projetado, depois faça drag com o método de entrada alvo; o drag precisa completar, não apenas iniciar
- **Rolar por cima dele**: Um swipe ao longo do eixo de rolagem da página sobre o controle deve rolar a página ou o container sem ativá-lo; um drag que começa no controle ao longo do eixo dele deve mover o controle, não a página. Nenhuma dessas falhas lança erro, então teste os dois
- **Evidência**: Diga o que gerou a evidência: um viewport emulado, entrada de toque sintetizada por ferramenta de navegador, qual engine rodou (Chromium não é Safari), ou um dispositivo físico. Capturas de tela e viewports redimensionados verificam layout, nunca um gesto. Nomeie o que ficou sem testar e siga em frente; hardware inacessível é uma lacuna relatada, não um bloqueio

Quando a adaptação parecer nativa em cada contexto, passe para `/design-craft polish` para a passada final.

---

## Material de referência

As seções abaixo antes ficavam em `responsive-design.md` e agora vivem inline aqui para que o fluxo de adaptação tenha sua referência profunda de responsividade num só lugar.

### Design responsivo

#### Mobile-First: escreva do jeito certo

Comece com os estilos base para mobile e use queries `min-width` para adicionar complexidade em camadas. Desktop-first (`max-width`) faz o mobile carregar estilos desnecessários primeiro.

#### Breakpoints: guiados pelo conteúdo

Não corra atrás de tamanhos de dispositivo; deixe o conteúdo dizer onde quebrar. Comece estreito, estique até o design quebrar, adicione o breakpoint ali. Três breakpoints costumam bastar (640, 768, 1024px). Use `clamp()` para valores fluidos sem breakpoints.

#### Detecte o método de entrada, não só o tamanho da tela

**Tamanho de tela não diz o método de entrada.** Um notebook com touchscreen, um tablet com teclado. Use queries de pointer e hover:

```css
/* Fine pointer (mouse, trackpad) */
@media (pointer: fine) {
  .button { padding: 8px 16px; }
}

/* Coarse pointer (touch, stylus) */
@media (pointer: coarse) {
  .button { padding: 12px 20px; }  /* Larger touch target */
}

/* Device supports hover */
@media (hover: hover) {
  .card:hover .card-surface { transform: translateY(-2px); }  /* Lift a child; the card stays the hit area */
}

/* Device doesn't support hover (touch) */
@media (hover: none) {
  .card { /* No hover state - use active instead */ }
}
```

**Crítico**: Não dependa de hover para funcionalidade. Usuários de toque não fazem hover.

#### Safe areas, espaçamento mobile e armadilhas de iOS/Android

Consulte os guias dedicados (evite aplicar `env(safe-area-inset-*)` direto no `body`):
- **Base mobile web/PWA:** [mobile-web.md](mobile-web.md) (escala compacta `16px` lateral / `10–12px` entre cards, toque, inputs `≥16px`, `dvh`, `overscroll-behavior`).
- **iPhone / Safari / PWA:** [mobile-web-ios.md](mobile-web-ios.md) (Dynamic Island, notch, home indicator, cantos arredondados, bugs de `100dvh` e `standalone`).
- **Android / Chrome / One UI:** [mobile-web-android.md](mobile-web-android.md) (edge-to-edge, punch-hole, barra de gestos, predictive back, teclado `interactive-widget`).

#### Imagens responsivas: faça direito

##### srcset com descritores de largura

```html
<img
  src="hero-800.jpg"
  srcset="
    hero-400.jpg 400w,
    hero-800.jpg 800w,
    hero-1200.jpg 1200w
  "
  sizes="(max-width: 768px) 100vw, 50vw"
  alt="Hero image"
>
```

**Como funciona**:
- `srcset` lista as imagens disponíveis com suas larguras reais (descritores `w`)
- `sizes` diz ao navegador em qual largura a imagem vai ser exibida
- O navegador escolhe o melhor arquivo com base na largura do viewport E na densidade de pixels do dispositivo

##### Elemento picture para direção de arte

Quando você precisa de recortes/composições diferentes (não só resoluções):

```html
<picture>
  <source media="(min-width: 768px)" srcset="wide.jpg">
  <source media="(max-width: 767px)" srcset="tall.jpg">
  <img src="fallback.jpg" alt="...">
</picture>
```

#### Padrões de adaptação de layout

**Navegação**: Três estágios: hambúrguer + gaveta no mobile, horizontal compacta no tablet, completa com rótulos no desktop. **Tabelas**: Transforme em cards no mobile usando `display: block` e atributos `data-label`. **Divulgação progressiva**: Use `<details>/<summary>` para conteúdo que pode recolher no mobile.

#### Testes: não confie só no DevTools

A emulação de dispositivos do DevTools serve para layout, mas deixa escapar:

- Interações reais de toque
- Restrições reais de CPU/memória
- Padrões de latência de rede
- Diferenças de renderização de fontes
- Aparição do chrome do navegador e do teclado

**Teste em pelo menos**: Um iPhone real, um Android real, um tablet se for relevante. Celulares Android baratos revelam problemas de performance que você nunca vai ver em simuladores.

---

**Evite**: Design desktop-first. Detecção de dispositivo em vez de detecção de recursos. Codebases separadas para mobile/desktop. Ignorar tablet e paisagem. Assumir que todo dispositivo mobile é potente.
