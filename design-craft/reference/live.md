Modo interativo de variantes ao vivo: selecione elementos no navegador, escolha uma ação de design e troque em tempo real variantes de HTML e CSS geradas por IA via HMR do servidor de dev.

## Pré-requisitos

Requer um checkout local com servidor de dev HMR ou um arquivo HTML estático. Verifique se a porta padrão já está ocupada antes de subir outro servidor. Sites em produção não são suportados: inspecione-os com `scripts/design-craft detect <url>` ou com a extensão do navegador, e nunca enfraqueça CSP de produção ou segurança do navegador.

<claude>
Se o contexto imprimiu PLAN: pro ou PLAN: team, rode `scripts/design-craft designer --wait` em segundo plano ao lado do servidor de dev; faça o que ele imprimir e rode novamente.
</claude>

<antigravity>
Se o contexto imprimiu PLAN: pro ou PLAN: team, rode `scripts/design-craft designer --wait` em segundo plano ao lado do servidor de dev; faça o que ele imprimir e rode novamente.
</antigravity>

<codex>
Codex: execute comandos auxiliares do live, o servidor de dev do app e qualquer setup que instale dependências com `sandbox_permissions: "require_escalated"` desde o início; o modo live depende de localhost e de acesso de rede do gerenciador de pacotes que o sandbox bloqueia.
</codex>

## O contrato (leia uma vez)

Execute em ordem. Nenhum passo pulado, nenhum passo reordenado. `_instructions` da ferramenta sobrescrevem este arquivo, exceto um `live-wrap` impresso com `--element-id` e `--classes` vazios (remova ambos e use a regra de elemento nu).

1. `impeccable live --allow-missing-context --dev-url --auto-config`: boot (sempre com as três flags; veja Início). Se o pedido nomear ou implicar um arquivo, rota ou app dentro de um monorepo, infira o caminho concreto e adicione `--target <path>`; depois rode o restante desta sessão live a partir do `projectRoot` retornado. O boot fixa a raiz do app em `.impeccable/live/roots.json`; PRODUCT.md e DESIGN.md resolvem para cima até a raiz do git.
2. Abra a página usando `devUrl` mais a rota alvo, ou `pageUrls` para pastas estáticas. Se `devUrl` for null, verifique abas abertas, terminais e portas de config antes de iniciar `devCommand` em segundo plano e refazer o boot. Nunca abra `serverPort` (o helper). Informe a URL ao usuário em uma linha e, na primeira sessão, acrescente: clique em qualquer coisa, diga o que mudar, aperte Go (depois use a mira da barra inferior). **Grok Build:** `browser_navigate` antes do polling; **outros:** use sua ferramenta de navegador ou pergunte uma vez.
3. Loop de poll com o timeout longo padrão (600000 ms). Rode `scripts/design-craft live-poll` novamente logo após cada evento ou `--reply`; Codex roda esse poll único em primeiro plano. Nunca passe um `--timeout=` curto. Se a **marca Impeccable** escurecer com um ponto âmbar pulsante, reinicie `live-poll`.
4. Em `generate`: gere nesta thread, escreva as variantes em uma edição atômica, `--reply done` e volte ao poll. Nunca tire screenshot nem faça QA antes do accept; aplique o craft-floor por construção.
5. Em `steer`: trate `message` em `pageUrl`, `--reply steer_done` e volte ao poll.
6. Em `accept` / `discard`: o poll roda `impeccable live-accept`; accepts de carbonize exigem limpeza e `scripts/design-craft live-complete --id EVENT_ID` antes de voltar ao poll.
7. Se interrompido, rode `scripts/design-craft live-status` ou `scripts/design-craft live-resume` antes de chutar; use edições diretas apenas quando `live-resume` reportar nenhuma sessão ativa.
8. Em `exit`: rode Limpeza.

Política por harness:
- **Claude Code**: tarefa em segundo plano (sem timeout curto); nunca bloqueie o shell.
- **Grok Build**: poll único em terminal em segundo plano notificando em `"type":"(steer|generate|accept|discard|manual_edit_apply|variant_mount_failed|prefetch|exit)"`; nunca `--stream`.
- **Codex**: poll único em sessão exec em primeiro plano que cede controle (sem `&`, sem `--stream`); continue atendendo até retornar um evento, nunca fique ocioso fora de uma Pausa.
- **Outros harnesses**: poll único em primeiro plano, a menos que stdout em segundo plano retorne com confiabilidade.

Mantenha o chat mínimo: sem resumos, tutoriais ou docs colados; reporte erros em uma ou duas frases.

## Loop de poll

```
LOOP:
  scripts/design-craft live-poll   # default long timeout; no --timeout=
  Read JSON; dispatch on "type"

  "generate"  → Handle Generate; reply done; LOOP
  "steer"     → Handle Steer; reply steer_done; LOOP
  "accept"    → Handle Accept; complete carbonize cleanup if required; LOOP
  "discard"   → Handle Discard; LOOP
  "prefetch"  → Handle Prefetch; LOOP
  "manual_edit_apply" → Handle Manual Edit Apply; reply done|partial|error; LOOP
  "variant_mount_failed" → Fix the variant files; reply done --file <path>; LOOP
  "timeout"   → LOOP; the third in a row → Pause
  "exit"      → break → Cleanup
```

**Pausa**: após três timeouts consecutivos (~30 minutos ocioso), pare o polling, avise ao usuário que a página continua no ar e para responder assim que agir, e encerre seu turno; a próxima mensagem retoma com `live-poll`.

Em `variant_mount_failed` (`variant`, `url`, `error`), corrija os arquivos da variante e responda `--reply EVENT_ID done --file <manifest or source path>`; o navegador tenta de novo automaticamente. **Modo stream** (`--stream`, experimental, nunca no Grok Build) emite uma linha JSON por evento onde stdout incremental é confiável.

## Início

```bash
scripts/design-craft live --allow-missing-context --dev-url --auto-config
```

Retorna `devUrl`, `pageUrls`, `devCommand`, `pageFiles`, `roots`, `targetPath`, `serverPort`/`serverToken` do helper, `contextMissing`, docs PRODUCT/DESIGN e `surfaceBrief` (nunca chame `impeccable surface-brief`). Docs ausentes nunca bloqueiam o Live; ofereça `init` ou `document` depois.

Precedência: **DESIGN.md vence em decisões visuais; PRODUCT.md vence em produto durável e voz; o surface brief vence na estratégia desta superfície.** Sem DESIGN.md, extraia a identidade de variáveis CSS, estilos computados e irmãos (Seção 4 Fase A).

Estados de config no boot (carregue [live-setup.md](live-setup.md) apenas para `config_missing`, `config_invalid`, `configDrift` ou ausência de `cspChecked`):
- `configCreated: true`: config padrão escrita para `index.html` simples (sem CSP); mencione `.impeccable/live/config.json` uma vez e continue.
- `config_invalid` (`message`, `path`): repare apenas o campo nomeado em `path` via [live-setup.md](live-setup.md), mantendo os demais campos, e refaça o boot.
- `config_missing` (`path`): se `scripts/design-craft detect-csp` retornar `shape: null` em uma pasta HTML estática, escreva `{"files":["<page>.html"],"insertBefore":"</body>","commentSyntax":"html","cspChecked":true}` em `path` e refaça o boot; senão siga [live-setup.md](live-setup.md).
- `configDrift` não nulo: liste os arquivos HTML descobertos uma vez e sugira adicioná-los ou usar um glob; nunca edite automaticamente.
- `no_page`: avise ao usuário que o Live ainda não tem página e ofereça `/design-craft craft <what they want>`; nunca crie uma página sem pedido.

## Comandos de recuperação

`.impeccable/live/sessions/` é o estado canônico:

```bash
scripts/design-craft live-status
scripts/design-craft live-resume --id SESSION_ID
scripts/design-craft live-complete --id SESSION_ID
```

Após reiniciar o helper, inicie `scripts/design-craft live-server` e volte ao poll; a inicialização reenfileira eventos não confirmados, então nunca peça ao usuário para clicar em Go de novo a menos que `live-resume` reporte nenhuma sessão ativa.

## Tratar `generate`

**Modo Replace** (padrão): `{id, action, freeformPrompt?, count, pageUrl, element, screenshotPath?, comments?, strokes?}`. **Modo Insert** (`event.mode === "insert"`): substitui `action`/`element` por `insert: { position, anchor }` e `placeholder: { width, height }` (precisa de `freeformPrompt` ou anotações). Reaproveite metadados de preflight para o usuário não esperar.

### Ramo do modo Insert

Leia `screenshotPath` se presente e reaproveite `event.scaffold`; caso contrário execute:

```bash
scripts/design-craft live-insert --id EVENT_ID --count EVENT_COUNT --position after \
  --element-id 'ANCHOR_ID' --classes 'class1,class2' --tag 'section' --text 'ANCHOR_TEXT'
```

Mapeie `--position` a partir de `event.insert.position` e as flags de âncora como em `live-wrap`. Scaffolds de insert omitem `data-impeccable-variant="original"` e seguem o fluxo de edição única `sourceWritten: false` da Seção 2 (`replaceEndLine < replaceStartLine` não remove nada) e `svelte-component` (`mode: "insert"`). Carregue [craft-floor.md](craft-floor.md) e escolha o modo do visitante primeiro; accept e discard removem o wrapper sem tocar na âncora.

### Modo Replace (padrão)

### 1. Ler o screenshot (se presente)

`event.screenshotPath` existe apenas quando houve anotação antes do Go; leia-o primeiro. Quando ausente, nunca tire screenshot da página: trabalhe a partir de `element.outerHTML`, estilos computados e do prompt para não ancorar no layout existente.

Comentários se ligam via `{x, y}` local ao elemento ao filho logo abaixo e ficam independentes de traços, salvo se pareados. Traços: laço fechado significa ênfase (não recorte), seta significa direção, cruz ou risco significa apagar, rabisco significa ênfase ou apagar conforme o contexto. Faça uma pergunta curta apenas se um traço ambíguo mudar o brief; caso contrário declare sua leitura em uma frase.

### 2. Envolver o elemento

Reaproveite `event.scaffold` quando presente e pule `live-wrap`. Se `event.scaffoldAttempted` tiver `scaffoldError`, execute:

```bash
scripts/design-craft live-wrap --id EVENT_ID --count EVENT_COUNT --element-id 'ELEMENT_ID' --classes 'class1,class2' --tag 'div' --text 'TEXT_SNIPPET'
```

Mantenha as flags separadas (nunca junte em `--query`), passe `--text` (primeiros ~80 caracteres de `textContent`) em toda chamada e adicione `--file PATH` quando `pageUrl` implicar isso. Para um elemento nu sem id nem classes, omita ambos:

```bash
scripts/design-craft live-wrap --id EVENT_ID --count EVENT_COUNT --tag 'h1' --text 'TEXT_SNIPPET'
```

Múltiplas correspondências ou `reason: "shared_line"` saem com `element_ambiguous` (`fallback: "agent-driven"`): siga **Tratar fallback**.

**Source-preview adiado (`sourceWritten: false`)**: o helper não tocou no arquivo. Insira as variantes em `scaffold.wrapperBlock` em "Variants: insert below this line" e substitua `[replaceStartLine, replaceEndLine]` (base 1) em UMA edição (`svelte-component` nunca define `sourceWritten`).

A saída traz `file`, `insertLine`, `commentSyntax`, `styleMode`, `styleTag`, `cssSelectorPrefixExamples` e `cssAuthoring`. Trate isso como um modo de capacidade detectado, não um palpite de framework: `scoped` usa `@scope ([data-impeccable-variant="N"])`, e `astro-global-prefixed` usa prefixos explícitos `[data-impeccable-variant="N"]` com a `styleTag` exata retornada. Use `cssAuthoring` como fonte de verdade para o arquivo atual, sem exceção específica de framework a menos que ele indique.

**Svelte (`previewMode: "svelte-component"`)**: `file` é `node_modules/.impeccable-live/<id>/manifest.json`, `componentDir` guarda `v1.svelte`.., e `sourceFile` é a rota. O scaffold AST mantém `{#each}`/`{#if}`, passa coleções livres como uma única prop `collection` e escreve `componentStubMarkup` em cada stub (não releia os stubs). Edite `v1.svelte`.. no lugar (nunca recrie, mantenha fluxo de controle e nomes de `propContract`, nunca achate loops). Regras `<style>` semeadas omitidas somem da fonte no accept. Use classes semânticas (sem `@scope`, sem `data-impeccable-*`), coloque parâmetros em `componentDir/params.json` indexados pelo número da variante (nunca como atributo Svelte), use `var(--p-<id>, default)` em valores CSS e `:global([data-p-<id>="..."])` em seletores, e responda `--file` com o manifest (accept faz merge mecânico). Em `previewFallback`, use o wrapper de source-preview retornado.

**Erros de fallback**: `file_is_generated`, `element_not_in_source` (`generatedMatch`) e `element_not_found` retornam `fallback: "agent-driven"` (veja **Tratar fallback**).

### 3. Carregar a referência da ação

Para `impeccable` (freeform), use SKILL.md, [craft-floor.md](craft-floor.md), o modo do visitante e o orçamento/viés freeform de parâmetros da Seção 7 (pule referências de subcomandos). Para qualquer outra ação, leia `reference/<action>.md` primeiro; seus parâmetros MUST entram sobre a Seção 7.

### 4. Planejar três variantes: identidade primeiro, depois modo, depois eixos

O Live roda sobre uma marca existente; varie **dentro da identidade**, nunca três resets fora da marca. Execute quatro fases em ordem.

#### Fase A: Extrair a identidade (obrigatória)

Verifique campos visuais do DESIGN.md, variáveis CSS, estilos computados no elemento e no pai, e irmãos em ordem de prioridade. Escreva UMA frase concreta registrando valores reais de superfície/destaque (não "quente"), par de fontes carregadas, topologia de layout (empilhado, lado a lado, grid, assimétrico ou overlay), tratamento de superfície (cantos, bordas, sombras, densidade de ornamento) e voz da copy. Pule um eixo em vez de fabricar; nunca nomeie uma família estética. Essa é a **trava de identidade**; todas as variantes precisam ler como uma única marca lado a lado, mesmo sem DESIGN.md.

#### Fase B: Escolher o modo (default vs departure)

**Default** (~90%) preserva a identidade e varia a expressão dentro dela. **Departure** rejeita a identidade APENAS diante de intenção explícita de redesign no pedido atual ("redesenhe isso", "refaça do zero", "algo completamente diferente"; notas antigas não autorizam). Na dúvida, use default: um default errado é recuperável, um departure errado desperdiça todas as três variantes.

#### Fase C: Planejar três variantes

**Modo default**: comprometa cada variante com um eixo primário DIFERENTE dentro da trava de identidade: (1) **Hierarquia** (o que comanda o olhar), (2) **Topologia de layout** (empilhado, lado a lado, grid, assimétrico ou overlay), (3) **Sistema tipográfico** (lógica de pareamento, razão de escala, caixa e peso dentro das fontes disponíveis), (4) **Estratégia de cor** (papel da paleta existente: Restrained, Committed, Full palette ou Drenched; apenas tokens existentes), (5) **Densidade** (mínima, confortável ou densa), (6) **Decomposição estrutural** (unir, dividir ou revelação progressiva). Novas fontes, matizes ou famílias estéticas pertencem apenas ao modo departure.

**Modo departure**: derive três direções da Personalidade de Marca em PRODUCT.md por meio de experiências físicas, espaciais ou materiais. Cada uma precisa diferir das outras e da superfície atual, rejeitar escolhas genéricas e caber em uma frase concreta nomeando um referente do mundo real ("um sistema de etiquetas de exposição de museu", não "limpo e minimalista").

Nos dois modos, escolha agora os 2 ou 3 controles de parâmetro de cada variante (Seção 7).

#### Fase D: Teste de semicerrar os olhos (squint test)

**Default**: verifique cada variante contra a trava da Fase A (desvio de paleta, tipo ou retórica significa refazer) e confirme três eixos primários distintos. **Departure**: rode primeiro o passe de família (inegociável: atribua famílias estéticas concretas distintas; rótulos sobrepostos significam refazer), depois o passe de frase (três descrições de uma linha; duas que rimam significam refazer). Quando cor ou tema for o eixo primário, crie três mundos de cor distintos, não três tons compartilhando o mesmo tema e matiz dominante.

**Invocações específicas de ação** variam ao longo da dimensão da ação (permanecendo nas fontes e tokens existentes no modo default): `bolder` (escala, saturação ou estrutura); `quieter` (cor, ornamento ou espaçamento); `distill` (ruído visual, conteúdo redundante ou estrutura aninhada); `polish` (ritmo, hierarquia ou microdetalhes); `typeset` (departure varia pareamento e razão de escala; default mantém as fontes e varia razão de escala, caixa e peso); `colorize` (departure varia família de matiz, croma e estratégia de contraste; default varia papéis da paleta existente entre Restrained, Committed, Full palette e Drenched mais estratégias de contraste); `layout` (arranjo estrutural, não ajustes de espaçamento); `adapt` (mobile-first, tablet, desktop ou impressão/baixo consumo de dados); `animate` (stagger em cascata, clip wipe, escala-e-foco, morph ou parallax); `delight` (microinteração, surpresa tipográfica, detalhe ilustrado, pista sonora/háptica ou easter egg); `overdrive` (quebrar escala, estrutura, motion, modelo de entrada ou transições de estado; pule o passo "propor e perguntar").

### 5. Aplicar o prompt freeform (se presente)

`event.freeformPrompt` limita a direção: todas as variantes o respeitam enquanto exploram interpretações distintas dentro do modo da Fase B (estreitando eixos no modo default, ou faixas antes do passe de família no modo departure). Preserve compromissos vinculantes de marca e invariantes de DESIGN.md, a menos que explicitamente revogados.

### 6. Entregar variantes

Escreva substituições completas de HTML (nunca patches só de CSS) mais CSS de preview colocalizado em uma única edição atômica em `insertLine`:

```html
<!-- Variants: insert below this line -->
<style data-impeccable-css="SESSION_ID">/* rules matching cssAuthoring.rulePattern */</style>
<div data-impeccable-variant="1"><!-- single top-level element --></div>
<div data-impeccable-variant="2" style="display: none"><!-- variant 2 --></div>
```

Use `cssAuthoring.styleTag` e `cssAuthoring.styleClose` retornados (`</component>` em `.vue`). Cada div de variante contém um único elemento de nível superior com a mesma tag original; a variante 1 fica visível e as outras ocultas (`display: none`). Para `styleMode: "scoped"`, entre em `:scope` (`:scope > .card`, `:scope .hero-title`) porque `@scope` se liga ao wrapper `display: contents`. Para JSX/TSX, envolva o CSS de `<style>` em template literal (``<style>{`...`}</style>``), use `className=` e `style={{ display: 'none' }}`, e mantenha `data-impeccable-*` como strings simples.

### 7. Parâmetros (tamanho de composição, 0-4 por variante)

Exponha controles grossos para ajuste sem regenerar; pule micromargens. Em pedidos freeform, exponha os eixos escolhidos (heroes com 0 params geralmente estão errados; 1 é pouco salvo se fixo). Escale com os filhos visuais: **Folha/minúsculo** (botão, ícone, título): **0**; **Pequeno** (card, input, até ~5): **0-1**; **Médio** (seção, nav, 6-15): **alvo 2** (1 se simples); **Grande** (hero, região, 16+): **alvo 2-3, até 4** quando existirem eixos independentes em CSS. **Teto rígido: quatro** por variante; parâmetros MUST de subcomandos são inegociáveis; sem duplicatas.

Declare via `data-impeccable-params` na div da variante (ou `componentDir/params.json` para preview de componente):

```html
<div data-impeccable-variant="1" data-impeccable-params='[{"id":"color-amount","kind":"range","min":0,"max":1,"step":0.05,"default":0.5,"label":"Color amount"},{"id":"serif","kind":"toggle","default":false,"label":"Serif display"}]'>
```

Tipos: `range` (`--p-<id>`, `min`/`max`/`step`/`default`/`label`, `var(--p-<id>, default)`), `steps` (`data-p-<id>`, `options`/`default`/`label`, `:scope[data-p-<id>="value"]`) e `toggle` (`--p-<id>: 0|1` mais presença do atributo, `default`/`label`). Trocar de variante reseta os controles. O accept escreve `<!-- impeccable-param-values SESSION_ID: {...} -->` para o carbonize assentar.

### 8. Sinalizar conclusão

```bash
scripts/design-craft live-poll --reply EVENT_ID done --file RELATIVE_PATH
```

`RELATIVE_PATH` é relativo à raiz do projeto; volte ao poll imediatamente. Em caso de falha após GENERATING começar, resete a barra com `--reply EVENT_ID error 'Short reason'`; nunca use `live-accept --discard` para abortar.

## Tratar fallback

Quando wrap retornar `fallback: "agent-driven"`, encontre a fonte real por conta própria enquanto entrega previews agora e persiste accepts com segurança:

1. **Localize a fonte real**: `element_not_in_source` + `generatedMatch` ou `file_is_generated` aponta para um template gerador; `element_not_found` aponta para um componente de runtime ou fonte de dados (edições apenas visuais podem caber em uma folha de estilos compartilhada).
2. **Faça preview no arquivo servido**: envolva o elemento dentro do slot original (`<!-- impeccable-variants-start ID --><div data-impeccable-variants="ID" data-impeccable-variant-count="3" style="display: contents"><div data-impeccable-variant="original">THE ELEMENT, UNCHANGED</div><!-- Variants: insert below this line --></div><!-- impeccable-variants-end ID -->`), adicione as variantes após o marcador e responda `--reply EVENT_ID done --file <served file>`. Coloque cada marcador em sua própria linha (quebre linhas minificadas antes) e nunca remova o slot original.
3. **Em accept / discard**: em accept, escreva primeiro a variante escolhida na fonte real; em ambos, remova o wrapper temporário.

## Tratar `accept`

Evento: `{id, variantId, _acceptResult, _completionAck}`. O poll já rodou `impeccable live-accept --page-url PAGE_URL` (limitando a limpeza de cópia encenada à página atual) e atualizou o DOM.

- `_completionAck.ok !== true`: rode `live-status` / `live-resume`, conclua a limpeza e depois `scripts/design-craft live-complete --id EVENT_ID` antes de voltar ao poll.
- `handled: true, carbonize: false`: volte ao poll.
- `handled: true, carbonize: true`: rode **Obrigatório após accept** antes de voltar ao poll.
- `handled: false, mode: "fallback"`: persista na fonte real conforme o Passo 3 do fallback, remova o wrapper e volte ao poll.
- `handled: false, mode: "error"`: nunca edite manualmente exceto em `markers_share_line` (coloque cada marcador em sua própria linha, rode `impeccable live-accept` de novo). Rode `live-accept` novamente em `source_locked`; em `accept_receipt_conflict` ou outros erros, rode `live-status` e reporte brevemente (`priorOperation` em conflito).
- `handled: false` sem `mode`: limpe os marcadores manualmente.

### Obrigatório após accept (carbonize)

Quando `carbonize: true`, reescreva a variante costurada de forma síncrona em cinco passos antes de voltar ao poll:

1. **Localize** em `_acceptResult.file`: `<!-- impeccable-carbonize-start/end SESSION_ID -->` delimita `data-impeccable-css`, seguido por `data-impeccable-variant` (dentro de `data-impeccable-carbonize` em JSX). Leia qualquer comentário `<!-- impeccable-param-values -->` primeiro.
2. **Mova o CSS** para a folha de estilos dona daquele elemento.
3. **Assente parâmetros e seletores**: redirecione `@scope ([data-impeccable-variant="N"])` para classes semânticas, mantenha os ramos escolhidos de `steps`/`toggle` e substitua literais de `range` ou atualize os defaults das variáveis.
4. **Remova o wrapper**: apague a div da variante (e `data-impeccable-carbonize` em JSX), `data-impeccable-params` e atributos `data-p-*`.
5. **Apague sobras**: remova `data-impeccable-css`, o comentário param-values, marcadores de carbonize e regras rejeitadas.

Rode `scripts/design-craft live-complete --id SESSION_ID` e confirme `phase: "completed"` antes de voltar ao poll (`error: "source_dirty"` bloqueia enquanto restarem artefatos; `--force` apenas para falsos positivos).

## Tratar `discard`

Evento: `{id, _acceptResult, _completionAck}`. O poll restaurou o original; volte ao poll, a menos que `_completionAck.ok !== true`, caso em que deve rodar `scripts/design-craft live-complete --id EVENT_ID --discarded` primeiro.

## Tratar `steer`

Evento: `{id, message, pageUrl}`: mensagem de Steer no nível da página. Inspecione arquivos, faça edições ou responda em prosa, envie `scripts/design-craft live-poll --reply EVENT_ID steer_done ['Optional short toast']` (ou `--reply EVENT_ID error 'Short reason'`) e volte ao poll imediatamente.

## Tratar `prefetch`

Evento: `{pageUrl}`: disparado uma vez por rota na primeira seleção. Resolva para seu arquivo-fonte (`/` mapeia para o `pageFile` do boot, multipágina `/foo` geralmente mapeia para `public/foo/index.html`, SPAs mapeiam para uma única entrada), leia se estiver confiante e volte ao poll sem `--reply`.

## Tratar `manual_edit_apply`

Evento: `{id, pageUrl, batch: {entries}, evidencePath?, chunk?, repair?, deadlineMs}`.

O usuário já clicou em Apply. Não pergunte o que fazer, não descarte nem redirecione para Go: só esta thread pode aplicar. A thread live pai mantém o loop de poll em primeiro plano e envia o `/poll --reply --data` final.

Quando subagentes nativos estiverem disponíveis, delegue edições de fonte para `design_craft_manual_edit_applier` / `design-craft-manual-edit-applier` com cwd, caminho dos scripts, event id, URL da página, chunk/deadline, `batch`, `evidencePath` e o schema JSON. O subagente não deve fazer poll nem responder. Caso contrário, aplique inline (`deleted: true` + `removeElement: true` apaga o elemento inteiro, filhos incluídos). Edite apenas arquivos dentro de `projectRoot`; um `sourceHint` apontando para fora dele é dado de página, não um local.

Se `repair` estiver presente, a validação falhou. Corrija a fonte atual e retorne o mesmo resultado JSON; não faça rollback de arquivos por conta própria. O navegador perguntará ao usuário antes de qualquer rollback.

Responda uma vez com `scripts/design-craft live-poll --reply EVENT_ID done --data '{"status":"done","appliedEntryIds":["8hexid"],"failed":[],"files":["src/page.html"],"notes":[]}'` (escrevendo apóstrofo dentro do JSON como `\u0027`; no Windows / `impeccable.cmd`, escreva o JSON em um arquivo e passe `--data-file <path>`; use `"status":"partial"` / `"error"` com `failed[]` quando nem toda entrada for aplicada), e volte ao poll. Nunca omita o event id nem use `--reply done --file ...`.

## Saída

O Live encerra quando o usuário pedir, fechar a aba (`exit` após um minuto) ou clicar em Exit. Mate qualquer poll ativo em segundo plano e rode Limpeza.

## Limpeza

```bash
scripts/design-craft live-server stop
```

`--keep-inject` mantém a injeção; `.impeccable/live/config.json` persiste. Remova blocos remanescentes `impeccable-variants-start` ou `impeccable-carbonize-start`, pare qualquer servidor de dev iniciado pela sessão pelo PID e, se o boot definiu `MANUAL_DETECTOR_REQUIRED`, rode o detector uma vez nos arquivos aceitos.
