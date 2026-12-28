> **Contexto adicional necessário**: restrições de performance.

Use motion para explicar estado, relação e hierarquia, ou para criar um momento autoral que a superfície conquistou. Decoração sem propósito é dívida de animação.

A tese padrão é morph máximo — veja [morph.md](morph.md), que sobrescreve freios genéricos de motion no modo Operate.

---

## Modo de visita

- **Persuade + Experience:** o motion pode carregar a voz. Prefira uma sequência focal bem ensaiada a revelações repetidas de seção.
- **Operate + Read:** siga [morph.md](morph.md) (morph perceptível de 250–450 ms em mudanças rastreadas de estado/layout; o único freio é motion sem função). Sem coreografia decorativa de carregamento de página.
- **Nativo (`ios` / `android` / `adaptive`):** siga a seção de Motion de [ios.md](ios.md) ou [android.md](android.md), incluindo o comportamento de Reduce Motion da plataforma. Não aplique as ferramentas web abaixo.

## Encontre o papel do motion

Inspecione a linguagem de motion existente, os estados de interação, os dispositivos alvo e o orçamento de performance. Encontre apenas os lugares onde o motion vai:

- acusar recebimento de uma ação;
- tornar legível uma mudança de estado ou relação espacial;
- preservar continuidade durante navegação ou mudança de layout;
- direcionar atenção num momento significativo;
- materializar o mundo visual escolhido.

Pergunte apenas quando uma restrição concreta não puder ser inferida. Não anime uma área estática só porque ela existe.

## Defina a tese de motion

Escreva um plano curto antes de implementar. Complete esta frase antes de escolher uma curva de easing:

> Quando a pessoa ___, o ___ se move de ___ para ___ porque ___, deixando ___ visível.

- **Momento focal:** a única sequência ou interação que merece autoria, se houver.
- **Âncora:** o que fica parado enquanto o resto muda (título, avatar, item selecionado ou controle).
- **Continuidade:** as mudanças de estado, layout ou navegação que precisam de explicação.
- **Feedback:** os controles e resultados que precisam de confirmação.
- **Saída:** como a pessoa reverte, dispensa, corrige ou repete a ação.
- **Orçamento:** quais efeitos podem ser caros e com que frequência rodam.

Use um movimento principal por batida; adicione motion de apoio apenas quando ele explicar direção, contato, hierarquia ou conclusão, e deixe o resultado assentar antes de iniciar a próxima ação. Rode o **Swap test** e o **Freeze test** (`0%`, `35%`, `70%`, `100%`) de [shape.md](shape.md#phase-2-resolve-the-design-direction) antes de codar.

O momento focal precisa nascer deste produto e conceito de superfície. Um fade-and-rise genérico, hover lift, camada de parallax ou scroll reveal não é uma tese.

## Escolha o material pelo significado

Transform e opacity são bases confiáveis, não a paleta inteira. Escolha propriedades pelo que a transição comunica:

- **Continuidade e relação:** motion de elemento compartilhado, transforms estilo FLIP, view transitions ou deslocamento espacial deliberado.
- **Foco e profundidade:** blur limitado, filter, backdrop, mudanças de luz ou sombra.
- **Revelação e composição:** máscaras, clip paths, recorte ou oclusão controlada.
- **Material e energia:** cor, posição de gradiente, textura, distorção ou efeitos de shader quando o mundo visual e o runtime suportarem.
- **Estado e feedback:** a menor mudança que torne causa e resultado inconfundíveis.

Não empilhe técnicas por espetáculo. Uma ideia material forte, levada pela sequência focal e por estados de apoio discretos, costuma bastar.

Stagger entre irmãos faz sentido quando uma lista aparece como lista. Limite o atraso total, e nunca reinterprete cada seção rolada como uma lista com stagger.

## Timing e easing

Use a tabela unificada de timing e easing em [morph.md](morph.md#timing--easing) (morph perceptível principal `250–450 ms`, press `90–150 ms`, ícone/cor `160–240 ms`, label roll `240–280 ms`, seguidor de hover `200–320 ms`, aba/painel `350–550 ms`, desdobramento de objeto `480–780 ms`, pausa de leitura `0.8–2.5 s`).

Comece com `cubic-bezier(0.22, 0.8, 0.2, 1)` (ou `cubic-bezier(0.16, 1, 0.3, 1)`) para um assentamento confiante e `cubic-bezier(0.4, 0, 0.2, 1)` para trocas locais. Mantenha overshoot raro e apenas no elemento portador (nunca no glifo do texto); se parecer emborrachado, remova o overshoot primeiro. Se o motion parecer lento, corte tempo morto antes de acelerar. Saídas são mais rápidas que entradas. Stagger de `25–45 ms` por item de lista (teto `~200–250 ms`) e `45–85 ms` entre camadas estruturais relacionadas. Feedback longo parece latência.

## Hover

Motion de hover nunca move um vizinho nem rouba seu alvo de ponteiro. Mantenha o elemento sob hover parado e deixe um filho carregar o movimento (`.card:hover .card-surface { transform: translateY(-2px) }`). Um elemento que se move sozinho escorrega debaixo do ponteiro perto da borda e pisca. Para pré-visualizações de linha/lista, deixe um único destaque arredondado seguir a linha apontada interpolando posição e tamanho a partir dos seus limites atuais, atualizando o contraste de primeiro plano ao passar e restaurando a linha selecionada ao sair. Pré-visualizações opcionais esperam o ponteiro assentar: para uma revelação em CSS, coloque `transition-delay` apenas no estado de hover, para que a saída não atrase.

## Implemente para o runtime

- Use transições CSS e keyframes para estados declarativos e sequências limitadas.
- Use Web Animations API ou a biblioteca de motion já existente no projeto para interrupção, sequenciamento e valores dinâmicos.
- Use View Transitions ou técnicas de elemento compartilhado quando continuidade entre estados for o ponto central.
- Use motion guiado por rolagem apenas quando a própria relação de rolagem carregar significado, com um fallback robusto.
- Não adicione uma dependência para um efeito que a stack existente expressa de forma limpa.

Mantenha o conteúdo visível no estado padrão para que scripts com falha não escondam a página. Evite animar casualmente propriedades que disparam layout como `width`, `height`, `top`, `left` e margins; use FLIP, transforms ou técnicas de grid quando apropriado. Limite trabalho de blur, filter, sombra, canvas e shader a regiões isoladas. Aplique `will-change` apenas durante animação conhecida. Meça nos viewports e dispositivos alvo em vez de assumir que transform significa rápido.

## Acessibilidade e controle

Respeite preferências de autoplay e som. Qualquer loop não essencial deve parar quando estiver fora da tela ou oculto.

Toda animação web precisa de um caminho `prefers-reduced-motion` com visão estática, legível e navegação manual. Remova ou reduza deslocamento espacial preservando transições de opacidade, cor e estado que carregam significado. Autoplay ou loops não essenciais nunca devem brigar com a exploração manual. Movimento reduzido significa animações em menor quantidade e mais suaves, não desligar todo motion; feedback que confirma uma ação precisa continuar legível.

## Verifique

Assista ao motion implementado **sem som, no tamanho real de entrega** — capturas de tela sozinhas nunca aprovam motion. Inspecione os frames de **repouso, contato, meio do caminho, assentado, expandido, dispensado e fronteira de loop**; sobreposição, corte acidental e resets visíveis são falhas.

Na web, capture o motion implementado antes de chamá-lo de suave. Use o verbo interno de medição da skill (não um comando separado do usuário), uma vez normal e uma vez com movimento reduzido, com a mesma URL, interação e região:

```sh
scripts/design-craft motion-capture '<url>' --click '<selector>' --region '<region-selector>' --out-dir .impeccable/review/motion/normal
scripts/design-craft motion-capture '<url>' --click '<selector>' --region '<region-selector>' --reduced-motion --out-dir .impeccable/review/motion/reduced
```

Para teclado ou interações em múltiplos passos, passe `--steps <json-file>` em vez de `--click`, como `[{"click":"#toggle"},{"press":"Enter"}]`; os passos são click, hover, press (teclas de navegação) e wait (milissegundos). Capture cada entrada e saída separadamente: para uma saída, `--setup <json-file>` executa o mesmo tipo de passos e deixa assentar antes do primeiro frame, como abrir o painel cujo fechamento está em revisão. Os pontos fixos de captura são antes, primeiro animado, intermediários igualmente espaçados, último animado e assentado. Inspecione os PNGs de frames, `filmstrip.png` e `report.json` de cada diretório antes de enviar: evidência em branco, região errada, desatualizada ou ausente exige nova captura. As limitações do relatório são verificações não medidas, não um resultado limpo. Nunca julgue motion por um único elemento ou uma única captura de tela.

Dispare o `design-craft-motion-reviewer` incluído em sessão limpa (`design_craft_motion_reviewer` no Codex; `/design-craft-motion-reviewer` no Grok Build; no GitHub Copilot diga "Use the design-craft-motion-reviewer agent"), sem histórico de conversa bifurcado. Passe o pedido original, a tese de motion acima, ambos os diretórios de captura (mais capturas de entrada e saída quando aplicável), regras de motion do DESIGN.md se houver, e o caminho de referência do craft-floor. O revisor não tem navegador e avalia apenas a evidência fornecida. Nunca leia a definição do agente antes de dispará-lo; o harness carrega. Aguarde com um único timeout longo; verifique um retorno começando pelo veredito com `continuity`, `craft`, `reduced_motion`, `material_fixes` e `keep`. Redispare uma vez com o mesmo pacote se o retorno vier vazio ou incompleto. Apenas quando o harness não tiver suporte a subagentes, execute uma passada limpa separada a partir de [degraded/motion-reviewer.md](degraded/motion-reviewer.md) e informe a substituição ao finalizar.

Aja conforme o veredito. **recapture:** corrija a evidência apontada e peça uma revisão completa; evidência inválida não sustenta veredito. **fix:** aplique as correções materiais ordenadas num único lote, recapture o modo normal e o reduzido nos mesmos arquivos e continue o mesmo revisor para uma passada de veredito classificando cada correção como resolvida, parcial ou não resolvida. Sem continuação, passe os achados anteriores e as novas capturas para um revisor novo. **ship:** reporte essa palavra no escopo que o revisor de fato verificou. No máximo duas rodadas (revisão inicial e veredito pós-correção); pare se uma rodada não resolver nada. Reporte correções restantes ou evidências faltantes com honestidade ao atingir o teto; nunca transforme um veredito parcial ou não resolvido numa alegação de suavidade.

- O motion focal é específico ao mundo visual e à superfície escolhidos.
- Toda animação de apoio explica feedback, estado ou relação.
- Interrupção e cliques rápidos repetidos partem do estado visível atual e cancelam timers/callbacks antigos; cancelamento de ponteiro funciona de forma limpa.
- Fechar painéis/pickers devolve o foco ao gatilho sem salto de layout, seleção perdida ou reabertura acidental.
- Em dashboards, o filtro/controle anima antes de o gráfico/dados atualizar.
- Caminhos de desktop, mobile e teclado continuam utilizáveis.
- O caminho `prefers-reduced-motion` entrega uma visão estática e legível com navegação manual sem apagar feedback ou mudanças de estado significativas.
- Efeitos caros mantêm fluidez no dispositivo alvo.
- Remover uma animação perderia significado ou caráter autoral, não apenas decoração.

Quando o motion conquistar seu lugar, passe para `/design-craft polish` para a passada final.
