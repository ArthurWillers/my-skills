# Laws of UX — Heurísticas Práticas

Fonte: [lawsofux.com](https://lawsofux.com/) (Jon Yablonski). Use estes princípios psicológicos e perceptuais como guardrails objetivos de UX durante `shape`, `new-work`, `critique`, `audit`, `distill`, `layout` e `onboard` — independentemente do estilo estético.

## Interação e Esforço

- **Lei de Jakob (Jakob's Law):** Usuários passam a maior parte do tempo em outros produtos e esperam que o seu funcione da mesma forma. Reaproveite navegação, atalhos e padrões de controle familiares; inove apenas onde isso entregar valor claro.
- **Lei de Fitts (Fitts's Law):** O tempo para alcançar um alvo depende da distância e do tamanho. Deixe ações primárias grandes o bastante para acertar com segurança (alvos de toque ≥44×44px), aproxime controles relacionados e separe ações destrutivas.
- **Lei de Hick (Hick's Law):** O tempo de decisão cresce com a quantidade e a complexidade das opções. Minimize escolhas simultâneas, quebre tarefas complexas em etapas, destaque um padrão recomendado e evite menus sobrecarregados.
- **Limiar de Doherty (Doherty Threshold):** A produtividade dispara quando a resposta do sistema fica abaixo de 400ms. Mantenha interações ágeis; quando o trabalho demorar mais, mostre feedback imediato (UI otimista, skeleton, barra de progresso) para que a interface nunca pareça travada.
- **Lei de Postel (Robustez):** Seja liberal no que aceita e conservador no que entrega. Tolere formatos variados de entrada do usuário (telefones, datas, espaços, maiúsculas/minúsculas), valide com flexibilidade e retorne estados claros e previsíveis.
- **Lei de Tesler (Conservação da Complexidade):** Todo sistema tem uma complexidade irredutível que precisa ser absorvida pelo sistema ou pelo usuário. Desloque a complexidade para o código (padrões inteligentes, inferência, autoformatação) em vez de expor controles crus — sem esconder opções de que usuários avançados realmente precisam.

## Memória, Fluxo e Motivação

- **Lei de Miller e Chunking:** A memória de trabalho retém ~7 (±2) blocos por vez. Agrupe conteúdo relacionado em blocos pequenos e escaneáveis (formulários, tabelas, grupos de navegação, metadados de cards) em vez de paredes planas de itens.
- **Carga Cognitiva:** Minimize esforço mental desnecessário (poluição visual, rótulos inconsistentes, pontos focais competindo entre si) para que o usuário gaste atenção no objetivo real.
- **Efeito de Posição Serial:** Pessoas lembram melhor do primeiro e do último item de uma sequência. Coloque os itens de navegação ou ações mais importantes no início e no fim de listas e barras, e deixe os menos críticos no meio.
- **Efeito Gradiente de Meta (Goal-Gradient):** A motivação sobe conforme o usuário se aproxima de terminar. Mostre progresso concreto (etapas restantes, estado de conclusão) e dê sensação inicial de avanço em fluxos de múltiplas etapas.
- **Efeito Zeigarnik:** Tarefas incompletas permanecem salientes na memória. Use indicadores claros de progresso, estados de rascunho e checklists para ajudar o usuário a retomar de onde parou sem incomodar.
- **Regra Pico-Fim (Peak-End):** Usuários julgam uma experiência principalmente pelo pico emocional e pelo desfecho. Dê atenção extra ao momento de maior peso (checkout, publicação, confirmação destrutiva) e ao estado de conclusão/confirmação.

## Percepção Visual (Gestalt)

- **Lei da Proximidade:** Elementos colocados próximos são percebidos como relacionados. Use espaçamento mais justo dentro de um grupo e mais amplo entre grupos (mais espaço acima de um título do que abaixo dele).
- **Lei da Similaridade:** Elementos que compartilham traços visuais (cor, forma, tamanho, tipografia) são lidos como parte do mesmo grupo ou função. Mantenha affordances interativas visualmente consistentes e distintas de rótulos estáticos.
- **Lei da Região Comum:** Elementos dentro de uma fronteira compartilhada (card, painel, fundo sutil) são lidos como uma única unidade. Use fronteiras com moderação para que regiões esclareçam a estrutura em vez de adicionar ruído de caixas.
- **Lei da Conectividade Uniforme:** Elementos ligados visualmente (linhas, conectores, destaques combinando, containers) são percebidos como mais relacionados que elementos soltos. Use conectores explícitos para fluxos, linhas do tempo e relações pai-filho.
- **Lei de Prägnanz:** Pessoas interpretam visuais complexos da forma mais simples possível. Prefira geometria limpa e inequívoca e hierarquia clara a quebra-cabeças visuais intricados.
- **Efeito Von Restorff (Isolamento):** Entre itens semelhantes, o visualmente distinto se destaca e é lembrado. Reserve alto contraste visual para a única ação primária ou alerta crítico — se tudo está destacado, nada se destaca.

## Simplicidade e Julgamento

- **Efeito Estética-Usabilidade:** Usuários percebem interfaces visualmente polidas como mais fáceis de usar e perdoam atritos menores — mas acabamento nunca substitui usabilidade quebrada ou funcionalidade ausente.
- **Navalha de Occam:** Entre layouts ou fluxos concorrentes que resolvem o mesmo problema igualmente bem, escolha o que tem menos elementos e suposições.
- **Princípio de Pareto (80/20):** A maior parte do valor para o usuário vem de uma pequena fração das funcionalidades. Priorize os 20% centrais das tarefas no layout e na navegação primária; guarde controles raros de casos de borda em menus secundários.
- **Lei de Parkinson:** Tarefas se expandem para preencher o tempo disponível. Corte etapas desnecessárias, pré-preencha dados conhecidos e mantenha formulários e fluxos tão curtos quanto a tarefa permitir.
