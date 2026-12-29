# Paletas — escolha, orçamento, presets

## Orçamento duro de cores

| Assunto | Cores |
|---|---|
| objeto pequeno / ícone | 4–6 |
| personagem | 8–12 |
| chefe / sprite grande | 12–16 |
| tileset (um bioma) | 8–16 |
| cena cheia | 16–32 |

Orçamento estourado quase sempre é rampa mal feita, não falta de cor.
Materiais dividem o tom mais escuro (também a cor do selout).

## Presets em PALETTES

| Nome | n | Caráter |
|---|---|---|
| `onebit` | 2 | preto/branco, clareza brutal |
| `gameboy` | 4 | verde LCD do DMG |
| `pico8` | 16 | quente e direto, padrão fantasy-console |
| `sweetie16` | 16 | moderno equilibrado, suave |
| `c64` | 16 | retrô contido |
| `endesga32` | 32 | padrão indie moderno, gama cheia |

Uso: `Sprite(32, 32, palette="endesga32")`. NES não tem tabela RGB
canônica (cor era analógica): pra "estilo NES", subconjunto de 16 do
endesga32 ou paleta estudada, teto de 16.

## Rampa própria

`ramp(base, passos, hue_shift)` por material; junta as rampas, funde
quase-duplicatas, confere o orçamento. Paleta de projeto se trava uma
vez e vale pra todos os assets — consistência entre peças vem daí.

## Troca de paleta (variante de inimigo/personagem)

Mesma arte, outra paleta: `s.to_palette(p)` ou `replace` por rampa.
Variante boa muda matiz e valor, não só matiz.

## Redução retrô

Arte moderna pra paleta pequena: `s.quantize(n)` ou
`s.to_palette(preset, dither=True)`; dither só na transição, e confere
se o rosto/olho sobreviveu — quantização cega apaga detalhe pequeno.
