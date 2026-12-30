Comece sua resposta com:

```
──────────── ⚡ OVERDRIVE ─────────────
》》》 Entering overdrive mode...
```

Empurre uma interface além dos limites convencionais. Não se trata só de efeitos visuais. Trata-se de usar toda a potência do navegador para fazer qualquer parte de uma interface parecer extraordinária: uma tabela que aguenta um milhão de linhas, um diálogo que faz morph a partir do seu gatilho, um formulário que valida em tempo real com retorno em streaming, uma transição de página com cara de cinema.

O contexto decide o que "extraordinário" significa. Um sistema de partículas num portfólio criativo impressiona. O mesmo sistema de partículas numa página de configurações dá vergonha. Mas uma página de configurações com salvamento otimista instantâneo e transições animadas de estado? Isso também é extraordinário. Entenda a personalidade e os objetivos do projeto antes de decidir o que cabe.

### Propor antes de construir

Este comando tem o maior potencial de dar errado. NÃO pule direto para a implementação. Você PRECISA:

1. **Pensar em 2–3 direções diferentes**: considere técnicas, níveis de ambição e abordagens estéticas distintas. Para cada direção, descreva brevemente como o resultado vai parecer e se comportar.
2. **Pegar a escolha do usuário antes de escrever qualquer código.** Pergunte diretamente ao usuário antes de adivinhar. Coloque a descrição de cada direção e seus trade-offs (suporte de navegador, custo de performance, complexidade) dentro da própria opção, para que o usuário escolha entre coisas que consegue ler. Uma pergunta estruturada bloqueia a mensagem em que vai até o usuário responder, então direções escritas fora da pergunta ficam invisíveis enquanto ele é convidado a escolher.
3. Só avance com a direção que o usuário confirmar.

Pular este passo arrisca construir algo constrangedor que vai ter que ir para o lixo.

### Verificar no navegador

Efeitos ambiciosos raramente funcionam de primeira, então verifique no navegador em vez de só pelo código: um efeito que tecnicamente roda ainda pode engasgar, ter curva errada ou pousar no frame errado. Mire as checagens em timing, easing e fluidez, agrupe as correções entre uma olhada e outra, e continue refinando até o efeito ficar extraordinário.

---

## Avalie o que "extraordinário" significa aqui

O tipo certo de ambição técnica depende inteiramente do que você está trabalhando. Antes de escolher uma técnica, pergunte: **o que faria um usuário DESTA interface específica dizer "uau, que bom"?**

### Para superfícies visuais/marketing
Páginas, seções hero, landing pages, portfólios: o "uau" costuma ser sensorial: uma revelação guiada por scroll, um fundo em shader, uma transição cinematográfica de página, arte generativa que responde ao cursor.

### Para UI funcional
Tabelas, formulários, diálogos, navegação: o "uau" está em como SE SENTE: um diálogo que faz morph a partir do botão que o disparou via View Transitions, uma tabela de dados que renderiza 100k linhas a 60fps via scroll virtual, um formulário com validação em streaming que parece instantâneo, drag-and-drop com física de mola.

### Para UI crítica em performance
O "uau" é invisível, mas sentido: uma busca que filtra 50k itens sem piscar, um formulário complexo que nunca trava a main thread, um editor de imagens que processa quase em tempo real. A interface simplesmente nunca hesita.

### Para interfaces pesadas em dados
Gráficos e dashboards: o "uau" está na fluidez: renderização acelerada por GPU via Canvas/WebGL para volumes massivos de dados, transições animadas entre estados de dados, layouts de grafo dirigidos por força que assentam naturalmente.

**O fio comum**: algo na implementação vai além do que os usuários esperam de uma interface web. A técnica serve à experiência, não o contrário.

## A caixa de ferramentas

Organizada pelo que você quer alcançar, não pelo nome da tecnologia.

### Deixar transições cinematográficas
- **View Transitions API** (same-document: todos os navegadores; cross-document: sem Firefox): morph de elemento compartilhado entre estados. Um item de lista expandindo para uma página de detalhe. Um botão fazendo morph para um diálogo. É o mais perto que existe de animações FLIP nativas.
- **`@starting-style`** (todos os navegadores): anime elementos de `display: none` para visíveis só com CSS, incluindo keyframes de entrada.
- **Física de mola (spring physics)**: movimento natural com massa, tensão e amortecimento em vez de cubic-bezier. Bibliotecas: motion (antigo Framer Motion), GSAP, ou um solver de mola próprio.

### Atrelar animação à posição de scroll
- **Animações guiadas por scroll** (`animation-timeline: scroll()`): só CSS, sem JS. Parallax, barras de progresso, sequências de revelação todas conduzidas pela posição de scroll. (Chrome/Edge/Safari; Firefox: apenas por flag; sempre forneça fallback estático)

### Renderizar além do CSS
- **WebGL** (todos os navegadores): efeitos de shader, pós-processamento, sistemas de partículas. Bibliotecas: Three.js, OGL (leve), regl. Use para efeitos que o CSS não consegue expressar.
- **WebGPU** (Chrome/Edge; Safari 26+; Firefox em Windows/macOS; apenas por flag no Firefox Linux/Android): computação de GPU de nova geração, mais poderosa que WebGL. Sempre faça fallback para WebGL2; proteja atrás de detecção de API mais uma checagem nula de `navigator.gpu.requestAdapter()`, para que uma GPU bloqueada ou headless ainda caia no fallback.
- **Canvas 2D / OffscreenCanvas**: renderização customizada, manipulação de pixels, ou mover renderização pesada para fora da main thread inteiramente via Web Workers + OffscreenCanvas.
- **Cadeias de filtros SVG**: displacement maps, turbulence, morphology para efeitos de distorção orgânica. Animáveis via CSS.

### Dar vida aos dados
- **Scroll virtual**: renderize apenas as linhas visíveis para tabelas/listas com dezenas de milhares de itens. Sem biblioteca para casos simples; TanStack Virtual para casos complexos.
- **Gráficos acelerados por GPU**: visualização de dados em Canvas ou WebGL para conjuntos grandes demais para SVG/DOM. Bibliotecas: deck.gl, renderizadores customizados em regl.
- **Transições animadas de dados**: faça morph entre estados do gráfico em vez de substituir. `transition()` do D3 ou View Transitions para gráficos baseados em DOM.

### Animar propriedades complexas
- **`@property`** (todos os navegadores): registre CSS custom properties com tipos, habilitando animação de gradientes, cores e valores complexos que o CSS normalmente não interpola.
- **Web Animations API** (todos os navegadores): animações guiadas por JavaScript com performance de CSS. Componíveis, canceláveis, reversíveis. A base para coreografia complexa.

### Empurrar limites de performance
- **Web Workers**: tire computação da main thread. Processamento pesado de dados, manipulação de imagem, indexação de busca: tudo que causaria jank.
- **OffscreenCanvas**: renderize numa thread de Worker. A main thread fica livre enquanto visuais complexos renderizam em segundo plano.
- **WASM**: performance quase nativa para recursos pesados em computação. Processamento de imagem, simulações físicas, codecs.

### Interagir com o dispositivo
- **Web Audio API**: áudio espacial, visualizações reativas a áudio, retorno sonoro. Exige gesto do usuário para iniciar.
- **APIs de dispositivo**: orientação, luz ambiente, geolocalização. Use com moderação e sempre com permissão do usuário.

**NOTA**: Este comando é sobre elevar como uma interface SE SENTE, não mudar o que um produto FAZ. Adicionar colaboração em tempo real, suporte offline ou novas capacidades de backend são decisões de produto, não melhorias de UI. Foque em fazer recursos existentes parecerem extraordinários.

## Implementar com disciplina

### Progressive enhancement é inegociável

Toda técnica precisa degradar com elegância. A experiência sem a melhoria ainda precisa ser boa.

```css
@supports (animation-timeline: scroll()) {
  .hero { animation-timeline: scroll(); }
}
```

```javascript
if ('gpu' in navigator && await navigator.gpu.requestAdapter()) { /* WebGPU */ }
else if (canvas.getContext('webgl2')) { /* WebGL2 fallback */ }
/* CSS-only fallback must still look good */
```

### Regras de performance

- Mire em 60fps. Se cair abaixo de 50, simplifique.
- Inicialize recursos pesados sob demanda (contextos WebGL, módulos WASM) só quando estiverem perto do viewport.
- Pause renderização fora da tela. Desligue o que não dá para ver.
- Teste em dispositivos intermediários reais, não só na sua máquina de desenvolvimento.

### Polimento é a diferença

A distância entre "legal" e "extraordinário" está nos últimos 20% de refino: a curva de easing numa animação de mola, o deslocamento de tempo numa revelação escalonada, o movimento secundário sutil que dá peso físico a uma transição. Não entregue a primeira versão que funciona; entregue a versão que parece inevitável.

**NUNCA**:
- Entregue efeitos que causem jank em dispositivos intermediários
- Use APIs de ponta sem um fallback funcional
- Adicione som sem opt-in explícito do usuário
- Use ambição técnica para mascarar fundamentos fracos de design; corrija esses primeiro com outros comandos
- Empilhe vários momentos extraordinários competindo entre si. Foco cria impacto, excesso cria ruído

## Verificar o resultado

- **O teste do uau**: Mostre para alguém que ainda não viu. A pessoa reage?
- **O teste da remoção**: Tire fora. A experiência parece empobrecida ou ninguém nota?
- **O teste do dispositivo**: Rode num celular, num tablet, num Chromebook. Continua fluido?
- **O teste do contexto**: Isso faz sentido para ESTA marca e audiência?

"Tecnicamente extraordinário" não é sobre usar a API mais nova. É sobre fazer uma interface fazer algo que os usuários não achavam que um site conseguia fazer.
