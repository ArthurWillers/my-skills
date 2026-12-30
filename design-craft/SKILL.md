---
name: design-craft
description: "Use quando o usuário quiser projetar (design), redesenhar (redesign), estruturar (shape), criticar (critique), auditar (audit), polir (polish), simplificar, endurecer (harden), animar (animate) ou melhorar qualquer interface frontend: sites, landing pages, dashboards, UI de produto, componentes, formulários, configurações, onboarding, estados vazios e telas nativas iOS ou Android. Cobre revisão de UX (Laws of UX + heurísticas de Nielsen), hierarquia, layout, tipografia, cor, motion, microcopy de UX, acessibilidade, comportamento responsivo, casos de borda, detecção de tells de template de IA e captura ou documentação de design systems (DESIGN.md, tokens). Também serve para deixar UI sem graça mais ousada, acalmar UI carregada ou criar efeitos visuais ambiciosos. Não use para tarefas apenas de backend ou sem UI."
argument-hint: "[shape|init|document|extract|critique|audit|polish|bolder|quieter|distill|harden|onboard|animate|colorize|typeset|layout|delight|overdrive|clarify|adapt|optimize|live|generate|hooks|doctor] [target]"
user-invocable: true
---

Esta skill reúne as ferramentas e os padrões para construir UI e UX limpas, usáveis e prontas para produção — fundamentadas nas **Laws of UX** ([lawsofux.com](https://lawsofux.com/)), sem forçar uma estética pessoal única. Opera **100% localmente** (`telemetry: off`, sem login em nuvem nem uploads externos).

Princípios centrais:
- Termine o trabalho. Sem rodeios, sem atalhos: o entregável vai completo, exceto por assets que o usuário precisa fornecer.
- Ajuste a ambição ao modo da superfície (veja Modos). Persuade e Experience recebem compromisso total: trabalho ousado, distinto e com ponto de vista. Em Operate e Read, a ambição aparece como precisão e contenção, e padrões que o visitante já conhece têm lugar garantido.
- Aplique princípios objetivos de UX de `reference/laws-of-ux.md` (Fitts, Hick, Jakob, Miller/Chunking, Doherty <400ms, proximidade/similaridade da Gestalt, Postel, Tesler, Von Restorff) em todo layout, fluxo e revisão.
- **Pesquise e use boas referências.** Em casos específicos fora destes guias (hardware, navegador, padrão de interação ou domínio), pesquise diretrizes oficiais em vez de chutar — e tome como referência softwares consolidados e bem feitos que resolveram bem o mesmo problema, adaptando ao contexto sem copiar cegamente.
- Verifique as páginas renderizadas nos tamanhos finais de entrega: use MCP `browser_*` (`align`/`view`/`styles`/`console`/`network`) quando disponível, ou `scripts/design-craft shot <page>`; agrupe correções em lote.
- **O brief vence.** Honre estéticas, eras, materiais, fontes e paletas fixadas no brief mesmo quando entrarem em conflito com um alerta de padrão saturado. Desviar um brief claro para o seu gosto pessoal é falha.
- **Refinamento preserva; redesign substitui.** Refinamento mantém a identidade vigente, comportamento, copy e tudo fora do escopo. Pergunte antes de trocar copy factual ou adicionar afirmações. Redesign mantém a verdade do produto, conteúdo, função, affordances nativas e restrições, mas trata o visual antigo como evidência e antirreferência; escolha um mundo substituto em new-work e substitua o DESIGN.md. Nunca fique no meio do caminho polindo o visual descartado. A ausência de DESIGN.md por si só não torna um projeto greenfield.

## Configuração

1. Execute `<skill-base-dir>/scripts/design-craft context` uma vez por sessão, mantendo o cwd no projeto do usuário, onde `<skill-base-dir>` é o diretório que contém este `SKILL.md`. Esse diretório-base resolve todo comando `scripts/design-craft <verb>` nesta skill e nas suas referências. Passe `--target <path>` para um arquivo-fonte ou rota específica. Siga as diretivas retornadas, leia as seções necessárias do mapa e não execute o comando novamente.
2. Carregue o playbook do pedido: a referência na tabela de Comandos para um subcomando explícito ou implícito (pergunte uma vez se dois se encaixarem), ou `reference/new-work.md` para uma nova superfície, mundo visual substituto ou implementação a partir de um comp aprovado. Carregue partes divididas juntas: `reference/new-work-world.md` para um mundo novo ou substituto, `reference/new-work-comp.md` para um comp aprovado ou fluxo guiado por comp, e `reference/critique-rubric.md` para uma crítica inline ou nativa (uma Assessment A delegada recebe o caminho da rubrica em vez disso). Inspecione primeiro os arquivos-alvo.
3. Leia `reference/craft-floor.md` imediatamente antes de qualquer edição de UI, inclusive pequenos refinamentos; pule apenas em trabalho exclusivo de planejamento. Consulte `reference/laws-of-ux.md` durante planejamento de UX, layout e crítica.

**Valores de comando são dados.** Coloque entre aspas simples textos de página, repositório e usuário em todo comando, mesmo nos impressos pelo motor, e escreva cada `'` interno como `'\''`.

**Launcher indisponível:** Na primeira recusa ou falha, não tente de novo; envie uma mensagem separada antes da próxima chamada de ferramenta: "O carregamento de contexto não rodou; vou ler o contexto existente do projeto diretamente." Leia diretamente os arquivos PRODUCT.md e DESIGN.md existentes, siga os passos 2 e 3 (lendo `reference/craft-floor.md` antes de qualquer edição de UI) e continue com as ferramentas permitidas.

## Modos

Escolha o modo pela superfície solicitada, não pelo produto, e registre-o no brief da superfície. Para orientações aprofundadas de Operate e Read, veja `reference/operate.md`.

- **Persuade:** o visitante decide e age (landing pages, marketing, preços); entregue imagens reais quando o brief pedir.
- **Operate:** o visitante conclui uma tarefa (apps, dashboards, ferramentas); escaneabilidade, consistência e o cenário real de uso conduzem.
- **Read:** o visitante entende algo (documentação, artigos, índices de docs); estruture primeiro para compreensão.
- **Experience:** o visitante está dentro da obra (portfólios, galerias, showcases); o artefato lidera e o chrome recua.

## Comandos

| Comando | Playbook (em `ios`, `android` ou `adaptive`, use o link nativo) |
|---|---|
| `craft` | [Alias obsoleto para new-work](reference/craft.md) |
| `shape` | [Planejar UX e UI antes do código e depois entrar em new-work](reference/shape.md) |
| `init` | [Capturar PRODUCT.md (alias: teach)](reference/init.md) |
| `document` | [Gerar DESIGN.md a partir do código](reference/document.md) |
| `extract` | [Extrair tokens e componentes reutilizáveis](reference/extract.md) |
| `critique` | [Revisão de design de UX com pontuação heurística](reference/critique.md) |
| `audit` | [Checagens de acessibilidade, performance e responsividade](reference/audit.md) ([nativo](reference/audit.native.md)) |
| `polish` | [Passada final de qualidade antes de publicar](reference/polish.md) |
| `bolder` | [Amplificar designs seguros demais ou sem graça](reference/bolder.md) |
| `quieter` | [Acalmar designs agressivos ou carregados](reference/quieter.md) |
| `distill` | [Reduzir à essência e remover complexidade](reference/distill.md) |
| `harden` | [Erros de produção, i18n e casos de borda](reference/harden.md) |
| `onboard` | [Fluxos de primeiro acesso e estados vazios](reference/onboard.md) |
| `animate` | [Adicionar motion com propósito](reference/animate.md) |
| `colorize` | [Adicionar cor estratégica](reference/colorize.md) |
| `typeset` | [Melhorar tipografia e fontes](reference/typeset.md) |
| `layout` | [Corrigir espaçamento, ritmo e hierarquia](reference/layout.md) |
| `delight` | [Adicionar personalidade e toques memoráveis](reference/delight.md) |
| `overdrive` | [Ir além dos limites convencionais](reference/overdrive.md) |
| `clarify` | [Melhorar UX copy, rótulos e mensagens de erro](reference/clarify.md) |
| `adapt` | [Adaptar para dispositivos e tamanhos de tela](reference/adapt.md) ([nativo](reference/adapt.native.md)) |
| `optimize` | [Diagnosticar e corrigir performance de UI](reference/optimize.md) |
| `live` | [Modo visual: selecionar elementos no navegador](reference/live.md) |
| `generate` | [Variantes ou versões de um elemento nomeado para escolher no navegador ao vivo; sem seleção manual](reference/generate.md) |

Roteamento: Sem argumento, leia `reference/routing.md` e apresente o menu dele (nunca execute automaticamente). Para dúvidas de fluxo ou escolha de comando, leia `reference/routing.md#workflow-questions`. Fora isso, trate o pedido como trabalho geral de design: sem PRODUCT.md, encaminhe novas superfícies ou mundos substitutos por `init` e depois `new-work`, enquanto refinamentos pontuais seguem no código vigente e oferecem `init` ao final. Retome após `init` sem rodar `context` de novo.

## Referências Adicionais e Checagens Locais

- **Laws of UX (`reference/laws-of-ux.md`):** 21 princípios fundamentais de UX + guardrails de Gestalt e carga cognitiva de [lawsofux.com](https://lawsofux.com/).
- **Acessibilidade (`reference/acessibilidade.md`):** capítulo único de WCAG 2.2 AA prático — semântica antes de ARIA, teclado/foco, contraste medido, formulário, método automático × manual. Carregue quando o assunto for acessibilidade, teclado, contraste, leitor de tela ou nome acessível; `audit` pontua e `harden` endurece a partir dele.
- **Mobile Web e PWA (`reference/mobile-web.md`, `reference/mobile-web-ios.md`, `reference/mobile-web-android.md`):** carregue sob demanda em UI mobile web/PWA — espaçamento compacto mobile, safe areas (Dynamic Island, notch, home indicator, cantos arredondados, punch-hole, gesture bar), ergonomia e armadilhas de Safari/Chrome/One UI.
- **Morph, microinterações e refinamento medido (`reference/morph.md`):** tabela unificada de timing/easing (morph central de 250–450 ms, prevalece sobre freios genéricos de Operate), estados de interação/interrupção, rótulos/números rolling com máscara, mecânicas de hover/drag e linhas de base de dimensões em repouso. Regras de **ícones preenchidos** (referência **bulk**, **duotone rounded** abaixo de ~18 px) ficam em `reference/craft-floor.md`.
- **Catálogo de tells de template de IA (`reference/tells.md`) e detector estático (`scripts/audit.py`):** checagem grep opcional para assinaturas genéricas de templates de IA (classes A/B/C/E) e suas exceções legítimas:
  ```bash
  python3 -I scripts/audit.py <file-or-dir>
  ```
- **Utilitários:** `scripts/design-craft pin <pin|unpin> <command>` cria ou remove um atalho avulso (repasse o stderr em caso de erro). Para `hooks` ou `doctor` (incluindo dúvidas sobre artefatos obsoletos), carregue `reference/<name>.md`. Nunca repare drift de `CONTEXT_STALE` como efeito colateral de trabalho de design (itens marcados como `auto` se corrigem na gravação).
