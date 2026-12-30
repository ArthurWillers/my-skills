# Estilo bulk — o padrão da casa

Bulk: formas cheias em dois tons, com detalhe interno desenhado —
corpo claro, detalhe escuro por cima, sem outline. É o estilo mais
bonito pro Arthur e o padrão de todo conjunto novo. Inspiração de
estilo pode vir de biblioteca paga; o desenho é sempre original.

## Grade e área viva

- Grade 24, área viva 20 (2 a 22). Keylines: círculo Ø20, quadrado
  18×18 em 3,3, retrato 16×20, paisagem 20×16. Círculo Ø20 e
  quadrado 18 parecem do mesmo tamanho — é pra isso que keyline serve.
- Abaixo de ~18px o detalhe bulk fecha: nesses tamanhos, ou o ícone
  simplifica (menos partes, vãos maiores) ou cai pra duotone
  arredondado. Decidir por tamanho de uso real, não por gosto.
- Tamanhos de desenho: master 24; se o uso principal é 16, desenhar
  master 16 próprio com mais respiro entre partes, em vez de só
  encolher o de 24.

## Dois tons

- `detail` (principal): o tom escuro, o que identifica — telhado e
  porta da casa, anel e cabo da lupa, barras do gráfico. **Sozinho,
  tem que ler em 16px.**
- `body`: o tom claro, a massa do objeto. Sem CSS, cai pra
  `currentColor` a 40%.
- Proporção de escuro parecida no conjunto inteiro, algo como
  30–45% da tinta. Ícone quase todo claro some; quase todo escuro
  vira solid e briga com os irmãos.
- Pares de exemplo (trocar pelos do projeto): inativo claro
  `#C9CED8` / escuro `#7C8597`; ativo claro é tint da marca, escuro é
  a marca; dark inativo `#3A4252` / `#9AA3B5`, ativo shade fundo da
  marca / tint claro dela.
- Variante grande (48/96, estado vazio, ilustração): mesmo desenho,
  tons podem ganhar gradiente vertical suave e um acento. No tamanho
  pequeno, um matiz só.

## Canto, barra e vão

- Raio externo 2–3.5 na grade 24, interno 1–1.5. Na UI, raio de
  canto 4–12px, nunca pill.
- Seta, check, corrente e cabo são barra grossa de ponta redonda,
  2.2–2.6 de largura. Outline e fio fino não entram em filled.
- Detalhe escuro ≥1.8 de largura, vão ≥1.5 — abaixo disso fecha em
  16px. Recorte em espaço negativo: furo ≥1.8, um recorte forte vale
  mais que três pequenos.
- Separar partes que se encostam com vão de ~1.5 ou com a troca de
  tom, nunca com stroke.

## Estados

| Estado | Cor |
|---|---|
| default | par cinza |
| hover | par cinza mais escuro |
| active | par da marca (`aria-current`, `aria-selected`, `aria-pressed`) |
| disabled | par cinza pálido |

Estado muda cor, não desenho. Silhueta igual em todos.

## Peso ótico

- Forma pontuda (triângulo, play, seta) parece menor que a caixa:
  overshoot de ~0.5, play deslocado ~0.5 pra direita do centro.
- Parte visualmente pesada senta um pouco mais baixo; centrar pela
  massa, não pela caixa.
- Diagonal a 45° lê limpa; evitar quase-acerto tipo 40°/50°.
- Duas ou três partes com sentido por ícone; quatro só quando o
  conceito pede. Silhueta reconhecível borrada (squint).
- Modificador (mais, check, x, relógio) embaixo à direita, mesmo
  tamanho e posição no conjunto todo.
- Mesma densidade visual: ícone cheio do lado de ícone vazio lê
  como duas famílias.

## Evitar

- Tom escuro só em pontinho: some no teste do tom principal.
- Tom claro em superfície clara sem parte escura tocando a borda:
  o ícone perde a forma.
- Dois matizes no tamanho pequeno; acento é da variante grande.
- Texto ou letra dentro do ícone, salvo quando o conceito é a letra.
- Encher a área viva com todo ícone: quadrado usa keyline 18.
