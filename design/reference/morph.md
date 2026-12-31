# Morph, Microinterações e Refinamento Medido

## Tese

**Morph é o padrão, não decoração.** Toda mudança de estado que o usuário acompanha precisa ser lida como o mesmo elemento se transformando, nunca um corte seco. Um elemento que permanece na tela viaja; nunca se teletransporta.

Vale para todo modo — incluindo **Operate**. Não existe freio genérico contra motion em ferramentas operacionais; **o único freio é função**: motion que não comunica origem, destino nem mudança sai fora.

## Padrões de Morph

| Padrão | Comportamento | Técnica | Quando NÃO usar |
|---|---|---|---|
| **Elemento compartilhado** | Card vira página, item de lista vira painel de detalhe, miniatura vira lightbox — o mesmo elemento interpola posição, tamanho e raio. | View Transitions API (`startViewTransition` + `view-transition-name`) ou FLIP (`getBoundingClientRect` + WAAPI/lib de motion). | Trocas de contexto sem relação (ex.: navegação global para outra seção) ou troca completa de workspace. |
| **Filtro com morph** (`x.com/seanaiux/status/2135845652164649394`) | Linhas removidas colapsam, sobreviventes deslizam para o lugar e podem se expandir em cards mais ricos conforme sobram menos; o container anima altura; limpar reverte pelo mesmo caminho. | FLIP nos sobreviventes + `grid-template-rows: 0fr → 1fr` (ou altura medida); mantenha o texto âncora parado enquanto detalhes extras fazem fade. | Listas virtualizadas com milhares de linhas onde a maioria dos nós sai do viewport de uma vez (anime o contador + fade curto). |
| **Aba deslizante** | O indicador ativo desliza entre abas em vez de piscar. | Indicador único animado via `transform` (`translateX`/`scaleX` ou `layoutId`/FLIP). | Abas que disparam recarregamento completo da página desmontando o shell. |
| **Colapso ao excluir** | Item excluído encolhe em altura e opacidade, puxando os vizinhos suavemente, com **Desfazer (Undo)**; nunca desaparece instantaneamente. | `opacity: 0` + `grid-template-rows: 1fr → 0fr` (ou altura/margem medida) antes de desmontar. | Exclusão em massa de dezenas de itens de uma vez (colapse o bloco ou fade curto + atualização de contador). |
| **Rolling numbers** | Valores que mudam (filtro, edição, cálculo, atualização ao vivo) rolam os dígitos em vez de trocar o texto a seco. | Colunas de dígitos com `tabular-nums` rolando via `translateY` dentro de uma caixa mascarada (um único valor de progresso para ambas as linhas de base); anime só os dígitos alterados. | Métricas estáticas de landing page contando `0→N` ao rolar (**B7** em `tells.md`), ou atualizações >5/s. |
| **Entrada escalonada** | Itens de lista/grid entram em cascata curta de cima para baixo, não em um bloco chapado. | Atraso incremental de 25–45 ms por item (teto ~200–250 ms), ou 45–85 ms entre camadas estruturais relacionadas. | Re-renders rotineiros, paginação rápida ou fade-ups repetidos de seções de marketing (**B7**). |

## Timing e Easing

Fonte única de verdade para durações e curvas de UI em todo o `design`. Ajuste à distância e à consequência, mantendo transições acompanhadas observáveis (**estado final certo com salto instantâneo é bug**).

| Papel | Duração inicial | Comportamento |
|---|---:|---|
| Resposta de pressão (`:active`) | `90–150 ms` | Pequena compressão local ou escurecimento ancorado no contato |
| Feedback de ícone ou cor | `160–240 ms` | Interpolação contínua, sem flash |
| Troca de rótulo / texto rolling | `240–280 ms` | Rótulo antigo sobe enquanto o novo entra por baixo; botão/card ficam parados |
| Destaque de hover (seguidor de linha) | `200–320 ms` | Redireciona suavemente a partir dos limites atuais |
| Controle interrompível / reversível (toggle, drag, fechar painel, cancelar) | `~250 ms` (spring, `bounce: 0`) | Mantém velocidade e só inverte a direção (easing para morto e reinicia do zero); bounce segue proibido em UI rotineira e easing continua no não interrompível (entrada de tela, morph de layout, fade) |
| Morph perceptível (aba deslizante, colapso, reflow de filtro, elemento compartilhado) | `250–450 ms` | Padrão central (`250–300 ms` trajeto curto, `300–450 ms` trajeto maior) |
| Troca de aba / painel (multicamada) | `350–550 ms` | Âncora compartilhada e deslocamento contido |
| Desdobramento / remontagem de objeto ou morph focal em tela cheia | `480–780 ms` | Preserva conexões físicas e alinhamento de bordas |
| Tempo de leitura (hold) | `0.8–2.5 s` | Estenda para decisões ou texto longo (toasts ficam `4–6 s`) |

- **Curvas:** comece com `cubic-bezier(0.22, 0.8, 0.2, 1)` para um assentamento firme (junto com `cubic-bezier(0.16, 1, 0.3, 1)` para chegadas de morph com desaceleração rápida) e `cubic-bezier(0.4, 0, 0.2, 1)` para substituições locais. Saída mais rápida que entrada.
- **Overshoot e ritmo:** overshoot continua raro e proibido em UI rotineira (**E9** em `tells.md`). Se o movimento parecer borrachudo, **remova o overshoot primeiro**. Se parecer lento, **corte tempo morto antes de acelerar**. Quando o overshoot for merecido, aplique apenas ao **carrier/container — nunca ao glifo do texto**.
- **Cadência e dashboards:** um movimento principal por batida; motion de apoio só quando explica direção, contato, hierarquia ou conclusão. Deixe o resultado assentar antes da próxima ação. Em dashboards, **anime o filtro/controle antes de atualizar o gráfico** ("o controle vira primeiro, o conteúdo acompanha").

## Regras

- **Verifique assistindo, não por screenshots:** assista às transições em velocidade normal no tamanho final, sem som (`motion-capture` em `animate.md`, normal + reduzido). Cheque frames de **repouso, contato, ponto médio, assentado, expandido, dispensado e fronteira de loop**. Sobreposição, recorte acidental e resets visíveis são falhas.
- **Reduced motion:** `prefers-reduced-motion: reduce` entrega uma visão estática legível com navegação manual (fade curto de `100–150 ms` ou troca direta de estado/cor) sem quebrar o estado final nem apagar feedback. Sem exceções.
- **Estabilidade:** texto âncora fica parado durante o morph (só o detalhe novo faz fade); loading nunca redimensiona (`grid-area: 1 / 1`, inativo em `opacity: 0`, largura fixa); morph nunca empurra um vizinho para baixo do ponteiro; hover nunca move o próprio elemento sob hover; morph nunca esconde informação que já não estivesse acessível.

## Rótulos e Números Rolling Mascarados

- Meça as duas strings e faça o recorte nos limites do rótulo incluindo ascendentes e descendentes (dê a cada linha sua própria máscara em copy multilinha).
- Reserve uma largura estável para que botão, ícone adjacente, card e tela fiquem parados.
- Conduza ambas as linhas de base a partir de um **único valor de progresso** (o antigo sobe para fora enquanto o novo entra por baixo).
- Para números, use `tabular-nums`, preserve separadores e unidades, reserve o estado mais largo esperado do valor principal e anime apenas os dígitos que mudaram. Não role rótulos de apoio quando só o valor muda.

## Estados de Interação, Interrupção e Mecânica

- **Estados completos:** especifique `idle`, `focus`, `hover`, `pressed`, `changing`, `settled`, `cancelled` e `error` — apenas os estados que a superfície realmente usa. Todo painel alcançável tem conteúdo e uma saída clara.
- **Interrupção e fechamento:** uma animação interrompida parte do estado visível atual e cancela timers e callbacks obsoletos; em controles reversíveis no meio do movimento (toggle, drag, fechar painel, cancelar), faça isso com **spring sem bounce** (`~250 ms`, `bounce: 0`) para preservar velocidade em vez de reiniciar com easing (ver tabela em *Timing e Easing*). Cliques repetidos rápidos nunca deixam a UI presa entre painéis. Fechar um painel ou picker é estado de primeira classe: devolva o foco ao gatilho, evite salto de layout, evite seleção acidental de texto e nunca reabra sozinho.
- **Ativação e feedback:** escolha uma resposta expressiva por ativação — não empilhe bounce, glow, ripple e rolling de rótulo em todo botão. Coloque o feedback perto da ação, mantenha a largura original do botão, mostre sucesso real só depois que a operação concluir e ofereça **Desfazer (Undo)** quando couber.
- **Destaque de hover (seguidor de linha):** use um único destaque arredondado que interpola posição e tamanho a partir dos seus limites atuais, atualizando o contraste do primeiro plano ao passar e restaurando a linha selecionada ao sair.
- **Continuidade de navegação:** mantenha uma âncora parada (título, avatar ou item selecionado), revele o destino a partir do controle que o causou e mantenha superfícies não relacionadas estáveis.

## Microinterações

Padrões já cobertos acima (elemento compartilhado/card expansível, filtro com morph, aba deslizante, colapso ao excluir, rolling numbers, entrada escalonada, loading sem redimensionamento) seguem **Padrões de Morph**.

| Microinteração | Comportamento | Duração / curva | Quando usar |
|---|---|---|---|
| **Triângulo seguro de submenu** | Mantém o submenu aberto enquanto o ponteiro se move na diagonal dentro do corredor triangular em direção a ele; troca de item só quando o ponteiro para ou sai. | Atraso de intenção ~150–300 ms; abertura 150–200 ms `ease-out`. | Menus em cascata, dropdowns aninhados, mega-menus. |
| **Segurar para excluir** | Segurar preenche o botão até disparar; soltar antes cancela e esvazia rápido. Confirmação sem modal (+ equivalente de teclado). | Preenchimento ~2 s `linear`; esvaziamento ao soltar ~200 ms `ease-out`. | Ações destrutivas frequentes ou compactas onde um modal quebra o fluxo. |
| **Cantos concêntricos** | `raio interno = raio externo − padding` (centro compartilhado, folga uniforme no canto). | Estático (ou interpolado durante o morph). | Qualquer elemento arredondado aninhado dentro de outro. |
| **Feedback imediato de pressão** | Estado `:active` visível (`scale(0.97–0.98)` ou escurecimento de superfície) confirmando toque/clique. | `90–150 ms` `ease-out` (ancorado no contato). | Todo botão, chip, linha clicável e controle tátil. |
| **Revelação no hover sem mover layout** | Ações secundárias surgem em fade dentro de espaço reservado ou sobreposto sem deslocar texto nem altura da linha (+ equivalente de toque/teclado). | 120–180 ms `ease-out` (sem atraso na saída). | Linhas de tabela, listas densas, cards com ações secundárias. |
| **Anel de foco customizado** | Anel `:focus-visible` intencional na cor do tema com `outline-offset` consistente, substituindo o padrão do navegador. | 100–150 ms `ease-out` (ou instantâneo). | Todo elemento focável. |
| **Skeleton compatível com o conteúdo** | Espelha exatamente colunas, proporções e altura do conteúdo real; faz crossfade com zero CLS. | Shimmer 1.4–1.8 s `linear` (estático em reduced); troca 200–250 ms `ease-out`. | Blocos assíncronos, listas, tabelas e cards. |
| **Toast não intrusivo** | Nunca rouba foco (`aria-live="polite"`), pausa em hover/foco, dispensa sozinho, inclui **Desfazer (Undo)** quando reversível. | Entrada 250–300 ms `ease-out`; saída 180–220 ms `ease-in`; permanência 4–6 s. | Confirmações de ação (nunca erros críticos). |
| **Som de interface contido** | Desligado por padrão, ligado só por escolha do usuário. Só sinal com significado (salvou, erro, aprovação pendente, timer terminou) — nunca clique, tecla ou navegação. Tema sonoro próprio, curto e baixo; som nunca é o único aviso nem substitui notificação de verdade (tela bloqueada mata o áudio). | Cues de ~50–300 ms, sem repetição em rajada. | Confirmação de ação importante em app de uso diário. |
| **Validar no blur** | Fica silencioso na primeira digitação; valida em `onBlur`, mostra erro específico ao lado do campo, revalida ao vivo assim que o usuário edita para corrigir. | Entrada do erro 180–220 ms `ease-out`. | Formulários (cadastro, edição, checkout, configurações). |
| **Estado vazio acionável** | Explica por que está vazio e oferece o próximo CTA (criar/importar/limpar filtro), nunca um "Nenhum item" seco. | Entrada 200–250 ms `ease-out`. | Tabelas vazias, listas, caixas de entrada, buscas sem resultado. |
| **Elevação no drag e zona de soltura** | O drag segue o ponteiro diretamente (pointer capture, faixa limitada, tratamento de cancelamento); o item sobe com sombra + `scale(1.02)`; a zona de soltura mostra placeholder/linha clara. Easing roda **apenas ao soltar**, mais alternativa por teclado. | Pegada 150–200 ms `ease-out`; assentamento ao soltar 250–300 ms `cubic-bezier(0.22, 0.8, 0.2, 1)`. | Listas reordenáveis, quadros kanban, upload arrastar-e-soltar. |
| **Zoom/expansão ancorado na origem** | `transform-origin` ancorado no gatilho ou ponto de toque, nunca no centro da tela. | 250–350 ms `cubic-bezier(0.16, 1, 0.3, 1)` (saída ~200 ms). | Menus de contexto, popovers, lightboxes, previews ancorados. |
| **Tarefa em segundo plano** | Upload/processamento longo continua sem prender a pessoa na tela de espera: painel ou indicador persistente com progresso, acompanhar e cancelar, e aviso ao terminar. A tela de origem volta a ser usável na hora. | Indicador entra/sai com fade 180–220 ms; progresso atualiza sem roubar foco. | Upload, importação, exportação, processamento em lote. |
| **Imagem borrada que afia** | Placeholder compacto e borrado da própria imagem aparece instantaneamente no espaço reservado e faz crossfade para a imagem real ao carregar. Nunca caixa vazia nem salto de layout. | Crossfade 200–300 ms `ease-out` ao concluir o carregamento. | Fotos e capas em listas, galerias e cartões. |

## Refinamento Medido (Unslop)

Refine uma seção por vez na ordem: **cor → espaçamento → ícones**, registrando números computados. Os valores iniciais abaixo são linhas de base ajustáveis para um card compacto (`344–400 px` de largura); um brief ou referência aprovada sempre vence.

| Elemento | Faixa inicial | Regra |
|---|---|---|
| Padding externo | `20–28 px` | Alinhe cabeçalho, conteúdo e controles em bordas compartilhadas |
| Itens relacionados | `6–12 px` | Mantenha rótulo→campo muito mais justo que o vão entre grupos (ref. `8 px` vs `32 px`) |
| Seções | `16–28 px` | Use espaço antes de adicionar linhas ou painéis aninhados |
| Texto de apoio | `13–15 px` | Legível no tamanho final |
| Texto de ação e corpo | `15–17 px` | Peso medium/semibold para ações; padding horizontal do botão = `2×` padding vertical |
| Título | `20–28 px` | Papel distinto acima dos metadados |
| Valor principal | `34–48 px` | `tabular-nums`; reserve o estado mais largo esperado |
| Avatar | `28–36 px` | Alinhamento óptico com o texto vizinho |
| Ícone (preenchido) | `≥18 px` listas / `≥22 px` nav | Siga a regra de ícone preenchido em `craft-floor.md` (nunca outline fino) |
| Alvo de toque | `≥44×44 px` | Expanda a área de toque sem inflar o glifo |
