# Mapa de regiões

Um mapa de regiões nomeia o que está realmente visível no comp aprovado antes da produção de assets. Não é a construção da página nem a aprovação de assets.

1. Rode `scripts/design-craft comp-spec --comp <comp.png> --grid` e abra a imagem original e a imagem com grid.
2. Rode `scripts/design-craft comp-spec --schema` para ver os campos JSON. Escreva `regions.json` com um array `regions`. Cada região precisa de `id` estável, `kind`, `note` e exatamente um entre `pixelBox`, `box` normalizado ou `grid`. Use as dimensões do comp original.
3. Rode `scripts/design-craft comp-spec --comp <comp.png> --regions regions.json --inspect-map`. A saída aponta para um relatório, overlay, recortes exatos e pranchas `COMPARE` de referências mascaradas. O padrão imprime os achados; `--json` imprime o relatório completo, com os caminhos das pranchas em `comparisonSheets`.
4. Abra primeiro as pranchas de comparação para inspecionar juntos os recortes afetados, e só depois abra recortes individuais onde precisar de mais detalhe. Compare os limites com o original. Inspecione tanto pixels de primeiro plano excluídos quanto erros de geometria. Toda caixa de código sobreposta que não seja container é mascarada por inteiro, incluindo o espaço vazio dentro dela. Delimite elementos de texto separados individualmente para que a arte nos intervalos continue visível; um container descreve a extensão de layout deles e nunca substitui seus filhos. Corrija o mapa e inspecione de novo; use um diretório de saída novo a cada vez. Zero erros não certifica precisão dos recortes. Avisos de cobertura são pistas, não prova de completude.

Se o pedido terminar no mapeamento, pare com o mapa, o relatório de inspeção e os achados não resolvidos. Para continuar a construção, meça o mapa inspecionado com `comp-spec --comp <comp.png> --regions regions.json` e siga [new-work.md](new-work.md).

`--auto` gera um esqueleto de faixas horizontais, não identificação de elementos. É opcional e não substitui a autoria manual do mapa.

## Contenção

`parentId` identifica uma região envolvente com `container: true`. Pai e filhos mantêm IDs e recortes separados. Contenção nunca transfere aprovação.

## O que varia de forma independente

Divida regiões pelo que varia de forma independente: conteúdo que o site troca (fotos de ambientes, produtos, pessoas), partes móveis (qualquer coisa que um hover ou a interação assinatura mova) e estrutura (molduras, entornos, ornamentos). Uma janela com venezianas abertas dando para um cômodo corresponde a três tipos de região: a moldura como um plate com abertura transparente, o cômodo como uma região `image` por baixo dela, e cada veneziana como seu próprio plate. Regiões sobrepostas são compostas na página. `comp-spec` sinaliza uma região raster cuja nota nomeia tanto uma moldura quanto a vista para a qual ela se abre (`baked-composite`), e a revisão de plano e assets mostra isso primeiro ao usuário.

## Material pintado

Ao medir, `comp-spec` sinaliza uma região `text`, `control` ou `chrome`, incluindo containers, cujo recorte pareça pintado (`painted-pixels`: muitas cores, gradientes suaves) e a lista no resumo. A revisão de plano e assets mostra primeiro ao usuário as regiões sinalizadas e as marcadas como `codeDrawn` (material pintado que você escolheu desenhar em código). Não deixe essa captura para o usuário: se uma região é material pintado (uma figura, fotografia, superfície de metal ou papel), classifique-a como `plate`, `image` ou `texture` agora.

Recortes do comp são apenas evidência de referência, nunca assets de produção. O inspetor de mapa marca seus PNGs como derivados do comp.
