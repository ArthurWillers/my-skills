# Efeitos — fogo, água, fumaça, raio, explosão

Motor: `scripts/efeitos.py` (campo de valor por pixel → paleta com
dither, `Buf.field(fn, palette)`) ou pixelstudio com ruído de seed fixa.
Efeito bom é forma + rampa + timing; partícula solta sem forma é ruído.

## Princípios

- Rampa própria do efeito, do núcleo claro à borda escura/transparente:
  fogo branco-amarelo → laranja → vermelho → fumaça. Valor conta a
  história antes da cor.
- Nascimento, vida e morte por elemento: nasce pequeno e claro,
  cresce, esfria e some. Loop de efeito sem morte lê como textura.
- Física simplificada mas coerente: calor sobe e acelera, fumaça
  expande e desacelera, água cai e respinga, raio é instantâneo.
- Velocidade de movimento casa com a escala: efeito grande se move
  mais devagar em px/frame que efeito pequeno, ou lê como miniatura.

## Fogo

- Línguas que nascem na base, sobem afinando e se desprendem.
  Campo de ruído subindo (offset y por frame) mapeado na rampa dá a
  língua sem desenhar frame a frame; seed fixa por loop.
- Núcleo quase branco só na base; ponta é vermelho escuro sumindo.
- Fagulha: pixel isolado claro subindo e apagando — aqui pixel solto
  é intenção, não ruído (protege do despeckle).

## Água

- Superfície: faixa clara que ondula (seno por x, fase por frame),
  corpo em 2–3 degraus, brilho especular em traços curtos.
- Cachoeira/jato: estrias verticais descendo em velocidades diferentes,
  espuma onde bate, respingo em arco.
- Gota: forma de lágrima pequena, squash ao bater, anel expandindo.

## Fumaça e nuvem

- Bolhas que nascem densas, expandem, perdem contraste e dissolvem
  pela borda com dither — nunca somem de uma vez.
- Sombra embaixo, luz em cima, mesmo com forma amorfa.

## Raio / beam

- Núcleo branco de 1–2px, halo da cor do efeito, ramificação rara e
  curta. Aparece em 1 frame, segura 2–3 com flicker de intensidade,
  some. Anticipação é brilho no ponto de origem, não o raio crescendo.

## Explosão

1. Flash: 1 frame quase branco, maior que o resto.
2. Bola de fogo expandindo e esfriando pela rampa.
3. Fumaça e detrito por último, mais lento.
Hit-stop antes do flash vende o impacto (animacao.md).

## Cena e material realista

Efeito em cena segue a luz da cena. Material se lê pela estrutura
interna e pelo comportamento da luz (tecnicas.md), não por detalhe
aleatório: mancha de tom sem estrutura é ruído e sai.
