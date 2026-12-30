# Desenho — geometria, path limpo, hover

Todo ícone é geometria SVG escrita à mão na grade da folha de
estilo. Fonte é `icons.json`: forma com `tone`, nunca com cor — cor
vem do tom, pra estado e tema funcionarem. Ordem importa: corpo
primeiro, detalhe depois, por cima.

```json
{ "name": "casa", "label": "Início", "group": "navegacao", "tags": ["home"],
  "shapes": [
    { "tone": "body",   "type": "path", "d": "M4 10h16v9a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3z" },
    { "tone": "detail", "type": "path", "d": "M10.7 2.5a2 2 0 0 1 2.6 0l8 6.6c.7.6.3 1.9-.65 1.9H3.35c-.95 0-1.35-1.3-.65-1.9z" },
    { "tone": "detail", "type": "path", "d": "M10 22v-4a2 2 0 0 1 4 0v4z" }
  ] }
```

## Formas

| type | chaves |
|---|---|
| `path` | `d`, opcional `fillRule: "evenodd"` pra recorte |
| `rect` | `x y width height`, opcional `rx ry` |
| `circle` / `ellipse` | `cx cy r` / `cx cy rx ry` |
| `line` / `polyline` / `polygon` | só em estilo stroke (não é o padrão) |

- `bar`: em filled, pinta a forma como barra grossa de ponta
  redonda dessa largura (seta, check, corrente). Mínimo da folha.
- Recorte: forma externa e furos num `path` só com
  `fillRule: "evenodd"`, externa primeiro. Check recortado vira
  polígono fechado deslocando a linha central de meia largura.
- Anel: `path` com círculo externo e interno em evenodd.

## Path limpo

- Coordenada principal em unidade inteira ou meia; fino só em curva.
- Retângulo arredondado é `rect` com `rx`, não arco na mão.
  Círculo é `circle`. Primitiva quando a forma é primitiva.
- Arco: `a rx ry 0 large sweep dx dy`; quarto de volta de raio r é
  `a r r 0 0 1 r r`. Canto arredondado de polígono: parar antes do
  vértice pelo raio e usar `Q vértice fim`.
- Sem transform no fonte; ícone autocontido. Absoluto quando em
  dúvida; relativo depois que a forma funciona.
- Contorno principal e proporção antes do detalhe. Curva e canto
  consistentes; silhueta contínua onde as partes se encontram.
- Recorte interno transparente de verdade (geometria ou máscara),
  nunca branco opaco pintado — quebra em fundo escuro e em cima de
  cor.
- `id` de clip/máscara/gradiente escopado por instância; conferir
  colisão quando o ícone repete na página.

## Cor e token

- Componente e sprite: tom vira variável CSS com fallback
  `currentColor` (detalhe cheio, corpo a 40%). SVG solto pra
  `<img>`/e-mail: cor resolvida da paleta, porque `<img>` não herda
  cor do texto.
- Cor de token do projeto entra como `var(--token, #hex)`.
- Acessibilidade: decorativo `aria-hidden="true"`; informativo com
  `<title>` e `role="img"`. Par de tons com contraste suficiente
  contra a superfície nos dois temas.

## Casar com conjunto existente

Ícone avulso novo senta do lado dos vizinhos: medir grade, área
viva, peso visual, canto e proporção de tons dos ícones reais do
projeto antes de desenhar, e conferir o candidato na fileira da
família em tamanho real, claro e escuro (gallery com `--neighbors`).
Reusar subforma que já existe (o mesmo relógio, o mesmo canto de
documento) onde o conceito repete.

## Hover animado

Quando pedido, o movimento age o que o objeto faz: sino balança,
lixeira abre a tampa, seta anda, olho pisca. Regras:

- Movimento curto e interrompível, spring sem bounce pra controle
  reversível; volta ao repouso sem salto.
- Animar `transform`/`opacity` de parte nomeada do SVG (classe por
  parte), nunca redesenhar o ícone no hover. `transform-origin` na
  dobradiça real do objeto.
- Respeitar `prefers-reduced-motion`: sem movimento, só cor.
- O estado parado continua sendo o ícone aprovado na amostra;
  animação é camada por cima, não outro desenho.
