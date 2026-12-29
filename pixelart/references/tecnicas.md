# Técnicas — rampas, sombra, dither, contorno, textura

## Rampas de cor (a fundação)

- Rampa = degraus de um material do escuro ao claro, com **hue-shift**:
  sombra puxa pro frio (azul/roxo), luz puxa pro quente (amarelo).
  Escurecer só baixando brilho deixa a cor morta e cinzenta.
- `ramp("#38b764", 5)` gera rampa de 5 degraus com hue-shift a partir
  da cor base. 3 degraus pra forma simples, 4–5 pra personagem.
- Materiais diferentes dividem o degrau mais escuro — maior economia
  de paleta que existe, e esse tom vira a cor do contorno seletivo.
- Cor quase duplicada (distância RGB < ~12) se funde; `s.stats()`
  aponta as quase-duplicatas.

## Sombra: receita da forma deslocada

Cel shading limpo sem pintar pixel a pixel:

1. Desenha a forma inteira no tom mais escuro da rampa.
2. Desenha a mesma forma deslocada 1–2px na direção da luz, no tom
   médio, com `only="opaque"` pra recortar dentro da silhueta.
3. Repete deslocando mais, no tom claro. Cada camada é uma forma
   coerente, então a sombra tem borda limpa e intenção.

Anti-padrões: pillow-shading (sombra seguindo o contorno por dentro,
forma vira almofada), banding (degraus paralelos colados seguindo a
curva), sombra sem direção de luz definida, degradê suave disfarçado
de pixel art.

## Dither

- Mistura duas cores em padrão pra simular tom intermediário ou textura.
  Bayer ordenado = regular, bom pra céu/metal; ruído/blue-noise =
  orgânico, bom pra pedra/terra.
- Dither é tempero, não base: em sprite pequeno, tom chapado lê melhor.
  Área grande e chapada pede dither na transição, não no meio.
- `s.dither(box,c1,c2,mix,pattern)` e `s.gradient_dither(box,colors)`.

## Anti-aliasing manual

- Só onde a diagonal/curva serrilha contra fundo de contraste alto:
  1px de tom intermediário nos degraus da escada.
- AA em tudo vira borrão e quebra a grade. Fundo transparente: AA
  contamina a borda quando compõe sobre outra cor — prefere contorno.

## Contorno

- **Selout (seletivo)**: contorno na cor escura do próprio material,
  mais claro do lado da luz, mais escuro do lado da sombra. É o padrão.
- Contorno preto chapado em tudo achata e pesa; reserva pra logo/ícone
  e estilo cartoon declarado.
- Contorno de 1px; duplo só se a ficha de identidade pedir.
- Rim light: borda voltada pra luz um degrau mais clara que o interior.

## Textura (receitas rápidas)

- Madeira: linhas longas de um degrau abaixo, nós raros, veio seguindo
  o comprimento da peça.
- Pedra: manchas de 2–3 tons com borda irregular, luz no topo de cada bloco.
- Metal: contraste alto, brilho em faixa fina, reflexo do ambiente embaixo.
- Vidro/água: quase tudo é o fundo; poucos pixels de brilho e borda.
- Folha/tecido: estrutura interna primeiro (veia/costura), relevo
  pequeno seguindo a luz, nunca meia-tom chapado nem domo.

## Detalhe sub-pixel (implícito)

Em canvas pequeno, sugere em vez de desenhar: 1px escuro vira olho,
2px viram fivela. Se precisa de lupa pra entender, apaga.
