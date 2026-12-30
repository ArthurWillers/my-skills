# Auditoria — checker e passagem visual

Auditoria julga render em tamanho real, não markup bonito. SVG
salvo, XML válido ou screenshot redimensionado, sozinhos, não
provam nada.

## 1. Checker estrutural

```bash
python3 <skill>/scripts/validate.py icones/icons.json          # fonte do conjunto
python3 <skill>/scripts/icon_tool.py audit <svgs ou pastas>    # SVG solto/componente
python3 <skill>/scripts/icon_tool.py gallery <svgs> --neighbors <vizinhos> --out galeria.html
```

Procurar: `viewBox` quebrado, cor hardcoded fora da paleta, colisão
de `id` entre arquivos, recorte branco opaco, barra fina demais,
forma cruzando a área viva, nome fora do kebab-case, tom que não
existe na folha. Advisory é pista pra conferir contra a regra da
casa, não sentença.

## 2. Passagem visual

- Todo ícone e variante em cada tamanho de uso, **ao lado de texto
  real** (rótulo do produto, tipografia do projeto), claro e
  escuro. Conjunto: fileira da família em tamanho de uso nos dois
  temas, além das vistas rotuladas.
- Render ampliado (64px) pra achar a causa do defeito; julgamento do
  efeito é no tamanho de uso.
- **Squint**: borrar a fileira (toggle no catálogo/galeria) e
  comparar massa ótica — ícone pesado ou leve demais salta no borrão
  antes de saltar no olho.
- Teste do tom principal: esconder o corpo; o detalhe sozinho tem
  que identificar em 16px.
- Registrar condições: arquivo/versão, renderer, tamanho, tema,
  zoom. O que não foi inspecionado entra como lacuna, não como
  aprovado. Sem renderer disponível: dizer "passagem visual não
  verificada" com o comando pra abrir o catálogo.

## 3. Sintoma → correção

| Sintoma | Olhar | Corrigir |
|---|---|---|
| Parece pequeno | área visível ao lado dos irmãos | ajustar limites mantendo proporção |
| Parece fora do centro | distribuição de tinta no slot | mover pela massa, não pela caixa |
| Pesado de um lado | tinta, modificador, vãos | rebalancear silhueta e modificador |
| Filled pesado demais | limites pintados × detalhe interno | recortar só marca com sentido, deixar corpo |
| Ponto fraco/forte | pontos do mesmo papel no conjunto | igualar tamanho do ponto |
| Detalhe apertado | espaçamento e tom × vizinhos | abrir vão ou casar com a família |
| Vão fechando | distância entre bordas pintadas | encurtar parte, simplificar, abrir contorno |
| Nó escuro em junção | sobreposição e curva | tirar segmento dobrado, suavizar curva |
| Diagonal serrilhada | ângulo e densidade | comparar no tamanho de uso antes de mexer |

Correção é limitada e dentro das regras da família. Antes/depois no
mesmo renderer, tamanho, texto, fundo e zoom; reconferir irmãos que
compartilham a parte mexida. Sem comparação, reportar como não
verificado e guardar o original.

## 4. Relatório

Ordenar achado por efeito no usuário: significado enganoso, ícone
faltando e ilegibilidade antes de inconsistência e polimento. Cada
achado: ícone, sintoma observado, consequência, correção limitada.
Preferência rotulada como preferência. Sem achado: dizer "sem
achados" com o escopo e as condições conferidas.
