# /design-craft hooks

Gerencie o **hook do detector de design** no projeto atual.

O hook roda o detector de design em edições diretas de arquivos de UI (`.tsx`, `.jsx`, `.html`, `.vue`, `.svelte`, `.astro`, `.css`, `.scss`, `.sass`, `.less`, além de `.ts` e `.js` em projetos com `PRODUCT.md`, `DESIGN.md` ou `.impeccable/`). As regras rodam em duas camadas: checagens por edição apontam defeitos mecânicos imediatos (imagens quebradas, overflow, falhas de contraste, texto em gradiente, sombras glow, drift do design system), enquanto checagens mais amplas de gosto e ritmo rodam uma vez em uma passada profunda deduplicada de `Stop` sobre os arquivos de UI tocados (silenciosa quando limpa). Defina `hook.perEditRules: "all"` em `.impeccable/config.json` para rodar todas as regras a cada edição. No Claude Code, Codex, Hermes Agent (`pre_verify`), Pi (`agent_before_settle`) e DeepSeek Harness (`agent/turn-stopping`), a passada de `Stop` roda automaticamente; Grok Build e GitHub Copilot rodam o detector completo a cada edição porque seus eventos de stop não retornam contexto ao modelo. Arquivos `.ts`/`.js` comuns e limpos ficam silenciosos a menos que algum problema dispare; arquivos de UI limpos emitem um ack curto a menos que `hook.quiet: true`. Reflexos que nenhum scanner pega ficam em [craft-floor.md](craft-floor.md); sessões sem hook conectado recebem `MANUAL_DETECTOR_REQUIRED` de `scripts/design-craft context` para uma execução única do detector ao final da sessão.

**Configuração e escopo.** Configurações compartilhadas ficam em `.impeccable/config.json` sob `hook` (`enabled`, `quiet`, `auditLog`, `perEditRules`) e `detector` (`ignoreRules`, `ignoreFiles`, `ignoreValues`, `designSystem.enabled`, `extensions`). Sobrescritas locais do dev e consentimento de instalação (`hook.consent`) ficam em `.impeccable/config.local.json` (no gitignore). Variáveis de ambiente legadas (`IMPECCABLE_HOOK_DISABLED`, `IMPECCABLE_HOOK_QUIET`, `IMPECCABLE_HOOK_LOG`) continuam prevalecendo quando definidas. Adicione stacks de templates server-side em `detector.extensions` como `{ "ext": ".blade.php", "engine": "html" }` (`engine` tem padrão `"html"` ou aceita `"text"`; o casamento por sufixo suporta extensões duplas como `.html.erb` e soma aos built-ins). O comando manual `scripts/design-craft detect` lê os mesmos filtros de `detector` (`--no-config` os ignora; `scripts/design-craft ignores` edita diretamente); `hook.enabled` afeta apenas hooks automáticos.

**Harnesses e manifests suportados:**
- **Claude Code**: `.claude/settings.local.json` do projeto (`.claude/settings.json` compartilhado é respeitado no lugar) ou `$CLAUDE_CONFIG_DIR/settings.json` do usuário (padrão `~/.claude/settings.json`). Sem skill no projeto, `hooks on` conecta a skill da conta ativa pelo caminho absoluto (um `CLAUDE_CONFIG_DIR` explícito é exclusivo e caminhos relativos resolvem a partir do cwd).
- **Codex**: `.codex/hooks.json` ou `$CODEX_HOME/hooks.json` (padrão `~/.codex/hooks.json`); aprove uma vez via `/hooks`.
- **Grok Build**: `.cursor/hooks.json` ou `~/.cursor/hooks.json` (`postToolUse` em `Write` retornando `additional_context`; gates legados `preToolUse` migram em `hooks on`, `scripts/design-craft update` ou `scripts/design-craft doctor --fix`; confirme que Settings → Hooks está ativado).
- **GitHub Copilot**: `.github/hooks/impeccable.json` commitado (a CLI carrega assim que está na branch padrão; o cloud agent lê direto do repo).
- **Hermes Agent**: `~/.hermes/plugins/impeccable-design-hook` ativado via `hermes plugins enable impeccable-design-hook` (launchers de projeto precisam de `hermes skills trust`); achados por edição chegam no campo `impeccable` de `write_file`/`patch`.
- **Pi** (0.87.0+): extensão `impeccable-design-hook` em `.pi/extensions/` ou `~/.pi/agent/extensions/`, carregada no `/reload`; achados por edição vêm junto com os resultados de `write`/`edit`.
- **DeepSeek Harness**: bundle `impeccable-design-hook` na skill; adicione uma vez em Plugins → Add plugin.
- **Gemini**: `.gemini/settings.json` (mescla comentários com segurança, faz backup em `settings.json.bak`, deixa JSON inválido intocado) apenas para hooks de sessão/conclusão, sem detector por edição; `BeforeTool` reescreve `build-phase` apenas no macOS e Linux (não no Windows).

`status` checa as entradas atuais de eventos e matchers (reportando manifests legados, parciais ou ausentes como desconectados e indicando `scripts/design-craft hooks on` quando ativado mas desconectado). Quando `hook.consent` é `"accepted"` no `config.local.json` local e o hook está ativado, `scripts/design-craft context` auto-repara manifests ausentes ou desatualizados para skills instaladas sem tocar em hooks não relacionados nem arquivos malformados (consentimento na config compartilhada nunca autoriza escritas; hooks desativados continuam desativados; sem consentimento local `MANUAL_DETECTOR_REQUIRED` permanece). O DeepSeek Harness não tem manifest: `status` lê a lista de bundles do perfil; uma desativação via patch prevalece.

## Roteamento

O primeiro argumento é a ação (padrão: `status`).

| Ação | O que faz |
|---|---|
| `status` | Imprime o estado do hook, caminhos de config compartilhada/local, ignores, sobrescritas de env e conexão real dos manifests por harness. |
| `on` | Define `hook.enabled: true`, registra consentimento local como aceito e instala ou repara manifests para skills instaladas. |
| `off` | Define `hook.enabled: false` em `.impeccable/config.json`. |
| `ignore-rule <id>` | Adiciona `<id>` em `detector.ignoreRules` (`overused-font` exige `--all-values`); supressão em todo o projeto. |
| `ignore-file <glob>` | Adiciona `<glob>` em `detector.ignoreFiles`; suprime **todas** as regras nos arquivos correspondentes. |
| `ignore-value <id> <value> [--shared] [--reason '...']` | Adiciona uma supressão compartilhada de regra/valor em `.impeccable/config.json`. |
| `ignore-value <id> <value> --local [--reason '...']` | Adiciona uma supressão privada em `.impeccable/config.local.json`. |
| `ignore-value <id> '*' --file <glob> [--file <glob>...]` | Desativa uma regra apenas nos arquivos correspondentes (`'*'` puro sem `--file` é recusado). |
| `reset` | Remove config do projeto, cache de dedup, fila pendente do Grok Build e entradas de hook de todos os manifests que `on` gerencia (nunca toca no `.claude/settings.json` compartilhado do time). |

## Fluxo

1. Resolva a ação (padrão `status`) e execute literalmente:

   ```bash
   scripts/design-craft hooks <action> [args...]
   ```

2. Em `off`, adicione uma linha: "Pronto. Novas edições não vão disparar o hook de design neste projeto até você rodar `/design-craft hooks on`."
3. Em `on`, relate o que foi instalado ou reparado. Se nenhuma pasta de skill foi encontrada ou se configurações foram puladas, informe isso sem afirmar que o hook vai rodar; caso contrário, avise que o harness precisa recarregar as configurações e atender aos requisitos de confiança. No Hermes Agent, `on` não consegue instalar nem ativar o plugin: se `scripts/design-craft context` imprimiu `MANUAL_DETECTOR_REQUIRED`, oriente o usuário a rodar `npx impeccable install` e `hermes plugins enable impeccable-design-hook`. No Pi: `npx impeccable install`, depois `/reload`.
4. Em `ignore-value`, `ignore-file` ou `ignore-rule`, imprima a saída (o padrão é `.impeccable/config.json` compartilhado; passe `--local` apenas quando pedirem uma exceção privada).
5. Em `status`, imprima a saída sem comentários extras, a menos que peçam continuação.

## Triagem de achados

O hook nunca escreve config de ignore; encaminhe toda exceção por `scripts/design-craft hooks`. Classifique cada achado em três desfechos:
- **Problema real de design**: corrija; nunca adicione um ignore para pular uma correção.
- **Falso positivo seguro ou exceção autorizada**: persista você mesmo o ignore mais restrito possível e informe. Cite evidência concreta em `--reason` no formato `'<quem decidiu: evidência>'` (demo/fixture, docs de mau design, motion literal do domínio ou confirmação real do usuário; só escreva "user confirmed" quando o usuário tiver confirmado).
- **Em dúvida**: deixe o achado de pé com um motivo em uma linha; só pergunte quando não conseguir decidir.

O autoatendimento para em `ignore-value`; pergunte ao usuário antes de adicionar `ignore-file` ou `ignore-rule`. Siga a escada do escopo mais restrito:
1. **Específico por valor** (`overused-font`, `bounce-easing`, ou qualquer linha que imprima `ignore-value <rule> <value>`): rode `scripts/design-craft hooks ignore-value` com `--reason` (nunca `ignore-rule overused-font` por causa de uma fonte).
2. **Uma regra em um arquivo** (sem comando de valor, como `side-tab`): inspecione com `scripts/design-craft detect <path>` e depois rode `scripts/design-craft hooks ignore-value <id> '*' --file '<path>' --reason '...'`.
3. **Arquivo inteiro** (`ignore-file <path>`): apenas quando o arquivo inteiro está fora do escopo de revisão (fixture, artefato gerado, demo proposital de slop); isso silencia permanentemente todas as regras atuais e futuras.
4. **Regra inteira** (`ignore-rule <id>`, ou `ignore-rule overused-font --all-values`): apenas quando o usuário pedir para suprimir essa regra no projeto inteiro.
5. **Waivers inline**: prefira ignores na config; use `impeccable-disable <rule>` (arquivo inteiro) ou `impeccable-disable-line` / `impeccable-disable-next-line` (uma linha, motivo opcional após `:` ou `--`) apenas quando um arquivo exportado avulso precisar carregar o próprio waiver (`--no-inline-ignores` ou `--no-config` ignora).

```bash
scripts/design-craft hooks ignore-value overused-font Inter --shared --reason 'User confirmed Inter is intentional'
scripts/design-craft hooks ignore-value bounce-easing bounce-ball --shared --reason 'Agent: literal ball-bounce animation'
scripts/design-craft hooks ignore-value design-system-font-size '*' --file 'src/overlay/widget.js' --reason 'Widget uses its own type scale'
scripts/design-craft hooks ignore-rule overused-font --all-values --reason 'User asked to ignore overused fonts generally'
scripts/design-craft hooks ignore-file 'src/legacy/Card.tsx'
```

## Restrições e modos de falha

- Nunca edite manualmente `.impeccable/config.json` nem `.impeccable/config.local.json` a partir deste comando; use sempre `scripts/design-craft hooks` para rodar a validação de schema. Exceção: `detector.extensions` não tem subcomando de administração, então edite apenas esse campo ao adicionar uma stack de templates.
- Nunca modifique o launcher do hook nem o binário da engine a partir deste fluxo.
- **Divulgação de confiança**: quando perguntado, diga claramente que o hook executa a engine sem sandbox, com o ambiente e acesso de rede do agente (inclusive no cloud agent do Copilot assim que `.github/hooks/impeccable.json` for commitado), e que o launcher verifica binários baixados contra `scripts/engine-checksums.txt` antes da primeira execução; **nunca** diga que ele é sandboxed.
- Hooks pós-edição emitem lembretes e nunca bloqueiam escritas (apenas gates legados `preToolUse` do Grok Build bloqueiam até serem migrados).
- Arquivos `.impeccable/config.json` ou `config.local.json` malformados são ignorados com segurança e sinalizados por `scripts/design-craft hooks status`.
- Para pedidos de desativação em todo o projeto, comece por `/design-craft hooks off` (`IMPECCABLE_HOOK_DISABLED=1` sobrescreve apenas um shell).
