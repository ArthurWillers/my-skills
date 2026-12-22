---
name: design-craft
description: "/design-craft: skill única e completa de design e qualidade frontend (baseada na impeccable + método autoral da cara-propria, 100% local, sem telemetria e sem conta na nuvem). Cobre criação do zero (mundo, tokens por papel, escala 1,25, base 8px, grade 12, moldura + estrutura dominante por tela), 24 playbooks especializados (shape, init, document, extract, critique, audit, polish, bolder, quieter, distill, harden, onboard, animate, colorize, typeset, layout, delight, overdrive, clarify, adapt, optimize, live, generate) e verificação determinística local com o engine nativo (detect, shot, measure align/optical, font-fetch) + varredura.mjs + audit.py + medir-no-navegador.js. Use para criar, redesenhar, revisar, auditar, polir, simplificar, endurecer ou animar qualquer site, landing, painel, dashboard, app, componente, DESIGN.md ou tirar cara de IA."
argument-hint: "[shape|init|document|extract|critique|audit|polish|bolder|quieter|distill|harden|onboard|animate|colorize|typeset|layout|delight|overdrive|clarify|adapt|optimize|live|generate|hooks|doctor] [target]"
user-invocable: true
---

# design-craft

Skill única de design e qualidade frontend que une o motor, os 24 playbooks e o rigor de
verificação da **Impeccable** com o método autoral em português da **cara-propria** (ficha,
mundo visual, tokens por papel, moldura consistente + estrutura dominante própria por tela
e `DESIGN.md`). Opera **100% local**, com telemetria desligada (`~/.impeccable/config.json`)
e sem login/nuvem.

## Princípios centrais

- **Regra zero (o que já existe manda):** antes de editar qualquer pixel, leia `DESIGN.md`,
  `PRODUCT.md`, `decisions.md`, `AGENTS.md` e os tokens já existentes no projeto (`:root`,
  `globals.css`, `@theme`, `tailwind.config`). Reaproveite nomes; nunca crie um segundo
  sistema paralelo.
- **O brief vence:** honre estética, materiais, fontes e paletas definidos pelo usuário ou
  pelo `DESIGN.md`, mesmo quando divergirem de alertas genéricos.
- **Refinar preserva; redesenhar substitui:** `polish` e ajustes pontuais mantêm identidade,
  comportamento e escopo; redesign escolhe um novo mundo e atualiza `DESIGN.md`.
- **Termine o trabalho:** nada de atalhos ou entrega pela metade. Meça o resultado real em
  desktop e mobile (`360`, `390` e `1440px`), claro e escuro.
- **Segurança e privacidade:** nunca faça login em conta externa, nunca envie screenshots
  ou código para a nuvem e mantenha `telemetry: off`.

## Setup

1. Carregue o contexto local (uma vez por sessão, mantendo `cwd` no projeto do usuário):
   ```bash
   /home/avw/.agents/skills/design-craft/scripts/impeccable context
   ```
   Passe `--target <caminho>` quando houver arquivo ou rota específica. Se o launcher não
   rodar, não insista: leia `PRODUCT.md`, `DESIGN.md` e os tokens diretamente e siga.
2. Carregue o playbook do comando pedido na tabela **Commands** abaixo (ou `reference/new-work.md`
   + `reference/new-work-world.md` para criar do zero / redesenhar). Para criação autoral com
   mundo, tokens e composição em pt-BR, consulte também `reference/cara-propria/`.
3. Leia `reference/craft-floor.md` **imediatamente antes de qualquer edição de UI** (inclusive
   ajustes pequenos; pule apenas em tarefas puramente de planejamento).

## Método autoral para telas novas (`new-work` / `shape`)

Antes de abrir o editor em uma tela ou produto novo, defina explicitamente:

1. **Ficha (5 linhas):** o que é, para quem (aparelho/pressa/desconfiança), o que ganha em
   5s, qual é a ação principal e qual é a prova real (sem prova real, corte a seção).
2. **Mundo (`reference/cara-propria/01-mundo.md`):** material, luz/profundidade (sombra
   macia **ou** borda fina de 1px, nunca as duas no mesmo card), uma cor de ação por contexto
   e voz tipográfica.
3. **Tokens antes dos componentes (`modelos/tokens.css`):** cor por papel (nunca por nome),
   escala 1,25 (corpo 15–17px, texto funcional ≥ 11px), base de 8px, grade de 12 colunas
   (arranjos com tensão 8/4, 7/5, 4/8, 3/9), `tabular-nums` em números.
4. **Moldura igual, miolo diferente (`reference/cara-propria/05-composicao.md`):** declare
   `Estrutura dominante: X. Por quê: Y.` Duas telas seguidas com a mesma estrutura repetida é
   falha. Um único bloco cheio na cor de ação por tela; nunca card dentro de card.
5. **Deixe `DESIGN.md` atualizado (`modelos/DESIGN.md` ou `document`)** sem segredos nem
   caminhos locais da máquina.

## Modos de superfície

Escolha o modo pela superfície, não pelo produto (ver `reference/operate.md`):

- **Persuade:** decisão e ação (landing, marketing, pricing) — compromisso visual alto e
  imagens/provas reais.
- **Operate:** execução de tarefa (apps, dashboards, ferramentas) — escaneabilidade,
  consistência e padrões familiares.
- **Read:** compreensão (documentação, artigos, guias) — hierarquia clara, leitura
  confortável e zero ruído.
- **Experience:** imersão (portfólios, galerias, showcases) — o artefato lidera e o chrome
  recua.

## Commands (playbooks completos)

| Comando | Playbook |
|---|---|
| `shape` | [Planejar UX/UI antes do código e entrar em new-work](reference/shape.md) |
| `init` | [Capturar PRODUCT.md (alias: teach)](reference/init.md) |
| `document` | [Gerar DESIGN.md a partir do código](reference/document.md) |
| `extract` | [Extrair tokens e componentes reutilizáveis](reference/extract.md) |
| `critique` | [Revisão de UX com heurísticas de Nielsen e score](reference/critique.md) ([rubrica](reference/critique-rubric.md)) |
| `audit` | [Auditoria técnica: A11y, performance, temas, responsivo](reference/audit.md) ([native](reference/audit.native.md)) |
| `polish` | [Acabamento final antes de publicar](reference/polish.md) |
| `bolder` | [Amplificar interfaces genéricas ou tímidas demais](reference/bolder.md) |
| `quieter` | [Reduzir ruído em interfaces exageradas](reference/quieter.md) |
| `distill` | [Cortar complexidade e deixar só o essencial](reference/distill.md) |
| `harden` | [Erros de produção, i18n, overflow, toque e edge cases](reference/harden.md) |
| `onboard` | [Primeira experiência e estados vazios](reference/onboard.md) |
| `animate` | [Movimento com propósito e `prefers-reduced-motion`](reference/animate.md) |
| `colorize` | [Cor estratégica sobre neutros do mundo](reference/colorize.md) |
| `typeset` | [Tipografia, pares de fonte, ritmo e legibilidade](reference/typeset.md) |
| `layout` | [Espaçamento, ritmo 1×/2×/3× e hierarquia visual](reference/layout.md) |
| `delight` | [Personalidade e micro-detalhes memoráveis](reference/delight.md) |
| `overdrive` | [Efeitos visuais ambiciosos mantendo 60fps](reference/overdrive.md) |
| `clarify` | [Microcopy, rótulos e mensagens de erro claras](reference/clarify.md) |
| `adapt` | [Responsividade, mobile, tablet e print](reference/adapt.md) ([native](reference/adapt.native.md)) |
| `optimize` | [Diagnosticar e corrigir performance de UI](reference/optimize.md) |
| `live` | [Modo visual interativo para escolher elementos no navegador](reference/live.md) |
| `generate` | [Gerar N variantes de um elemento nomeado no navegador](reference/generate.md) |
| `new-work` | [Construção completa de nova tela ou redesign](reference/new-work.md) ([mundo](reference/new-work-world.md), [comp](reference/new-work-comp.md)) |
| `hooks` | [Ativar/gerenciar hook automático do detector de UI por projeto](reference/hooks.md) |
| `doctor` | [Diagnosticar saúde do engine, hooks e artefatos da skill](reference/doctor.md) |

Sem argumento específico, leia `reference/routing.md` para orientar a escolha.

## Ferramentas locais de verificação (obrigatório antes de concluir)

1. **Detector nativo (anti-padrões, contraste real, texto `< 11px`, `side-tab`, padding):**
   ```bash
   /home/avw/.agents/skills/design-craft/scripts/impeccable detect <arquivo-html-ou-url>
   /home/avw/.agents/skills/design-craft/scripts/impeccable measure align <url>
   /home/avw/.agents/skills/design-craft/scripts/impeccable shot <url>
   ```
2. **Varredura estática pt-BR (CSS, HTML, JSX/TSX, Vue, Svelte, Astro):**
   ```bash
   node /home/avw/.agents/skills/design-craft/scripts/varredura.mjs <pasta-do-projeto>
   ```
3. **Detector de tells de UI gerada por IA (classes A/B/C/E do catálogo `reference/tells.md`):**
   ```bash
   python3 -I /home/avw/.agents/skills/design-craft/scripts/audit.py <arquivo-ou-pasta>
   ```
   Complementa `varredura.mjs` com assinaturas de código de templates de IA; confira trocas e exceções legítimas em `reference/tells.md`.
4. **Medição no navegador real (360, 390 e 1440px, claro e escuro):**
   Execute `scripts/medir-no-navegador.js` no console (ou ferramenta JS do navegador) e
   revise `reference/cara-propria/10-anti-ia.md` e `reference/tells.md` olhando o print. Se não houver navegador
   disponível, informe explicitamente — nunca declare "testado".

## Mapa da pasta

| Caminho | Conteúdo |
|---|---|
| `reference/*.md` | 41 playbooks completos (comandos, modos, rubrica, craft-floor, mobile/native) |
| `reference/tells.md` | Catálogo de tells de UI gerada por IA (classes A/B/C/E, assinaturas de código, trocas e exceções) |
| `reference/cara-propria/*.md` | 11 guias autorais em pt-BR (mundo, cor, tipografia, grade, composição, anti-IA) |
| `agents/*.md` | 5 perfis de subagente (finish-reviewer, motion-reviewer, documenter, asset-producer, manual-edit-applier) |
| `casos/*.md` | 6 casos reais documentados da cara-propria |
| `modelos/` | `DESIGN.md`, `tokens.css`, `composicao.md` |
| `scripts/impeccable` | Engine nativo local (`context`, `detect`, `shot`, `measure`, `font-fetch`, `critique-storage`, `audit-storage`) |
| `scripts/varredura.mjs` | Varredura estática local sem dependências |
| `scripts/audit.py` | Detector Python por grep das assinaturas de `reference/tells.md` (stdlib pura) |
| `scripts/medir-no-navegador.js` | Auditoria DOM/contraste/toque/side-tabs no navegador |
