> **Contexto adicional necessário**: apenas o elemento-alvo, quando o pedido não nomeia um que resolva de forma única na página.

Generate é a via rápida para o modo live: um comando inicia o helper, seleciona o elemento no browser e dispara Go; uma edição escreve as variantes; uma chamada responde e aguarda a escolha do usuário. Este arquivo cuida da infraestrutura da via rápida; o planejamento de design, a escrita e a limpeza pós-accept pertencem a [live.md](live.md) — leia-o agora se ainda não leu nesta sessão. O setup continua rodando normalmente (`scripts/design-craft context`, este arquivo e `craft-floor.md` antes de editar).

**Apenas Web.** O modo live não tem overlay nativo; em projetos `ios`, `android` ou `adaptive`, recuse e ofereça `bolder` ou `quieter` direto no código-fonte.

Três proibições evitam as falhas mais comuns:
- **Nunca rode `init` nem `document`, e nunca peça `PRODUCT.md` nem `DESIGN.md`.** Se existirem, `boot` os imprime; se faltarem (`contextMissing`, `contextNote`), extraia a identidade do evento e ofereça `init` em uma linha depois que a sessão terminar.
- **Nunca escreva manualmente um wrapper de variantes nem invente um session id.** Apenas o browser gera session ids de 8 caracteres hex no Go; corrija um evento ausente rodando o Passo 2 novamente.
- **Não aja sobre achados de hook enquanto houver marcadores live no arquivo**, e não reestilize variantes para agradá-los; o accept verifica o arquivo quando ficar permanente.

## Passo 1: Interprete o pedido

Extraia três partes da frase do usuário:
- **Quantidade**: qualquer número no pedido, padrão 3 (limite do protocolo: 8).
- **Ação** (mapeie o texto para o vocabulário live; nunca invente um valor):
  - ousado, mais ousado, mais forte, com mais impacto (bold, bolder, stronger, punchier): `bolder`
  - calmo, mais calmo, mais suave, mais contido (quiet, calmer, softer, toned down): `quieter`
  - mais simples, minimalista, enxuto (simpler, minimal, stripped): `distill`
  - refinado, ajustado, polido (refined, tightened, polished): `polish`
  - palavras de fonte e tipografia: `typeset`
  - palavras de cor: `colorize`
  - palavras de disposição e espaçamento: `layout`
  - palavras de dispositivo e breakpoint: `adapt`
  - palavras de motion e animação: `animate`
  - palavras lúdicas / divertidas (playful): `delight`
  - palavras de quebrar regras (rule-breaking): `overdrive`
  - Intenção sem palavra do vocabulário ("cara de banco", "mais quente", "mais premium"): `impeccable`, passando o texto em `--prompt`.
  - Palavra do vocabulário mais intenção extra ("bolder, mantenha monocromático"): aquela ação mais o restante em `--prompt`.
  - Sem direção alguma ("melhor", "melhorar", "diferente", "novo", "redesign", "opções", ou só "variantes"): pergunte direto ao usuário antes de supor. Faça uma pergunta oferecendo o vocabulário: *"Qual direção as variantes devem seguir? bolder, quieter, mais simples (distill), polido (polish), tipografia (typeset), cor (colorize), layout, motion (animate), lúdico (delight) ou fora da caixa (overdrive)."* Mapeie a resposta acima; uma resposta aberta ("me surpreenda", "você escolhe") vira `impeccable` com o texto original em `--prompt`.
- **Descrição do elemento** ("os cards de preço", "o título do hero"): o Passo 2 resolve isso para um seletor.

Concluído quando você tiver uma ação do vocabulário, uma quantidade de 1 a 8 e a descrição do elemento.

## Passo 2: Reutilize a página e inicie

Reutilize o dev server em execução e a aba já aberta do browser em vez de subir um segundo servidor ou janela.

1. **Encontre o dev server** (pare no primeiro acerto): mensagem do usuário, aba aberta do browser (Claude Code: `tabs_context`), servidor iniciado pelo harness (Claude Code: `preview_list`) ou saída do terminal. Use a origem como `--dev-url`. Sem nenhum acerto, omita `--dev-url` e rode sem esperar para o boot sondar e devolver um veredito: em `browser_needed`, abra `devUrl` conforme o item 2 e rode de novo com `--dev-url <devUrl> --wait-for-browser 60000`; em `no_dev_server`, inicie o script dev conforme instruído (Claude Code: `preview_start`; Grok Build: terminal em background; Codex: yielded exec), espere a URL e rode de novo com `--dev-url <url>`.
2. **Abra a rota do elemento e inicie.** Use a rota que o pedido nomeia ou que `--target` serve (`--dev-url` recebe apenas a origem):
   - **Grok Build** (`browser_navigate`) e **Claude Code** (`navigate`, reutilizando qualquer `tabId` correspondente de `tabs_context`): abra a URL e depois rode `live-generate` com `--dev-url <url> --wait-for-browser 60000` (esses harnesses ignoram `--open`).
   - **Sem ferramenta de browser** (Codex, outros): rode com `--open --wait-for-browser 120000`. Em `browser_open_failed`, imprima `url` em uma linha e rode de novo com `--wait-for-browser 120000`.

```bash
scripts/design-craft live-generate --target src/App.jsx --dev-url http://127.0.0.1:5173/ --selector ".pricing-grid" --action bolder --count 3 --boot --wait-for-browser 60000
```

Rode em primeiro plano no Grok Build e no Claude Code, e em yielded foreground exec no Codex. Flags: `--target` (arquivo óbvio que renderiza o elemento, opcional), `--dev-url` (origem do item 1), `--selector` (prefira uma classe única, depois landmark + classe, id por último já que variantes duplicam o elemento; para itens repetidos no plural como "os cards de preço", mire no container deles; uma leitura do código ou `--dry-run` é permitida em caso de dúvida), `--boot` (carrega docs, tolera arquivos ausentes, oculta a barra inferior, reutiliza helper em execução), além dos opcionais `--prompt`, `--text` e `--index` (base 1).

Leia `boot` primeiro, depois `event`. O `_instructions` de qualquer veredito prevalece sobre este arquivo; decisões sob sua responsabilidade:
- `ambiguous`: mire no container comum dos candidatos listados, ou rode de novo com `--text '<visible text>'` ou `--index <n>`.
- `dev_server_gone`: reinicie o dev server conforme instruído e rode de novo com `--dev-url <url>`.
- `no_match`: navegue até a rota que renderiza o elemento, ou refine `--selector` / `--text`.
- `config_missing` / `config_invalid` (`bootError`): siga [live-setup.md](live-setup.md) primeiro e depois rode de novo.
- `event: null` com `ok: true`: rode `scripts/design-craft live-poll` uma vez para coletá-lo.

Concluído quando a saída tiver `ok: true`, `sessionId` e `event`, com no máximo um servidor iniciado e uma aba aberta.

## Passo 3: Gere as variantes

Trate `event` estritamente conforme **Handle generate** em [live.md](live.md) (referência da ação, `craft-floor.md`, planejamento da Seção 4, controles da Seção 7, entrega atômica em edição única da Seção 6; nunca tire screenshot antes do accept). Para `svelte-component`, `mode: "insert"`, `variant_mount_failed`, `steer`, `manual_edit_apply` ou `fallback: "agent-driven"`, siga a seção correspondente de [live.md](live.md).

Responda e aguarde a escolha do usuário em uma única chamada:

```bash
scripts/design-craft live-poll --reply EVENT_ID done --file src/App.jsx --then-poll
```

Aguarde conforme o harness (sem `--timeout=` curto, nunca use sleep nem polling em timer): **Claude Code** em primeiro plano com timeout de 600000 ms; **Codex** em yielded foreground exec; **Grok Build** em terminal em background notificando em `"type":"(accept|discard|variant_mount_failed|exit)"`. Em `{"type":"timeout"}`, refaça o poll no máximo duas vezes (~30 minutos no total); após o terceiro timeout, avise o usuário que as variantes continuam ativas na página para ele dar Accept ou Discard e te avisar, e encerre o turno (um único `live-poll` retoma no Passo 4). Em falha de edição após GENERATING, rode `--reply EVENT_ID error 'Short reason'` sem `--then-poll`.

Avise o usuário em uma linha onde estão as variantes: *"Três variantes [bolder] estão ativas em [os cards de preço]: navegue pelas setas da barra flutuante, ajuste os controles de Tune e clique em Accept na escolhida."*

## Passo 4: Aceite e encerre

O Passo 3 devolve `discard` (nada a fazer) ou `accept`. Quando `_acceptResult.carbonize` for true, complete **Required after accept** de [live.md](live.md) de forma síncrona e verifique se `scripts/design-craft live-complete --id SESSION_ID` retorna `phase: "completed"` (`baked: true` vindo de `--bake` dispensa `live-complete`).

Encerre imediatamente sem esperar ser pedido:

```bash
scripts/design-craft live-server stop
```

Parar o servidor remove o script injetado e recarrega uma vez já no design aceito. **Nunca mate nem reinicie o dev server**, mesmo que o Passo 2 o tenha iniciado. Se o usuário pedir mais variantes antes de você encerrar, pule a parada e rode o Passo 2 para o próximo elemento (reutilizando o helper). Se for interrompido ou ficar em dúvida sobre o estado, rode `scripts/design-craft live-status` e `live-resume` (`.impeccable/live/sessions/` é a fonte canônica).
