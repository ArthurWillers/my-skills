# Limpeza — de imagem gerada/bagunçada pra pixel limpo e editável

Imagem de gerador não é pixel art mesmo parecendo pixelada: largura de
pixel fracionária, milhares de cores, gradiente borrado, fundo embutido.
O pipeline determinístico conserta a grade e trava a paleta; depois o
loop normal de desenho assume.

```bash
python3 <skill>/scripts/pixelpipe.py <imagem.png> --strip-checker --max-colors 24 --display 6
python3 <skill>/scripts/pixelpipe.py <imagem.png> --palette <nome>        # trava paleta do projeto
python3 <skill>/scripts/pixelpipe.py <imagem.png> --strip-checker --study <nome>  # aprende o estilo junto
```

Saída: `clean.png` na grade verdadeira + `build.py` regenerável pra
continuar editando e animando em código.

## O que cada etapa faz (e quando mexer)

- **Recuperar a grade**: detecta o tamanho real do pixel mesmo em
  upscale desleixado, amostrando por bloco. Se a grade sair errada,
  tudo depois sai errado — confere o tamanho detectado primeiro.
- **Tirar fundo**: `--strip-checker` remove xadrez de transparência
  embutido; fundo chapado sai por flood das bordas. Borda suave deixa
  anel claro/escuro: erosão de 1–2px corta.
- **Endurecer alfa** (`harden_alpha`): alfa parcial vira 0 ou 255.
  Pixel art não tem meio-alfa na borda (salvo efeito declarado).
- **Despeckle**: remove cluster minúsculo de ruído; preserva pixel
  isolado de cor muito diferente (olho, brilho). Depois de dither,
  tolerância baixa (≤20) ou o dither vira "ruído" e some.
- **Fundir cores** (`dedupe_colors`): quase-duplicatas viram uma.
- **Dehalo**: tira o anel de cor de fundo grudado na silhueta; opt-in
  e conservador, confere antes/depois.
- **Travar paleta** (`clean(palette=)` / `--max-colors`): quantiza pra
  paleta do projeto ou pro orçamento. É o que dá consistência entre
  assets vindos de fontes diferentes.

## Ajuste por fonte

- Gerador de imagem: grade fracionária + cor demais → pipeline cheio,
  `--max-colors` no orçamento do assunto (paletas.md).
- Screenshot de jogo: grade certa, fundo de cena → recorte + fundo.
- Upscale com filtro (bilinear): borrão nas bordas → grade + alfa duro
  + dehalo, e redesenha a borda onde o borrão comeu a forma.
- Foto pixelizada: quantização apaga olho/detalhe pequeno → protege
  detalhe redesenhando por cima no build.py depois da limpeza.

## Limites honestos

Limpeza conserta grade, cor e fundo; não conserta desenho ruim,
proporção errada nem simetria quebrada. Isso é redesenho no build.py,
mudando só a parte nomeada e mantendo o que já estava aprovado.

## Estudar arte do usuário

```bash
python3 <skill>/scripts/study.py <arquivo> [--save-palette <nome>]
```

Emite zoom, swatch, silhueta e relatório (tamanho real, paleta,
rampas, % de dither, escuridão do contorno). Lê zoom e swatch com os
olhos: o relatório dá número, a técnica (forma de cluster, onde o AA
mora, como a rampa mapeia a forma) sai da observação. Registra regras
imperativas, não impressão vaga. `--save-palette` deixa a paleta
disponível como `Sprite(palette="<nome>")`.
