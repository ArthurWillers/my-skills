# Desenho — tamanhos, proporções, ordem de construção

## Tamanhos de canvas

| Tamanho | Uso |
|---|---|
| 8×8 | bala, partícula, item minúsculo, tile NES |
| 16×16 | personagem clássico de plataforma, ícone, tile |
| 24×24 / 32×32 | padrão moderno de personagem e ícone |
| 48×48 / 64×64 | personagem grande, chefe, retrato detalhado |
| 96–128 | retrato, objeto grande, logo detalhado |
| 128×128 – 320×240 | cena cheia, fundo (320×240 = tela retrô) |

Menor tamanho que segura o desenho. Detalhe que não se vê em 1x é
desperdício e machuca a leitura. Margem transparente de 1px quando o
contorno é por fora (`outline(where="outside")`).

## Proporções de personagem

- **Chibi** (16–32px): cabeça = 40–50% da altura. Plataforma/ação.
  Cabeça enorme e legível, membros curtos, pé de 1–2px.
- **Heroico** (32–48px): cabeça = 1/3 a 1/4 da altura. Padrão action-RPG.
- **Tático alto** (48–64px): cabeça = 1/4 a 1/5, anatomia de 4–5
  cabeças, cintura marcada, perna longa, mão/bota levemente grandes
  pra ler em movimento.

## Ordem de construção: silhueta primeiro, sempre

1. Silhueta chapada numa cor só. Se não lê em preto, não lê colorido.
2. Massas grandes de cor local (roupa, pele, cabelo) sem sombra.
3. Sombra com a receita da forma deslocada (tecnicas.md).
4. Contorno seletivo (selout) por último, não primeiro.
5. Detalhe interno e brilho só onde a leitura pede.

## Leitura

- Testa em 1x e em silhueta (`s.save_silhouette`) antes de detalhar.
- Contraste de valor separa planos; cor sozinha não separa.
- Simetria é ferramenta pra logo/ícone/objeto de frente: desenha
  metade, espelha (`mirror_x`), e quebra a simetria só onde a vida
  pede (luz, detalhe assimétrico deliberado).
- Estrutura interna (veia, costura, vinco) é linha pixel-perfect de uma
  cor, um degrau de rampa do entorno — não tracejado nem escadinha.
  Mancha de tom sem estrutura por trás é ruído: remove.
- Layout que lê como cruz perfeita, grade ou catavento em coisa
  orgânica está errado; natureza não é simétrica em tudo.

## Ícone e logo (16–64px)

- Um conceito só, silhueta reconhecível em 16px mesmo se o master é maior.
- Orçamento de 4–6 cores; fundo transparente; margem de respiro igual
  nos quatro lados.
- Entrega master 1x + ampliado inteiro + SVG de retângulos se pedirem
  vetor (cada corrida horizontal vira um `<rect>`, crispEdges).

## Tile e tileset

- Tile se julga repetido 3×3, nunca sozinho: borda que não casa
  aparece na repetição.
- Variação quebra repetição: 2–3 variantes por tile de chão, ruído
  com seed fixa.
- Paleta do bioma inteiro travada (8–16 cores), materiais dividindo o
  tom mais escuro.

## Cena

- Planos por valor: fundo mais claro/escuro e menos saturado que a
  frente; detalhe diminui com a distância.
- Luz de uma direção só, consistente em todos os objetos.
