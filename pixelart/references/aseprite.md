# Aseprite via MCP — quando o arquivo editável importa

O Arthur tem Aseprite instalado. Este fluxo é pra quando a entrega é
o `.aseprite` editável (camadas, tags, cels linkados) ou quando ele
pede Aseprite explicitamente. Pra todo o resto, o caminho
determinístico em código é mais rápido e reproduzível.

Pré-requisito: servidor MCP do Aseprite conectado, expondo as
ferramentas `mcp__aseprite__*`. Sem ele, não finge: volta pro caminho
em código e avisa.

## Criar

1. Canvas no tamanho real do pixel, modo de cor pelo trabalho:
   Indexed pra retrô com paleta travada (1–256 cores), RGB pra moderno,
   Grayscale pra monocromático.
2. Camadas planejadas antes de desenhar (fundo, corpo, detalhe,
   contorno) — a camada de baixo é estrutural, não se apaga no meio.
3. Paleta definida antes do desenho (`set_palette`), orçamento de
   paletas.md valendo igual.
4. Primitivas: `draw_pixels`, `draw_line`, `draw_rectangle`,
   `draw_circle`, `draw_contour`, `fill_area`. Silhueta primeiro,
   mesma ordem de desenho.md.

## Animar

- Frame novo copiando o anterior e mudando só o que se move;
  cel linkado pra parte parada (fundo, prop fixo).
- Duração por frame em ms seguindo a folha de timing de animacao.md —
  timing desigual também aqui, hold é duração, não frame repetido.
- Tag por estado (idle, walk, attack) com direção (forward, reverse,
  ping-pong) declarada.
- Auditoria igual: folha de frames numerada, todo frame ampliado,
  identidade contra a ficha.

## Exportar

- PNG master 1x + ampliado em escala inteira; spritesheet com grade
  declarada (célula, colunas, padding) + JSON se for pra engine;
  GIF só como conferência.
- `.aseprite` salvo junto quando ele é a entrega; PNG exportado nunca
  se edita na mão — volta pro arquivo e reexporta.

## Ponte com o caminho em código

Arte limpa pelo pixelpipe ou desenhada no build.py pode ir pro
Aseprite pra retoque manual do Arthur, e vice-versa: exporta PNG do
Aseprite, limpa/trava paleta em código. A fonte da verdade de cada
peça é uma só e se declara na entrega.
