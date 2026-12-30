# Ícone de app e favicon

Fluxo: conceito → candidatos → crítica até 16px → ele escolhe →
export. Nunca promover candidato sozinho; ranking é conselho, a
escolha é do Arthur.

## Conceito

Do README ou de uma frase: o que o produto faz, pra quem, o verbo ou
substantivo que define. Gerar 3–5 conceitos, cada um com:

- nome e metáfora de uma frase;
- **o objeto em três palavras ou menos** — "um farol", "um arco".
  Se a descrição honesta é um arranjo ("dois chevrons sobre uma
  barra"), o conceito não está pronto: retrabalhar até nomear uma
  coisa, ou descartar;
- **massa**: o objeto desenha como silhueta cheia? Objeto que é
  naturalmente linha (compasso, estetoscópio) não tem corpo em
  escala de ícone e perde mesmo com nome perfeito;
- um único recurso dominante (figura-fundo, fechamento,
  continuidade) — empilhar esperteza desaba em 16px;
- eixo de simetria: vertical por padrão, nenhum quando o assunto é
  orgânico e simetria deformaria;
- risco em 16px: que detalhe morre primeiro.

**Distintividade**, duas comparações obrigatórias: clichês da
categoria (3–5 marcas óbvias; cada conceito difere de todas na
silhueta, não só no estilo) e glifos universais de UI (download,
play, engrenagem, pin, hambúrguer) — marca que cai num desses é
botão, não ícone de produto. Limpo e genérico é fracasso com cara
de sucesso.

## Candidatos

2–4 candidatos SVG, um por conceito ou variação deliberada, variando
silhueta entre eles. Master quadrado, glifo cheio com detalhe
recortado da massa (figura-fundo) em vez de partes soltas ao lado.
Massa manda: mirar ~15% de cobertura de tinta em 64px; abaixo de
~10% é fino demais. Glifo entre 45–64% do canvas, dentro do círculo
seguro central pra sobreviver a máscara de launcher/PWA. Sem
`<text>`, sem gradiente, sem imagem embutida, sem fonte: SVG limpo e
editável. Letra como path pode, custando legibilidade em 16px —
avisar.

Fundo: superfície que o próprio ícone renderiza (favicon, README,
GitHub) pode ter canto arredondado; alvo que aplica máscara própria
(iOS, Play, apple-touch, PWA maskable) recebe o quadrado cheio,
senão mascara duas vezes e sobra lasca transparente no canto.

## Crítica

Julgar pelo render, nunca pelo código:

```bash
python3 <skill>/scripts/render_icon.py candidato.svg --sizes 512,64,32,16 --html
```

512 pra acabamento, 64/32/16 pra sobrevivência. Pontuar com motivo
ancorado no pixel visível: lê como o assunto (estranho nomeia a
coisa?), massa, silhueta em 16px, recurso dominante, centragem
ótica, contraste no escuro, nota de distintividade. Correção é
edição cirúrgica (engrossar, abrir vão, tirar o detalhe que morre),
nunca redesenhar inteiro; teto de 3 iterações por candidato, resíduo
reportado com honestidade. Correção que passa em 16px e quebra o
recurso em 512 é regressão: reler a escada inteira.

Autocrítica tem viés: nota ancorada em fato visível, não na intenção
do código. A régua detecta quebrado, não elege o mais bonito —
gosto fica com o Arthur, apresentando todos os candidatos, inclusive
os mal pontuados.

## Export

Master aprovado vira todos os arquivos de uma vez:

```bash
python3 <skill>/scripts/export_app_icon.py icon.svg
```

Favicon ICO + SVG, apple-touch-icon, PWA 192/512 + maskable, PNG de
loja, e os trechos de HTML/manifest pra colar. Sem master aprovado,
não exportar: voltar pra conceito/candidatos.
