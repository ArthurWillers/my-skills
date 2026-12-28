# /design-craft doctor

Relate e repare o drift entre os artefatos de design-craft deste projeto (`PRODUCT.md`, `DESIGN.md`, `.impeccable/design.json`, `.impeccable/config.json`, briefs de superfície e o design hook) e o que a versão instalada lê. Isso é manutenção, não design: não redesenhe nada, abra apenas os arquivos que o relatório citar e não rode nenhum outro comando como efeito colateral.

Mantenha separados três tipos de drift: **versão da ferramenta** (`UPDATE_AVAILABLE` no boot; resolvido por `npx scripts/design-craft update` ou pelo gerenciador de plugins, não pelo doctor), **drift de schema** (campos antigos, campos esperados ausentes, caminhos aposentados; em sua maioria auto-reparados aqui) e **drift de verdade** (o código ultrapassou os docs; encaminhe uma lacuna específica para `document` no caso de `DESIGN.md`, ou `init` no caso de `PRODUCT.md`).

## Passo 1: Execute a verificação

```bash
scripts/design-craft doctor --json
```

Passe `--target <path>` para um workspace nomeado em monorepo, arquivo ou rota, para não escanear a raiz errada. A saída traz `findings` (`id`, `artifact`, `path`, `severity`, `summary`, `fix`) e `workspaces` do monorepo. Se `ruleRegistryAvailable: false`, informe que os IDs de regras ignoradas não puderam ser validados. Se `findings` estiver vazio, diga isso em uma linha e pare.

## Passo 2: Aja conforme a severidade

A severidade determina a ação, não a urgência; relate os três grupos em uma única passada (achados não são erros):
- **`auto`**: rode `scripts/design-craft doctor --fix` uma vez sem pedir permissão e relate em uma linha o que mudou.
- **`mention`**: descreva cada achado em uma frase com o fix oferecido (não precisa de decisão agora).
- **`route`**: informe o comando de destino e a lacuna exata que ele fecha; só rode se for pedido neste turno (`init` e `document` são interativos, nunca autônomos).

## Passo 3: Regras por tipo de achado

- **Campos depreciados** (`## Register`): vinculante, não estilístico. Trate o campo como ausente em todas as decisões, independentemente do valor, e ofereça remover a seção.
- **Drift de verdade (`design-md-dead-path`, `design-md-color-drift`)**: informe o arquivo ausente ou o token de cor sem correspondência exato. Nunca reescreva `DESIGN.md` como efeito colateral (isso é responsabilidade de `document` ou de correções no código); avalie o restante de `DESIGN.md` contra o código atual apenas se pedido.
- **Herança (`workspace-context-inherited`)**: comportamento intencional, não defeito; cabe ao usuário decidir se um único `PRODUCT.md` cobre múltiplos apps.
- **Compactação (`design-md-sprawl`)**: rode `scripts/design-craft design-compact` (com o `--target` do Passo 1) para mostrar a economia proposta e só passe `--write` após consentimento explícito (o original vai para `.impeccable/design-full.md`).

## Notas sobre monorepo

- `workspace-platform-native-evidence`: um workspace com arquivos de build nativo herdando um registro raiz `web` nunca carrega [ios.md](ios.md) nem [android.md](android.md); corrija criando um `PRODUCT.md` filho nesse workspace.
- `config-project-roots-match-nothing`: nenhum glob de `projectRoots` deu match, caindo silenciosamente na raiz do repo; informe os padrões e pergunte quais diretórios eles deveriam casar.
- `config-invalid-build-path` e `config-build-path-unset`: controlam `buildPath` (`comp` ou `code`) em `.impeccable/config.json` (ou no local `.impeccable/config.local.json`, que sobrescreve). `buildPath` controla apenas superfícies Persuade/Experience (Operate/Read continuam guiadas por código). Informe os valores inválidos exatos (valores não lidos não invertem o padrão); quando não definido, ofereça escolha apenas se houver geração de imagem disponível nas suas ferramentas.
- Mostre a tabela `workspaces` (contexto próprio, herdado ou nenhum) antes de propor mudanças de workspace.

## Desativando a checagem de boot

`scripts/design-craft context` roda semanalmente um subconjunto leve no boot. Silencie via `"stalenessCheck": false` em `.impeccable/config.json` ou `IMPECCABLE_NO_STALENESS_CHECK=1` (`doctor` continua rodando sob demanda). O launcher usa o binário empacotado ou baixado uma única vez, sem precisar de runtime Node.
