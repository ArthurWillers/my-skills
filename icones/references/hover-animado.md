# Ícone animado no hover

Princípio único: **a animação age o que o objeto faz**. Sino balança,
lixeira abre a tampa, seta desliza na direção que aponta, coração
pulsa, engrenagem gira. Movimento que não conta o que o objeto é
(giro genérico em tudo, bounce em tudo) é enfeite e sai.

## Regras

- **Uma ação por ícone.** No máximo duas partes se movendo, e só se
  forem o mesmo gesto (corpo do sino + badalo). O resto fica parado:
  parte parada é o que faz a parte móvel ler.
- **Curto e uma vez**: 300–600ms, sem loop. Loop infinito em UI
  compete com o conteúdo e cansa; hover é resposta ao ponteiro, não
  atração. `abrir` segura o estado final enquanto o hover dura e
  volta ao sair.
- **Parado = estático.** Sem hover, o desenho é pixel a pixel o
  ícone normal do conjunto. Animação nunca é desculpa pra forma
  torta em repouso.
- **Hover e focus**: quem navega por teclado vê o mesmo gesto
  (`:focus-visible`). `prefers-reduced-motion` desliga tudo — o
  script já emite a media query.
- **Amplitude pequena**: balanço de 8–14°, deslize de 1–2 unidades
  da grade, pulso até ~1.12. Em 16–24px, exagero vira borrão.
- Testar em tamanho real, ao lado dos vizinhos parados: se o olho
  vai pro ícone animado mesmo sem hover nele, amplitude ou duração
  estão grandes demais.

## Como declarar

Shapes ganham `"part": "<nome>"` e o ícone declara a ação de cada
parte. Partes consecutivas com o mesmo nome viram um grupo só —
ordene as shapes pra parte móvel não intercalar com a parada.

```json
{
  "name": "sino",
  "shapes": [
    {"type": "path", "tone": "body", "part": "corpo", "d": "..."},
    {"type": "circle", "tone": "detail", "part": "badalo", "cx": 12, "cy": 19, "r": 2}
  ],
  "hover": {
    "duration": 500,
    "parts": {
      "corpo":  {"action": "balancar", "angle": 12, "origin": "12 3"},
      "badalo": {"action": "deslizar", "x": 1.6}
    }
  }
}
```

Ações: `girar` (volta completa — engrenagem, atualizar), `balancar`
(vai e volta amortecido — sino), `deslizar` (`x`/`y` — seta, enviar),
`pulsar` (`scale` — coração, favorito), `abrir` (rotate segurado —
tampa da lixeira, pasta). `origin` é o pivô em unidades da grade:
topo do sino, dobradiça da tampa. Duração e easing podem vir da
folha de estilo (`style.hover.duration` / `.easing`) pra o conjunto
inteiro respirar igual; o ícone só sobrescreve com motivo.

## Gerar

```bash
python3 scripts/hover.py icons.json sino --out sino-hover.svg
python3 scripts/build.py icons.json --out ./icones --hover
```

A variante animada é um SVG autossuficiente com CSS embutido; a
estática continua sendo a padrão no Blade/sprite. Use a animada onde
há ponteiro de verdade (menu, toolbar) — em lista densa ou mobile,
estática.
