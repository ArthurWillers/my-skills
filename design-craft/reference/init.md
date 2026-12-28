# Fluxo do init

O `init` captura a verdade durável do produto em PRODUCT.md. Ele nunca inventa um mundo visual nem escreve DESIGN.md ([new-work.md](new-work.md) cria ou expande um; [document.md](document.md) registra um já existente). Projetos web executáveis também podem receber `.impeccable/live/config.json`.

## Passo 1: Carregar o estado atual

Use o caminho de PRODUCT.md resolvido por `scripts/design-craft context` em vez de criar um arquivo concorrente. Em um app filho de monorepo que herda contexto da raiz, confirme o escopo compartilhado versus específico do app antes de escrever.

- **Sem PRODUCT.md:** explore, entreviste e escreva o arquivo.
- **PRODUCT.md existe:** pergunte o que está desatualizado ou faltando; não reabra campos confirmados sem motivo.
- **PRODUCT.md legado:** adicione apenas fatos duráveis faltantes; `## Platform` ausente significa `web`, a menos que haja evidência contrária.
- **Apenas DESIGN.md existe:** deixe DESIGN.md intocado e crie PRODUCT.md.
- **Redesign/rebrand:** preserve a verdade confirmada do produto, a menos que o usuário a altere; substituição visual pertence ao new-work.

Nunca sobrescreva silenciosamente um arquivo existente nem ofereça DESIGN.md durante o init. Se outro comando chamou o init, conclua PRODUCT.md e retome-o (`shape` retoma primeiro sua entrevista da tarefa; builds visuais continuam em new-work).

## Passo 2: Explorar o projeto

Varra o repositório primeiro para que o usuário nunca repita fatos já conhecidos: documentação e copy do produto, pacotes/configurações e fronteiras do app, funcionalidades/fluxos/rotas/perfis, assets e compromissos de marca existentes, sinais de plataforma/acessibilidade e comando/entrada de dev se o modo live se aplicar. Trate evidências do repositório como hipótese, não aprovação, e registre a maturidade visual sem documentar nem estender o design system.

Formule uma hipótese de plataforma: `web`, `ios`, `android` ou `adaptive` (um produto que adapta sua linguagem de design por SO). Web mobile e shells nativos com webview continuam sendo `web`.

## Passo 3: Entrevistar pela verdade do produto

Pergunte diretamente ao usuário antes de chutar. Pergunte apenas sobre lacunas materiais que o repositório e o pedido não respondem com evidência forte.

Use a ferramenta de perguntas estruturadas quando disponível; caso contrário, pergunte e aguarde. Limite as rodadas a três perguntas focadas, exija ao menos uma resposta real ou rodada de aprovação antes de escrever um novo PRODUCT.md e confirme inferências.

Se nenhum mecanismo de resposta estiver disponível em uma execução headless (ou se uma sonda der erro ou timeout), infira a partir do brief explícito, rotule todo fato inferido em PRODUCT.md e informe a substituição na sua **primeira** resposta, não na última.

Comece pelas incógnitas de maior impacto:
1. Quem é o usuário primário, em que situação está e qual tarefa está realizando?
2. O que o produto torna possível, e qual é seu mecanismo ou posicionamento significativamente diferente?
3. Quais restrições duráveis, assets, evidências ou fatos do produto o trabalho futuro precisa preservar?

Confirme plataforma ambígua separadamente. Em um build greenfield sem framework ou scaffold, trate a stack como decisão do usuário: proponha um padrão simples uma vez (web: HTML/CSS estático, "Vou construir um site simples que você pode hospedar em qualquer lugar, a menos que já use algo como Squarespace ou Shopify"; nativo: o toolkit da plataforma), perguntando stack e hospedagem diretamente apenas quando o usuário sinalizar preferências técnicas. Registre a resposta em `## Stack`, ou `"delegated: <o que você escolheu e por quê>"` quando aceitar sua escolha. Adicione outra rodada apenas para lacunas materiais de audiência, compromissos de marca, evidências ou acessibilidade, e registre fatos indecisos em vez de inventá-los.

Não pergunte por direção estética, sensação, referências visuais, cores, tipografia ou estilo durante o init; se fornecidos espontaneamente como restrição obrigatória, registre sem expandir.

**Pertence aqui:** usuários, tarefas, fluxos, propósito, sucesso, posicionamento, contexto operacional, capacidades, restrições, terminologia, evidências, plataforma, acessibilidade, voz confirmada, assets e compromissos de marca.
**Não pertence aqui:** mundos visuais, paletas, tipografia, componentes, conceitos de página, modo do visitante, estratégia de narrativa/CTA ou depoimentos, preços, benchmarks ou alegações de deploy inventados.

## Passo 4: Escrever PRODUCT.md

Escreva apenas fatos confirmados e decisões abertas marcadas explicitamente; omita seções irrelevantes em vez de adicionar preenchimento.

```markdown
# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack
[Apenas greenfield: resposta do usuário, ex.: "static HTML/CSS", "Astro" ou "delegated: <escolha e motivo>". Omitir em codebases existentes.]

## Users
[Usuários primários, situação e tarefa. Adicione audiências secundárias apenas se confirmadas.]

## Product Purpose
[O que o produto faz, por que existe e o que significa sucesso.]

## Positioning
[Mecanismo ou afirmação que um produto vizinho não poderia copiar com veracidade.]

## Operating Context
[Fluxos, ambientes, ferramentas, documentos, materiais e rituais usados com ou na avaliação do produto.]

## Capabilities and Constraints
[Funcionalidades confirmadas, restrições técnicas, terminologia e fatos explicitamente indecisos.]

## Brand Commitments
[Nome existente, voz, assets, personalidade, restrições de identidade e referências vinculantes. Omitir se não houver.]

## Evidence on Hand
[Conteúdo real, dados, demos, depoimentos, estudos de caso, imprensa ou assets com caminhos. Declare ausências que não devem ser fabricadas.]

## Product Principles
[Três a cinco princípios estratégicos duráveis vindos de respostas confirmadas; sem receitas visuais.]

## Accessibility & Inclusion
[Necessidades conhecidas de usuários ou padrão exigido. Omitir se nenhum estiver estabelecido.]
```

`## Platform` é o valor puro `web`, `ios`, `android` ou `adaptive`. Preserve headings legados úteis. Escreva novos arquivos em `PROJECT_ROOT/PRODUCT.md` (ou atualize o caminho resolvido) antes de qualquer trabalho de mundo visual. Copie `<!-- impeccable:product-schema 1 -->` verbatim em escritas e atualizações (só incremente quando este template mudar); se o boot marcar seções aposentadas como deprecated, apague-as assim que o usuário concordar.

Quando a plataforma registrada for `ios`, `android` ou `adaptive`, carregue [ios.md](ios.md), [android.md](android.md) ou ambos antes de qualquer trabalho de design (`scripts/design-craft context` não tinha como saber a plataforma antes de PRODUCT.md existir).

### Gate de conclusão

Verifique se PRODUCT.md existe no caminho resolvido com o registro confirmado antes de carregar new-work ou retomar shape/build. Nunca substitua por notas de entrevista, pacotes de planejamento ou prosa de design.

## Passo 5: Registrar padrões de fluxo de trabalho

Quando geração de imagens estiver disponível (uma ferramenta nativa de imagem do harness ou `IMAGE_GEN_AVAILABLE` vindo de `scripts/design-craft context`; boot silencioso não descarta ferramentas nativas do harness) e nenhum `buildPath` estiver registrado ainda, pergunte uma vez como sua **própria pergunta separada** (nunca dentro da rodada de stack) como novas **landing pages e superfícies de vitrine** devem começar (telas de app e documentos são sempre code-first). Apresente o tradeoff de forma direta: **comp-first** (uma imagem define o padrão antes do código; composição mais ousada, mais lento, o build precisa corresponder à imagem) ou **code-first** (construir direto a partir do contrato de direção e auditar ao final; mais enxuto, mais rápido).

Mescle apenas a resposta explícita do usuário (`"buildPath": "comp"` ou `"buildPath": "code"`) em `.impeccable/config.json`. Nunca escreva `buildPath` em PRODUCT.md ou `## Stack`, e nunca salve uma recomendação não respondida. Se não respondido, não registre nada e informe em uma linha qual caminho esta sessão está usando (`comp-first` em landing/vitrine quando houver geração de imagens, `code-first` em app/documento) e que isso não foi salvo; não definido é um estado válido (o toggle da página de decisão sobrescreve uma única sessão, e a oferta única do new-work salva na primeira troca). Respeite silenciosamente qualquer `buildPath` existente em `.impeccable/config.json` ou `.impeccable/config.local.json`. Sem geração de imagens, code-first é o único caminho.

Configure o modo live quando útil: pule projetos nativos ou não executáveis, deixe configurações existentes intocadas, caso contrário siga [live.md](live.md) (edições de CSP ainda exigem consentimento).

## Passo 6: Encerrar ou retomar

Resuma os fatos capturados e os indecisos sem oferecer DESIGN.md só porque ele está ausente. Diga ao usuário uma vez quais arquivos commitar: PRODUCT.md, DESIGN.md, `.impeccable/config.json`, `.impeccable/surfaces/`, `.impeccable/design.json`, `.impeccable/live/config.json` e `.impeccable/critique/ignore.md` (evite um gitignore amplo de `.impeccable/`; diretórios de runtime se ignoram sozinhos e `.impeccable/config.local.json` fica local).

Recomende o próximo passo a partir do estado real:
- Projeto vazio/inicial: peça a primeira superfície a construir, ou `/design-craft shape <surface>` para um brief sem código.
- UI existente coerente sem DESIGN.md: `/design-craft document` se quiser registrar o sistema atual.
- Superfície existente precisando de trabalho: indique o melhor comando de escopo.
- Projeto web executável pronto para iteração: `/design-craft live`.

Se outro comando chamou o init, retome sem rodar novamente `scripts/design-craft context`.
