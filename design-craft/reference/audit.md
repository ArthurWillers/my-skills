Execute verificações **técnicas** sistemáticas de qualidade e gere um relatório abrangente. Não corrija problemas; documente-os para outros comandos resolverem.

Isto é uma auditoria em nível de código, não uma crítica de design. Verifique o que é mensurável e verificável na implementação.

**Apenas web.** Plataformas nativas (`ios` / `android` / `adaptive`) seguem [audit.native.md](audit.native.md); se o projeto for nativo, mude para ele agora.

## Varredura diagnóstica

Execute verificações abrangentes em 5 dimensões e pontue cada uma de 0 a 4 usando os critérios abaixo. Quando o app não puder rodar e existirem goldens de regressão visual ou fixtures de capturas commitados, inspecione-os e verifique se estão atualizados em relação aos tokens, CSS, componentes ou assets atuais.

### 1. Acessibilidade (A11y)

Regras e método em [acessibilidade.md](acessibilidade.md); aqui só a pontuação. Separe no relatório o que foi checado por ferramenta, por pessoa (teclado/leitor) e o que ficou sem checar.

**Verifique**:
- **Problemas de contraste**: Contraste de texto < 4.5:1 (< 3:1 em texto grande), incluindo metadados pequenos (11–13 px) e títulos de seção — nunca cinza claro sobre fundos texturizados/pontilhados
- **Motion e movimento reduzido**: Verifique em desktop e mobile assistindo em velocidade normal (capturas estáticas nunca aprovam motion): transições rastreadas fazem morph perceptível (250–450 ms, conforme [morph.md](morph.md)); `prefers-reduced-motion` preserva estado/feedback via fade curto ou troca direta (sinalize cortes globais de `0.01ms`, piscadas ou motion bloqueante)
- **ARIA e estados de controle**: Roles, nomes acessíveis e estados corretos; switches desligados vs. desabilitados visualmente distintos; controles só com ícone têm nome acessível (+ rótulo/tooltip em listas densas)
- **Navegação por teclado**: Indicadores de foco ausentes, ordem de tab ilógica, armadilhas de teclado
- **HTML semântico**: Hierarquia de headings incorreta, landmarks ausentes, divs no lugar de buttons
- **Texto alternativo**: Descrições de imagem ausentes ou ruins
- **Problemas em formulários**: Inputs sem rótulo, mensagens de erro ruins, indicadores de obrigatoriedade ausentes

**Pontuação 0-4**: 0=Inacessível (falha WCAG A), 1=Lacunas graves (poucos rótulos ARIA, sem nav por teclado), 2=Parcial (algum esforço de a11y, lacunas significativas), 3=Bom (WCAG AA quase todo atendido, lacunas menores), 4=Excelente (WCAG AA totalmente atendido, próximo de AAA)

### 2. Performance

**Verifique**:
- **Layout thrashing**: Leitura/escrita de propriedades de layout dentro de loops
- **Animações caras**: Animação casual de propriedades de layout, efeitos de blur/filter/sombra sem limite ou efeitos que visivelmente perdem frames
- **Otimização ausente**: Imagens sem lazy loading, assets sem otimização
- **Uso excessivo de will-change**: `will-change` aplicado de forma ampla ou mantido em repouso (é uma dica direcionada para animações caras conhecidas, não requisito padrão)
- **Tamanho de bundle**: Imports desnecessários, dependências não usadas
- **Performance de renderização**: Re-renders desnecessários, falta de memoization

**Pontuação 0-4**: 0=Problemas severos (layout thrash, nada otimizado), 1=Problemas graves (sem lazy loading, animações caras), 2=Parcial (alguma otimização, ainda com lacunas), 3=Bom (majoritariamente otimizado, melhorias menores possíveis), 4=Excelente (rápido, enxuto, bem otimizado)

### 3. Theming

**Verifique**:
- **Cores hard-coded**: Cores fora dos design tokens
- **Modo escuro quebrado**: Variantes escuras ausentes, contraste ruim no tema escuro
- **Tokens inconsistentes**: Uso de tokens errados, mistura de tipos de token
- **Problemas na troca de tema**: Valores que não atualizam quando o tema muda

**Pontuação 0-4**: 0=Sem theming (tudo hard-coded), 1=Tokens mínimos (maioria hard-coded), 2=Parcial (tokens existem mas uso inconsistente), 3=Bom (tokens usados, poucos valores hard-coded), 4=Excelente (sistema completo de tokens, modo escuro funciona perfeitamente)

### 4. Design responsivo

**Verifique**:
- **Larguras fixas**: Larguras hard-coded que quebram no mobile
- **Alvos de toque**: Elementos interativos < 44x44px (especialmente ícones de ação pequenos de 12–16 px em tabelas/cards). O WCAG AA (SC 2.5.8) exige pelo menos 24x24 CSS px salvo exceção: espaçamento, controle equivalente, texto inline, estilização do user-agent ou tamanho essencial. O espaçamento passa quando um círculo de 24 CSS px centrado na caixa delimitadora do alvo não sobrepõe nenhum outro alvo nem o círculo de nenhum outro alvo abaixo do tamanho
- **Interação de toque quebrada**: Sliders customizados, superfícies de drag e faixas de controle roláveis cujo gesto principal falha no toque, que engolem a rolagem da página ou perdem o drag para ela, ou que ficam travados após um gesto interrompido. Tells no código: handlers apenas de mouse, ausência de `touch-action` numa superfície de drag com pointer events, estado de drag que nada limpa em cancel, lost capture ou blur. Exercite o gesto quando uma ferramenta de navegador puder sintetizar toque (um viewport renderizado prova layout, não o gesto), depois diga o que produziu a evidência (viewport emulado, toque sintetizado, qual engine, dispositivo físico) e o que ficou sem testar
- **Rolagem horizontal e abas cortadas**: Overflow de conteúdo em viewports estreitos, ou barras horizontais de abas/menus cortadas na borda sem affordance de rolagem (fade na borda, seta ou próximo item espiando)
- **Escala de texto**: Layouts que quebram quando o tamanho do texto aumenta
- **Breakpoints ausentes**: Sem variantes para mobile/tablet

Em páginas declaradas como RTL, cada item abaixo é um sinal para verificar o resultado renderizado, não um defeito por si só; sinalize apenas onde a renderização estiver realmente errada:
- **Propriedades direcionais físicas**: `margin-left/right`, `padding-left/right`, `text-align: left/right`, `float: left/right`, `border-left/right` onde equivalentes lógicos (`margin-inline-start/end`, `padding-inline-start/end`, `text-align: start/end`, `float: inline-start/end`, `border-inline-start/end`) seriam esperados. Uma sobrescrita com escopo de direção como `[dir="rtl"] .x { margin-right:1rem }` só está correta quando também limpa a propriedade base conflitante (ex.: `margin-left: 0`); sem isso, ambas as margens se aplicam
- **Posicionamento físico em elementos posicionados**: `left:` ou `right:` em vez de `inset-inline-start` / `inset-inline-end`. Nota: `left:50%; transform:translateX(-50%)` é um padrão de centralização agnóstico à direção que funciona corretamente tanto em LTR quanto em RTL; trocar `left` por `inset-inline-start` ali quebra a centralização porque `translateX` é físico e não espelha
- **Ícones e assets direcionais**: setas, chevrons e ícones de navegação apontando para o lado errado na ordem de leitura. Uma página só RTL pode entregar assets já desenhados corretamente sem um flip `[dir="rtl"]`; verifique o ícone renderizado em vez de presumir que a falta de `transform: scaleX(-1)` é um defeito

**Escopo RTL**: sinalize propriedades direcionais físicas apenas em páginas que declaram `dir="rtl"` no elemento `<html>` ou `<body>`. Um atributo `lang` sozinho não define direção (navegadores tiram direção de `dir`, nunca de `lang`), mas trate um `lang` de escrita RTL (`ar`, `fa`, `ur`, `ps`, `ckb`, `he`, `yi`, `ug`, `sd`, `dv`) sem `dir` explícito como um sinal que vale anotar.

**Pontuação 0-4**: 0=Apenas desktop (quebra no mobile), 1=Problemas graves (alguns breakpoints, muitas falhas), 2=Parcial (funciona no mobile, arestas), 3=Bom (responsivo, pequenos problemas de alvo de toque ou overflow), 4=Excelente (fluido, todos os viewports, alvos de toque adequados, gestos funcionam no toque). Em páginas declaradas RTL, reduza em 1 se houver falhas RTL renderizadas generalizadas

### 5. Integridade de implementação (CRÍTICO)

Rode o detector incluído (`scripts/audit.py` + `scripts/design-craft detect`) e verifique cada achado em contexto tanto no **desktop quanto no mobile**. Procure atalhos repetidos de implementação, deriva do sistema de design, conteúdo enganoso ou decorativo e estrutura intercambiável com um produto sem relação. Mantenha achados determinísticos separados de julgamento visual e aponte falsos positivos.

Verifique explicitamente no **desktop e mobile** contra [tells.md](tells.md), [morph.md](morph.md) e [craft-floor.md](craft-floor.md):
- **Tells de slop (`A1`–`E46`):** card-por-número, zeros vazios, KPIs sem contexto, gradientes/glow, pontos falsos de "ao vivo", ícones de emoji, eyebrows, botões vagos, badges empilhados, defeitos de card de produto.
- **Ícones preenchidos:** conforme `craft-floor.md` (preenchido por padrão, conjunto único, ≥18 px em listas / ≥22 px em nav, alvo ≥44 px, cor para ativo/inativo).
- **Estado ativo único na navegação:** um único item ativo óbvio entre os sistemas de navegação; sem ativos simultâneos competindo.
- **Formatação de locale:** formato de locale consistente para números, moeda, sinais (`-R$` vs `- R$`) e datas em toda a UI.

**Apps desktop** (Electron, NW.js, CEF, WebView2): abra o app com uma porta local de DevTools (`--remote-debugging-port=9222`, ou `WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS=--remote-debugging-port=9222` para WebView2; mantenha em 127.0.0.1, nunca exposto), prepare o estado a auditar, mantenha a janela na tela (janela oculta pula leituras de contraste de pixel), depois rode `scripts/design-craft detect --cdp 9222 --target '<part of the page URL or title>' --json`. Ele retorna o mesmo JSON de uma varredura por URL e deixa a janela como encontrou. Tire capturas de tela pelas ferramentas CDP do harness e deixe a janela como encontrou também. Tauri no macOS (WKWebView) e no Linux (WebKitGTK) não expõem CDP: faça a varredura no código-fonte e informe que a checagem renderizada não rodou.

**Pontuação 0-4**: 0=deriva sistêmica, 1=falhas graves repetidas, 2=vários problemas verificados, 3=problemas menores isolados, 4=coerente e intencional

## Gere o relatório

### Pontuação de saúde da auditoria

| # | Dimensão | Pontuação | Achado principal |
|---|-----------|-------|-------------|
| 1 | Acessibilidade | ? | [problema mais crítico de a11y ou "--"] |
| 2 | Performance | ? | |
| 3 | Theming | ? | |
| 4 | Design responsivo | ? | |
| 5 | Integridade de implementação | ? | |
| **Total** | | **??/20** | **[Faixa de avaliação]** |

**Faixas de avaliação**: 18-20 Excelente (polimento menor), 14-17 Bom (endereçar dimensões fracas), 10-13 Aceitável (trabalho significativo necessário), 6-9 Fraco (revisão grande), 0-5 Crítico (problemas fundamentais)

### Veredito de integridade de implementação
**Comece aqui.** Aprovado/reprovado: a implementação expressa um sistema coerente e específico ao produto? Cite evidências verificadas e achados do detector.

### Resumo executivo
- Pontuação de saúde da auditoria: **??/20** ([faixa de avaliação])
- Total de problemas encontrados (contagem por severidade: P0/P1/P2/P3)
- Top 3-5 problemas críticos
- Próximos passos recomendados

### Achados detalhados por severidade

Classifique cada problema com **severidade P0-P3**:
- **P0 Bloqueante**: Impede a conclusão da tarefa. Corrigir imediatamente
- **P1 Grave**: Dificuldade significativa ou violação de WCAG AA. Corrigir antes do lançamento
- **P2 Menor**: Incômodo, existe contorno. Corrigir na próxima passada
- **P3 Polimento**: Bom corrigir, sem impacto real no usuário. Corrigir se houver tempo

Para cada problema, documente:
- **[P?] Nome do problema**
- **Localização**: Componente, arquivo, linha
- **Categoria**: Acessibilidade / Performance / Theming / Responsivo / Integridade de implementação
- **Impacto**: Como afeta os usuários
- **WCAG/Padrão**: Qual padrão viola (se aplicável)
- **Recomendação**: Como corrigir
- **Comando sugerido**: Qual comando usar (prefira: shape, init, document, extract, critique, audit, polish, bolder, quieter, distill, harden, onboard, animate, colorize, typeset, layout, delight, overdrive, clarify, adapt, optimize, live, generate)

### Padrões e problemas sistêmicos

Identifique problemas recorrentes que indicam lacunas sistêmicas em vez de erros isolados:
- "Cores hard-coded aparecem em 15+ componentes, deveriam usar design tokens"
- "Alvos de toque consistentemente pequenos demais (<44px) em toda a experiência mobile"

### Achados positivos

Anote o que está funcionando bem: boas práticas para manter e replicar.

## Ações recomendadas

Liste os comandos recomendados em ordem de prioridade (P0 primeiro, depois P1, depois P2):

1. **[P?] `/design-craft command-name`**: Breve descrição (contexto específico dos achados da auditoria)
2. **[P?] `/design-craft command-name`**: Breve descrição (contexto específico)

**Regras**: Recomende apenas comandos dentre: shape, init, document, extract, critique, audit, polish, bolder, quieter, distill, harden, onboard, animate, colorize, typeset, layout, delight, overdrive, clarify, adapt, optimize, live, generate. Mapeie achados para o comando mais adequado. Termine com `/design-craft polish` como passo final se alguma correção tiver sido recomendada.

Depois de apresentar o resumo, diga ao usuário:

> Você pode pedir para eu rodar um de cada vez, todos de uma vez, ou na ordem que preferir.
>
> Rode `/design-craft audit` novamente depois das correções para ver sua pontuação melhorar.

Mantenha poucos P3s: uma cauda longa de problemas menores enterra os que importam.

**Evite**:
- Reportar problemas sem explicar o impacto (por que isso importa?)
- Dar recomendações genéricas (seja específico e acionável)
- Pular achados positivos (reconheça o que funciona)
- Esquecer de priorizar (nem tudo pode ser P0)
- Reportar falsos positivos sem verificação

## Salve o relatório

Depois de entregar o relatório no chat, salve uma cópia (da tabela de pontuação até Ações recomendadas) num arquivo temporário e escreva o JSON de pontuações num segundo arquivo temporário usando sua ferramenta de escrita de arquivos. Nunca coloque texto da página como o título dentro de um comando shell; se tiver apenas shell, use um heredoc com delimitador entre aspas (`<<'AUDIT_META'`). Rode o comando de gravação e apague os dois arquivos temporários:

```json
{"target":"<user phrasing, or .>","title":"<page title, or empty>","total_score":<n>,"max_score":20,"p0_count":<n>,"p1_count":<n>,"p2_count":<n>,"p3_count":<n>}
```

```bash
scripts/design-craft audit-storage write '<resolved target, or . for the whole project>' <temp-file> --meta <meta-file>
```

Use o `<title>` observado ou o primeiro h1 em `title`, ou deixe vazio se for desconhecido. Mencione o caminho gravado em uma linha e repasse qualquer linha `Saved to Impeccable: <url>` ou `Not saved to Impeccable: <reason>` literalmente (`REPORTS OFF:` significa que o projeto optou por não salvar, então não diga nada). Salvar nunca substitui entregar o relatório no chat primeiro.
