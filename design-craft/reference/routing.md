# Orientação de comandos

## Perguntas sobre o fluxo <a id="workflow-questions"></a>

Dê orientação sem executar comandos; o menu abaixo serve apenas para invocações sem argumento. Consulte as referências de comandos relevantes quando precisar de pré-requisitos e escopo. Se o usuário também pedir execução, siga esse pedido.

## Roteamento sem argumentos: o menu sensível ao contexto

Leia isto quando o usuário invocar `/design-craft` sem argumento. Ele está perguntando "o que devo fazer?". Monte um menu sensível ao contexto em vez de estático.

O setup já rodou `scripts/design-craft context`. Se ele retornou `NO_PRODUCT_MD`, abra o menu com `/design-craft init` (uma linha explicando por quê) e mostre o restante abaixo; nunca entre em `init` silenciosamente. Caso contrário, rode `scripts/design-craft signals` uma vez, abra com os **2-3 próximos comandos de maior valor** (uma linha de motivo para cada um a partir dos sinais) e depois mostre o menu completo por categoria: Build (`shape`, `init`, `document`, `extract`; `craft` depreciado), Evaluate (`critique`, `audit`), Refine (`polish`, `bolder`, `quieter`, `distill`, `harden`, `onboard`), Enhance (`animate`, `colorize`, `typeset`, `layout`, `delight`, `overdrive`), Fix (`clarify`, `adapt`, `optimize`), Iterate (`live`, `generate`). **Nunca execute um comando automaticamente; aguarde confirmação.**

Raciocine sobre os sinais; não existe pontuação para obedecer:

- `setup.hasDesign` false enquanto `setup.hasCode` true → `document` (capturar o sistema visual).
- `critique.latest` é `null` → o projeto nunca foi criticado; para um projeto já configurado com uma superfície real, oferecer `/design-craft critique <surface>` é um ótimo padrão.
- `critique.latest` com `score` baixo ou `p0` / `p1` diferente de zero → `polish` (lê esse snapshot como backlog e fecha quando ficar obsoleto ou zerado).
- `git.changedFiles` apontando para uma superfície → direcione `audit` ou `polish` especificamente para esses arquivos, citando-os.
- `devServer.running` true → `live` está disponível para iteração no navegador, e `generate` para rodadas pontuais de variantes em um elemento nomeado; se false, não lidere com nenhum dos dois. **`live`, `generate` e o `scripts/design-craft detect` embutido são exclusivos para web.** Se `setup.platform` for `ios`, `android` ou `adaptive`, não lidere com nenhum deles; o overlay de navegador e o motor de regras HTML não se aplicam a código de app nativo.
- Nos demais casos, agrupe por intenção (construir novo / melhorar o que existe / iterar visualmente), adaptado à superfície atual e a `setup.platform`.

**Se `scan.targets` não estiver vazio e `setup.platform` não for `ios`/`android`/`adaptive`, rode `scripts/design-craft detect --json <scan.targets, each single-quoted>` uma vez** (o detector embutido em arquivos locais: sem rede, sem npx; ele lê HTML/CSS, então pule em projetos nativos). `scan.via` informa o que eles são: `git-changes` (arquivos de marcação/estilo na sua árvore modificada, o conjunto mais relevante), `source-dir` (ex.: `src`, `app`), `html` ou `root`. Incorpore os achados nas suas escolhas: muitos achados de qualidade / contraste → `audit` ou `polish`; uma família específica de slop → o comando correspondente (texto em gradiente ou eyebrows → `quieter` / `typeset`, paleta chapada ou cinza → `colorize`, e assim por diante). É um sinal real e atual, bem melhor do que chutar. Se o `detect` der erro ou a árvore for grande e lenta, pule e recomende que o usuário rode `audit` por conta própria; nunca bloqueie a sugestão por causa disso.

Mantenha em 2-3 recomendações diretas com o comando exato a digitar. O menu fica como apoio; a recomendação é o destaque.
