### Objetivo

Resolver um alvo estável, rodar duas avaliações independentes, sintetizar uma crítica de design, persistir um snapshot e perguntar ao usuário o que melhorar a seguir. A resposta no chat é o entregável principal; o snapshot persistido é o arquivo histórico dela.

### Invariantes rígidas

- Tanto a Avaliação A (revisão de design) quanto a Avaliação B (detector e evidência de navegador) são obrigatórias. Plataformas nativas rodam apenas a A (veja Orquestração das avaliações).
- Sempre que uma ferramenta de sub-agent estiver exposta, Avaliação A e Avaliação B DEVEM rodar como dois sub-agents isolados. Rodar inline quando existe ferramenta de sub-agent é uma execução degradada e é proibido, salvo se não houver ferramenta de sub-agent (ou o usuário tiver recusado em harnesses que pedem permissão).
- Toda execução degradada DEVE abrir o relatório com `⚠️ DEGRADED: single-context (<reason>)` na primeira linha. Uma crítica degradada silenciosa é uma crítica falha.
- A Avaliação A precisa concluir antes que achados do detector entrem na síntese, para que achados determinísticos nunca ancorem o julgamento de design.
- Pular `scripts/design-craft detect` faz a crítica falhar, salvo se a plataforma for nativa ou se o detector estiver ausente ou quebrar após uma tentativa real.
- Alvos visualizáveis exigem inspeção no navegador quando disponível. Qualquer servidor local iniciado apenas para a crítica deve rodar em background, registrar seu método de parada e ser encerrado antes de reportar, a menos que o usuário peça para mantê-lo. Nunca afirme que existe um overlay visível a menos que a injeção de script tenha dado certo e o detector tenha rodado na página.
- Escreva o relatório inteiro primeiro e coloque as perguntas de fechamento por último, sem nada depois delas, porque texto emitido após uma pergunta estruturada fica retido até o usuário responder. Uma execução que termine sem perguntas direcionadas nem uma linha literal `Questions skipped: <reason>` está incompleta.

### Setup

1. **Resolva o alvo** para um caminho de arquivo ou URL concreto, preferindo um caminho de código-fonte a uma URL de servidor de desenvolvimento quando ambos apontarem para a mesma superfície, porque caminhos ficam estáveis enquanto portas mudam.
2. **Confirme que o alvo gera um slug limpo**:
   ```bash
   scripts/design-craft critique-storage slug '<resolved-path-or-url>'
   ```
   Passe o alvo resolvido diretamente aos comandos seguintes e nunca escreva um slug na mão; se isso sair com código diferente de zero, pule a persistência e a tendência nesta execução e continue a crítica.
3. **Leia `.impeccable/critique/ignore.md`** se existir e descarte silenciosamente os achados correspondentes. É a única entrada de execuções anteriores que a revisão e suas notas consomem.

### Orquestração das avaliações

**Plataformas nativas** (`ios` / `android` / `adaptive`): a Avaliação B não se aplica porque `scripts/design-craft detect` e o overlay de navegador leem apenas marcação web. Rode apenas a Avaliação A neste contexto e pule os dois gates de sub-agent abaixo, incluindo a pergunta de permissão do Codex; este é o método nativo completo e não leva banner de execução degradada. Não rode `scripts/design-craft detect` em código-fonte nativo porque sua saída vazia parece limpa.

Delegue Avaliação A e Avaliação B a sub-agents separados que nunca veem a saída um do outro, e retenha os achados do usuário até a síntese.

Gate de sub-agent (todos os harnesses):
- Salvo sobrescrita abaixo, lance A e B como dois sub-agents isolados em paralelo sempre que uma ferramenta de sub-agent estiver exposta.
- Apps desktop (veja **Apps desktop** em Avaliação B) rodam em sequência em vez de paralelo para que ambos os agentes não controlem a mesma janela ao mesmo tempo: prepare a janela, rode A até ela restaurar a janela e então rode B. Como ambos continuam sendo sub-agents isolados, isso não é degradado.
- Se e somente se nenhuma ferramenta de sub-agent estiver exposta (ou o usuário tiver recusado), faça fallback sequencial: leia [critique-rubric.md](critique-rubric.md), conclua a Avaliação A, depois rode a Avaliação B, sintetize e emita o banner degradado. Sempre declare o método no cabeçalho do relatório.

<codex>
Gate de sub-agent do Codex (sobrescreve o padrão acima):
- Pedir permissão é normal, não degradado. Se `spawn_agent` estiver exposto e o usuário já tiver permitido sub-agents, lance A e B imediatamente (em sequência para apps desktop).
- Caso contrário, se `spawn_agent` estiver exposto, pergunte uma vez: "Esta crítica foi projetada para rodar dois sub-agents independentes para uma avaliação sem ancoragem. Posso usar sub-agents nesta crítica?" Pare até o usuário responder. Se recusado, rode em sequência com `⚠️ DEGRADED: single-context (sub-agents declined by user)`.
- Se `spawn_agent` estiver indisponível, rode em sequência com `⚠️ DEGRADED: single-context (spawn_agent unavailable in this session)`. Se o spawn falhar após permissão, rode em sequência com `⚠️ DEGRADED: single-context (sub-agent spawn failed: <exact error>)`.
- Prefira `fork_context: false` com prompts autocontidos (cwd, alvo, URL ativa, referências, contexto do produto e contrato de saída). Ao usar `fork_context: true`, omita `agent_type`, `model` e `reasoning_effort`.
</codex>

**Execução somente leitura ou delegada:** Quando a execução não puder lançar agentes, escrever no repo ou perguntar ao usuário (subagent, CI ou headless), mantenha o caminho nativo acima se for nativo; caso contrário leia [critique-rubric.md](critique-rubric.md), rode a Avaliação A inline abrindo com `⚠️ DEGRADED: single-context (delegated read-only run)`, rode a Avaliação B via `detect --json` no código-fonte mais `detect --json <url> --viewport <WxH>` nos viewports alvo (390x844 para celular) sem live-server ou overlay, pule a persistência de snapshot (anotado em Notas da execução) e encerre com `Questions skipped: delegated run`.

Quando houver automação de navegador disponível, cada avaliação abre sua própria aba nova em vez de reutilizar uma aba existente (exceto apps desktop).

### Avaliação A: Revisão de design

Leia os arquivos de código relevantes e inspecione visualmente a página ativa quando houver automação de navegador disponível; pense como um diretor de design. Quando o app não puder rodar e existirem goldens de regressão visual ou fixtures de screenshot commitados, inspecione-os e verifique alvo e atualidade em relação aos tokens, CSS, componentes ou assets atuais.

Avalie:
- **Especificidade do design:** A composição, a interação e a linguagem visual estão ancoradas neste produto, ou um produto sem relação poderia usar tudo igual? Julgue isso antes de ver a saída do detector.
- **Design holístico:** Hierarquia, arquitetura da informação, adequação emocional, descobrabilidade, composição, tipografia, cor, acessibilidade, estados, copy e edge cases.
- **Carga cognitiva:** Consulte a Avaliação de Carga Cognitiva em [critique-rubric.md](critique-rubric.md) e reporte falhas do checklist e pontos de decisão com mais de quatro opções visíveis.
- **Jornada emocional:** Regra do pico-fim, vales emocionais e segurança em momentos de alto risco.
- **Heurísticas de Nielsen:** Consulte o Guia de Pontuação das Heurísticas em [critique-rubric.md](critique-rubric.md) e pontue todas as dez heurísticas de 0 a 4, marcando qualquer heurística que a regra de aplicabilidade do modo permitir como `n/a` em vez de forçar uma nota.
- **Sinais de alerta por persona:** Selecione personas usando a tabela em [critique-rubric.md](critique-rubric.md), mais 1 a 2 personas específicas do projeto de `## Users` do PRODUCT.md quando existir, e percorra a ação principal com cada uma.

Passe o caminho para [critique-rubric.md](critique-rubric.md) quando a Avaliação A rodar em um sub-agent para que o pai não precise carregá-lo; leia-o diretamente quando a A rodar inline ou em alvos nativos.

Reporte cada defeito como seu próprio achado (`F1`, `F2`, e assim por diante) com severidade P0-P3, heurística, localização, o que está errado e o conserto, sem limitar nem agrupar, para que a próxima execução consiga verificar cada um. Para toda heurística abaixo de 4, nomeie os achados cujos consertos rendem o próximo ponto (`F3, F7 -> 3`), P0 e P1 primeiro. Retorne o veredito de especificidade do design, notas das heurísticas com próximos pontos, carga cognitiva, jornada emocional, 2 a 3 pontos fortes, todos os achados, sinais de alerta por persona e perguntas provocativas.

### Avaliação B: Detector e evidência de navegador

Em alvos web, a Avaliação B é obrigatória e deve permanecer isolada da Avaliação A até que ambas terminem.

Varredura via CLI:
```bash
scripts/design-craft detect --json '[target]'
```
Passe arquivos ou diretórios de marcação como `[target]` (nunca arquivos somente CSS); pule a varredura CLI para URLs e use visualização no navegador; reduza o escopo ou pergunte em árvores com 500+ arquivos escaneáveis. Exit 0 significa sem achados e exit 2 significa achados; reporte sempre o que foi escaneado (arquivos, URLs e viewports) em vez de chamar uma varredura vazia de limpa, porque o detector não julga layout. Se o detector estiver ausente ou falhar ao carregar, reporte a varredura determinística como indisponível e continue com a revisão no navegador e manual.

A visualização no navegador é obrigatória para alvos visualizáveis quando houver automação de navegador disponível (prefira uma URL localhost a `file://`, salvo se o navegador suportar `file://`):
1. Abra uma aba nova e navegue, preferindo ferramentas nativas de screenshot do navegador antes de scripts customizados de Playwright ou Puppeteer.
2. Teste a injeção mutável definindo `document.title` e anexando uma tag `<script>`; APIs de evaluate somente leitura não contam. Se mutação não estiver disponível, pule o live-server e a injeção e reporte o sinal de fallback.
3. Se a mutação funcionar, inicie `scripts/design-craft live-server --background`, apresente o navegador se suportado, rotule `[Human]`, role até o topo, injete `http://localhost:PORT/detect.js`, aguarde 2 a 3 segundos, leia as mensagens de console `impeccable` e então rode `scripts/design-craft live-server stop --keep-inject` (usando `--keep-inject` para que uma crítica somente leitura nunca edite o HTML de entrada do projeto).
4. Se nenhuma linha `[impeccable]` aparecer, ou aparecer apenas `detector core unavailable`, inspecione os logs de console sem filtro: em caso de violação de CSP para `detect.js` ou WebAssembly, reporte `overlay blocked by CSP`, sugira servir sem esse header sem fazer proxy nem remover headers por conta própria e pule as páginas restantes; caso contrário reporte o erro observado como sinal de fallback.
5. Em alvos com múltiplas telas, injete em 3 a 5 páginas representativas.

**Alinhamento** (URLs, inclusive em execução delegada): rode `scripts/design-craft measure align <url>` e `measure optical` por página e viewport (`--selector` se houver escopo); pare em 0 ocorrências. Senão rode novamente com `--overlay <tmp>.png` (válido em execução delegada) e leia cada recorte. Recortes de outra página ou estado (uma tela de login) significam que não foi medido; diga isso. Caso contrário mantenha um candidato, com o caminho do recorte em `Onde`, apenas se o recorte mostrar o desvio em 1x; os demais são falsos positivos.

**Apps desktop** (Electron, NW.js, CEF, WebView2): abra com uma porta DevTools somente local (`--remote-debugging-port=9222`, ou `WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS=--remote-debugging-port=9222` no WebView2, vinculada a 127.0.0.1 com dados de teste), prepare o estado com a janela visível na tela para que as leituras de contraste de pixel rodem, escaneie com `scripts/design-craft detect --cdp 9222 --target '<URL or title fragment>' --json` e capture screenshots via CDP (`Page.captureScreenshot`) sem overlay de live-server. Rode A e depois B em turnos e restaure o estado da janela após cada um. Tauri no macOS (WKWebView) e Linux (WebKitGTK) não expõem CDP: rode apenas a Avaliação A e a varredura de código-fonte e anote isso em Notas da execução.

<codex>
Nota do navegador no Codex: Use a skill Browser e pule `file://`. Chame `visibility.set(true)` apenas depois que a injeção mutável for confirmada e verifique com `get()`. Leia os resultados com `tab.dev.logs({ filter: "impeccable" })` e erros de fallback com `tab.dev.logs()` sem filtro. A superfície `evaluate(...)` do Playwright é somente leitura; não conte com ela para mutação.
</codex>

Retorne achados e contagens do CLI, achados de console do navegador, falsos positivos e passos de navegador pulados ou falhos com motivos concretos. Reutilize achados CLI aproveitáveis da Avaliação B em vez de rodar `scripts/design-craft detect` novamente no pai.

<codex>
Prestação de contas de falhas no Codex: As Notas da execução finais devem reportar slug do alvo, lista de ignore, independência das avaliações, detector CLI, visibilidade do navegador, injeção de overlay, limpeza do live-server, limpeza de arquivos temporários e qualquer sinal de fallback. Não rode checagens de status do repo nem verificações sem relação depois de montar o relatório.
</codex>

### Gerar relatório combinado de crítica

Sintetize as duas avaliações em uma crítica coesa de diretor de design em vez de concatená-las, apontando concordâncias, problemas que só o detector pegou e falsos positivos do detector. Apresente o relatório estruturado completo no chat em vez de um resumo com link.

<codex>
Nota de resposta final no Codex: `$design-craft critique` produz um artefato de relatório completo, então a resposta no chat deve ultrapassar o tamanho de um fechamento conciso. Nunca dê o título "Critique Summary" (ou "Resumo da Crítica") a menos que peçam um resumo.
</codex>

#### Proveniência no cabeçalho do relatório

Declare o método na primeira linha:
- Dual-agent: `Method: dual-agent (A: <agent-id> · B: <agent-id>)`
- Degradado: `⚠️ DEGRADED: single-context (<reason>)`
- Nativo: `Method: design review only (detector not applicable, native platform)`

#### Nota de Saúde do Design
> *Use as notas da Avaliação A e as bandas de nota em [Pontuando o relatório](#pontuando-o-relatório).*

| # | Heurística | Nota | Problema principal |
|---|-----------|-------|-----------|
| 1 | Visibilidade do status do sistema | ? | [achado específico e próximo ponto, ou "n/a" se sólido] |
| 2 | Correspondência entre sistema e mundo real | ? | |
| 3 | Controle e liberdade do usuário | ? | |
| 4 | Consistência e padrões | ? | |
| 5 | Prevenção de erros | ? | |
| 6 | Reconhecimento em vez de memorização | ? | |
| 7 | Flexibilidade e eficiência de uso | ? | |
| 8 | Estética e design minimalista | ? | |
| 9 | Recuperação de erros | ? | |
| 10 | Ajuda e documentação | ? | |
| **Total** | | **??/[máximo aplicável]** | **[Banda de nota]** |

O máximo aplicável é 4 vezes o número de heurísticas pontuadas (nunca imprima `/40` sobre um conjunto parcial). Pontue com honestidade: 4 significa genuinamente excelente, e a maioria das interfaces reais fica entre 20 e 32 de 40. Em superfícies `Persuade` e `Experience`, as heurísticas 7, 10 ou qualquer heurística genuinamente inaplicável podem ser marcadas como `n/a` com uma linha de justificativa, renormalizando o total e a banda de nota (por exemplo **24/32**) e registrando tanto `max_score` quanto `na_heuristics` no snapshot.

#### Veredito de especificidade do design

**Comece aqui.** Diga se o trabalho parece criado para este produto ou intercambiável dentro da categoria.
- **Avaliação do LLM:** Avaliação sem ancoragem sobre coerência, mesmice estrutural, escolhas intercambiáveis de categoria e caráter de produto desperdiçado.
- **Varredura determinística:** Resuma contagens do detector, localizações de arquivos, problemas novos encontrados e falsos positivos. Em plataformas nativas, escreva `not applicable (native platform)`.
- **Overlays visuais:** Se a injeção funcionou, informe que os overlays estão visíveis na aba **[Human]** e resuma a saída do console; se a injeção falhou, diga que não há overlay confiável disponível e informe o sinal de fallback.

#### Impressão geral
Uma reação direta cobrindo o que funciona, o que falha e a maior oportunidade isolada.

#### O que está funcionando
Destaque 2 a 3 pontos fortes específicos e por que funcionam.

#### Problemas prioritários
Liste os 3 a 5 problemas de maior impacto em ordem de importância, marcados com **severidade P0-P3**:
- **[F? · P?] O quê:** Nomeie o problema com clareza.
- **Por que importa:** Como prejudica usuários ou objetivos do produto.
- **Conserto:** Correção concreta.
- **Comando sugerido:** Entre shape, init, document, extract, critique, audit, polish, bolder, quieter, distill, harden, onboard, animate, colorize, typeset, layout, delight, overdrive, clarify, adapt, optimize, live, generate.

#### Sinais de alerta por persona
> *Use as personas selecionadas na Avaliação A de [critique-rubric.md](critique-rubric.md) mais 1 a 2 personas do projeto de `## Users` e `## Brand Commitments` do PRODUCT.md quando PRODUCT.md tiver uma seção `## Users`.*

Percorra a ação principal com cada persona e nomeie os elementos e interações exatos que falham para ela, em vez de traços genéricos de persona.

#### Observações menores
Notas breves sobre problemas menores que valem o ajuste.

#### Perguntas para considerar
Perguntas provocativas que podem destravar soluções mais fortes.

#### Todos os achados
Informe a contagem total no chat (ou a tabela completa quando nenhum snapshot for salvo). Liste cada achado sobrevivente, um por linha: `| ID | P | H | Onde | O quê | Conserto |`.

#### Notas da execução
Apenas no chat final (exclua do corpo do snapshot persistido para que status de persistência obsoleto nunca seja arquivado). Reporte de forma compacta cada passo pulado ou falho com o motivo observado e o fallback usado, além do status final de gravação do snapshot e tendência.

Seja direto, específico e honesto: nomeie elementos exatos, diga o impacto no usuário, dê consertos concretos (nunca "considere explorar"), priorize sem pena e nunca suavize críticas.

### Entregar o relatório

Entregue o relatório completo no chat antes de rodar qualquer passo de persistência, porque escrever direto em arquivo sem entregar no chat faz o comando falhar. Continue após a persistência com a linha de tendência e as perguntas de fechamento.

### Desde a última execução

Apenas quando uma execução anterior deixou um snapshot: abra o `.impeccable/critique/*.md` mais recente cujo `target_identity` no frontmatter corresponda a este alvo, a menos que diga `closed: true`. Abra-o apenas depois de entregar o relatório e **nunca** altere as notas ou achados deste relatório. Confira cada linha da tabela `All Findings` (ou Priority Issues em snapshots mais antigos) contra o código atual ou o que as avaliações desta execução observaram, marcando cada ID anterior como `fixed`, `partly fixed`, `still open` ou `unchecked`.

### Persistir o snapshot

Salve o relatório em `.impeccable/critique/` para que `/design-craft polish` possa herdar os problemas prioritários dele. Pule se o slug do Setup tiver sido nulo e diga: `"Not saved: critique one page, component or file to keep its history."`

1. Escreva o relatório completo entregue (incluindo Desde a última execução e a tabela completa de Todos os achados, parando antes de Perguntar ao usuário e excluindo Notas da execução) em um arquivo temporário.
2. Escreva o JSON de metadados abaixo em um segundo arquivo temporário com sua ferramenta de arquivo (se só houver shell, use heredoc entre aspas; nunca coloque texto de página em um comando de shell) e rode o comando de gravação:
   ```
   {"target":"<user phrasing>","title":"<page title, or empty>","url":"<http(s) URL you viewed, or empty>","pr":"<PR number checked out, or empty>","heuristics":[{"n":<1-10>,"score":<0-4>}],"total_score":<n>,"max_score":<n>,"na_heuristics":"<comma-separated numbers, or empty>","p0_count":<n>,"p1_count":<n>,"p2_count":<n>,"p3_count":<n>}
   scripts/design-craft critique-storage write '<resolved target>' <body-file> --meta <meta-file>
   ```
   Use o `<title>` observado ou o primeiro h1 em `title`, omita heurísticas N/A, defina `max_score` como o máximo aplicável e conte `p*_count` a partir de Todos os achados. Para arquivos locais, o helper registra uma impressão digital exata do conteúdo para que `polish` detecte edições. Deixe o arquivo salvo aberto no disco (`polish` o fecha). Repita palavra por palavra qualquer `Saved to Impeccable: <link>`, `Not saved to Impeccable: <reason>` ou a linha de histórico Pro (incluindo `savedTo` do detect); `REPORTS OFF:` pula a leitura de tendência.
3. Apague ambos os arquivos temporários independentemente do resultado (reporte `temp-file cleanup failed: <reason>` se a exclusão falhar, sem bloquear).
4. **Leia a tendência** para dar contexto:
   ```bash
   scripts/design-craft critique-storage trend '<resolved target>' 5
   ```
   Adicione uma linha legível antes das perguntas (nunca despeje o JSON do helper):
   > **Tendência para `<slug>` (últimas 5 execuções): 24 → 28 → 32 → 29 → 32 (de 40)**
   > Gravado em `.impeccable/critique/<filename>`.
   Quando as entradas tiverem valores diferentes de `max_score` (ausente conta como 40), imprima cada denominador (`24/32 → 30/40`) e anote que os conjuntos de heurísticas diferiram. Na primeira execução, diga `"Primeira execução para este alvo, ainda sem tendência."` Erros de persistência nunca bloqueiam o encerramento da execução.

### Perguntar ao usuário

Na mesma mensagem após o relatório entregue e a linha de tendência, faça 2 a 4 perguntas concretas, ancoradas nos achados, com 2 a 3 opções cada. Pergunte diretamente ao usuário antes de adivinhar. Cubra direção de prioridade (principais categorias de problema), intenção de design (se apareceu descompasso de tom), escopo (top 3, apenas críticos ou todos os problemas) e restrições opcionais do que não tocar se muitas áreas forem afetadas. Nunca faça perguntas genéricas sobre público nem termine apenas com perguntas abertas.

Pular só é permitido quando o relatório tiver **menos de 3 Problemas prioritários** ou em uma execução somente leitura ou delegada. Emita ou as perguntas direcionadas ou a linha literal `Questions skipped: <reason>` nomeando a contagem ou a execução delegada.

### Ações recomendadas

Depois de receber as respostas, liste comandos priorizados dentre shape, init, document, extract, critique, audit, polish, bolder, quieter, distill, harden, onboard, animate, colorize, typeset, layout, delight, overdrive, clarify, adapt, optimize, live, generate alinhados às prioridades, escopo e restrições do usuário, mapeando cada Problema prioritário com contexto específico de foco, pulando comandos com zero problemas e terminando com `/design-craft polish` se qualquer correção tiver sido recomendada. Feche com:

> Você pode pedir para eu rodar um de cada vez, todos juntos ou na ordem que preferir.
>
> Rode `/design-craft critique` novamente depois das correções para ver sua nota subir.

---

## Material de referência

A Avaliação A pontua segundo [critique-rubric.md](critique-rubric.md).

### Pontuando o relatório

| Faixa de pontuação (de 40) | Porcentagem | Banda | O que significa |
|---|---|---|---|
| 36–40 | 90%+ | Excellent | Só polimento menor; pode publicar |
| 28–35 | 70%+ | Good | Corrija pontos fracos; base sólida |
| 20–27 | 50%+ | Acceptable | Precisa de melhorias relevantes antes de deixar usuários satisfeitos |
| 12–19 | 30%+ | Poor | Exige grande reforma de UX; experiência central quebrada |
| 0–11 | <30% | Critical | Precisa de redesign; inutilizável no estado atual |

Quando houver heurísticas marcadas como `n/a`, leia a banda pela porcentagem (por exemplo 24/32 dá 75%, que é Good).

#### Severidade dos problemas (P0–P3)

- **P0 (Bloqueante):** Impede completamente concluir a tarefa; corrija imediatamente.
- **P1 (Grave):** Causa dificuldade ou confusão relevante; corrija antes do lançamento.
- **P2 (Menor):** Incômodo com contorno possível; corrija na próxima passada.
- **P3 (Polimento):** Bom corrigir, sem impacto real no usuário; corrija se houver tempo.

Regra prática: se um usuário abriria chamado no suporte por causa disso, é no mínimo P1.
