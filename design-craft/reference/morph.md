# Morph máximo e refinamento medido (padrão do Arthur)

Referência: x.com/seanaiux/status/2135845652164649394 ("Filters that morph"). Filtrar não só remove linha: conforme sobram menos resultados, cada resultado ganha espaço e morfiza em card mais rico, com detalhe aparecendo; sobreviventes deslizam pra nova posição, removidos colapsam, container anima altura junto. Limpar reverte o morph exato.

## Tese

Em produto do Arthur, morph é o padrão, não o enfeite. Isso vale também em superfície Operate (app, dashboard): o freio genérico de "movimento contido em ferramenta" não se aplica quando o brief pede continuidade máxima — e o brief do Arthur pede. Elemento que continua na tela nunca teleporta: ele viaja.

## Onde aplicar

- Listas filtráveis: filtro → saídas colapsam, sobreviventes deslizam e morfizam em card com detalhe; limpar reverte. Contador anima junto.
- Busca/command palette: campo morfiza no modal e volta; resultado selecionado morfiza na tela de destino quando der.
- Navegação: grupo colapsando/expandindo com itens viajando; troca de sidebar/rail morfizando, sem salto.
- Formulário: item adicionado/removido empurra os outros deslizando; resumo que muda anima o número, não troca seco.
- Chat: bolha nasce do composer; avatar/mascote morfiza entre estados sem trocar de tamanho nem posição.
- Mobile: navbar, sheets e troca de aba com a mesma continuidade; nada de corte seco onde der pra viajar.

## Regras

- Técnica: FLIP / View Transitions API onde couber, sem biblioteca pesada nova sem justificativa.
- Duração 300–600ms em morph de layout, ease-out com settle suave (ex. `cubic-bezier(0.16, 1, 0.3, 1)`), sem bounce nem elástico. Controle muda de estado primeiro, conteúdo acompanha. Stagger leve de cima pra baixo, teto no atraso total.
- Texto âncora não se mexe durante a transição: o que já era legível continua legível no mesmo lugar; só o detalhe novo entra/sai com fade.
- Loading sem resize: label e spinner na mesma célula (`grid-area: 1 / 1`), inativo em `opacity: 0`, largura idêntica em todo estado. Morph nunca empurra vizinho pra debaixo do cursor; hover nunca move o próprio elemento.
- Reduced motion: troca instantânea ou só opacity/cor, mantendo o feedback legível. Sem exceção.
- Morph não esconde informação: detalhe do estado expandido já era acessível antes.
- Verificação é captura de movimento (`motion-capture` do `animate.md`), normal e reduced motion. Screenshot não prova animação.

## Refinamento medido (unslop)

Tela gerada por IA não se redesenha inteira: refina uma seção por vez, com medida, na ordem cor → espaçamento → ícones. Números que valem:

- Raio aninhado: raio externo = raio interno + padding (centro compartilhado, gap uniforme no canto).
- Espaçamento mostra agrupamento: gap label→campo bem menor que gap entre grupos (referência 8 contra 32).
- Padding lateral de botão = 2× o vertical.
- Registrar as medidas usadas no relatório da tarefa.
