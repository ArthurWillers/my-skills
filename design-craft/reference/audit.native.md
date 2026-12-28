Execute verificações **técnicas** sistemáticas de qualidade num app nativo (`ios` / `android` / `adaptive`) e gere um relatório abrangente. Não corrija problemas; documente-os para outros comandos resolverem.

Isto é uma auditoria em nível de código, não uma crítica de design. Audite a partir do código-fonte (SwiftUI / UIKit / Compose / React Native / Flutter); não se aplicam ferramentas de navegador nem `scripts/design-craft detect`. Pontue contra a(s) referência(s) de plataforma: [ios.md](ios.md) / [android.md](android.md), ambas para `adaptive`. Leia-as antes de pontuar se o Setup ainda não tiver feito isso. O esqueleto do relatório espelha [audit.md](audit.md); mantenha os dois sincronizados ao alterá-lo.

## Varredura diagnóstica

Execute verificações abrangentes em 5 dimensões. Pontue cada dimensão de 0 a 4 usando os critérios abaixo.

### 1. Acessibilidade (VoiceOver / TalkBack)

**Verifique**:
- **Rótulos ausentes**: elementos interativos sem rótulos de acessibilidade, traits/roles ou anúncios de estado
- **Ordem de leitura e foco**: percurso ilógico, controles inalcançáveis, foco perdido na navegação
- **Escala de texto**: tamanhos fixos em pontos que derrotam o Dynamic Type (iOS) ou px em vez de sp (Android); layouts que cortam ou sobrepõem em tamanhos grandes
- **Alvos de toque**: abaixo de 44 pt (iOS) / 48 dp (Android), ou espremidos sem espaçamento
- **Reduce Motion ignorado**: parallax e deslizamentos grandes sem alternativa em crossfade
- **Contraste**: texto falhando em contraste em qualquer aparência, clara ou escura

**Pontuação 0-4**: 0=Leitor de tela inutilizável, 1=Lacunas graves (controles sem rótulo, sem escala), 2=Parcial (rótulos existem, ordem ou escala quebra), 3=Bom (lacunas menores), 4=Excelente (rotulado, ordenado, escala com limpeza, Reduce Motion honrado)

### 2. Performance

**Verifique**:
- **Inicialização lenta**: trabalho pesado no launch antes do primeiro frame
- **Listas não virtualizadas**: conteúdo longo sem reciclagem de FlatList / LazyColumn / List
- **Engasgo na main thread**: trabalho síncrono em caminhos de rolagem ou gesto, frames perdidos em 60/120 Hz
- **Renderização desperdiçada**: re-renders desnecessários (React Native) ou recomposições (Compose); falta de memoization/keys
- **Tratamento de imagens**: imagens em tamanho real decodificadas para miniaturas, sem cache
- **Peso do app**: bundle JS ou binário inchado, dependências não usadas

**Pontuação 0-4**: 0=Engasga em todo lugar, 1=Problemas graves (listas não virtualizadas, launch lento), 2=Parcial, 3=Bom (melhorias menores possíveis), 4=Excelente (launch rápido, rolagem suave, enxuto)

### 3. Aparência e theming

**Verifique**:
- **Cores hard-coded**: hex cru em vez de cores semânticas do sistema (iOS) / Material color roles (Android) / design tokens
- **Aparência escura quebrada**: variantes escuras ausentes, contraste ruim no escuro, inversões rápidas
- **Dynamic Color** (Android 12+): sem esquema de fallback estático, ou ignorado onde couber
- **Materiais fora da plataforma**: materiais visuais feitos à mão onde materiais do sistema ou elevação tonal são esperados

**Pontuação 0-4**: 0=Tudo hard-coded, 1=Tokens mínimos, 2=Parcial (tokens existem, uso inconsistente), 3=Bom (poucos valores hard-coded), 4=Excelente (semântico de ponta a ponta, ambas as aparências de primeira classe)

### 4. Conformidade com a plataforma (CRÍTICO)

Pontue contra a(s) referência(s) de plataforma carregada(s), incluindo seus testes de slop. **Verifique**:
- **Gestos do sistema quebrados**: edge-swipe back desabilitado (iOS), predictive Back sequestrado (Android)
- **Violações de inset**: conteúdo sob o notch, Dynamic Island, indicador de início, barra de status ou teclado
- **Navegação fora da plataforma**: nav global customizada, tab bars sobrecarregadas, padrões de iOS no Android ou vice-versa
- **Controles com cara de web**: botões estilo HTML, toggles customizados, affordances dependentes de hover
- **Deriva de ícones**: conjuntos de ícones misturados em vez de SF Symbols / Material Symbols
- **Deriva de sistema**: atalhos repetidos ou padrões decorativos que conflitam com o produto, a plataforma ou o sistema de design estabelecido

**Pontuação 0-4**: 0=Port web (nada nativo), 1=Violações pesadas (3-4 tipos), 2=Algumas (1-2 perceptíveis), 3=Majoritariamente conforme (problemas sutis), 4=Totalmente nativo (um usuário fluente confia em cada tela)

### 5. Adaptatividade

**Verifique**:
- **Layouts de celular esticados**: tablet/iPad renderizando uma UI de celular ampliada em vez de usar size classes / window size classes
- **Quebra de orientação**: corte em paisagem, orientação ignorada ou travada sem motivo
- **Tratamento de teclado/IME**: inputs escondidos atrás do teclado, sem ajuste de inset
- **Multitarefa**: Split View no iPad / multi-window no Android quebrando o layout
- **Dobráveis**: layouts que ignoram a dobradiça na mudança de postura (Android)

**Pontuação 0-4**: 0=Apenas um tamanho de tela, 1=Quebra grave (paisagem ou tablet quebrado), 2=Parcial, 3=Bom (casos extremos menores), 4=Excelente (adapta-se entre tamanhos, orientações e janelamento)

## Gere o relatório

### Pontuação de saúde da auditoria

| # | Dimensão | Pontuação | Achado principal |
|---|-----------|-------|-------------|
| 1 | Acessibilidade | ? | [problema mais crítico ou "--"] |
| 2 | Performance | ? | |
| 3 | Aparência e theming | ? | |
| 4 | Conformidade com a plataforma | ? | |
| 5 | Adaptatividade | ? | |
| **Total** | | **??/20** | **[Faixa de avaliação]** |

**Faixas de avaliação**: 18-20 Excelente (polimento menor), 14-17 Bom (endereçar dimensões fracas), 10-13 Aceitável (trabalho significativo necessário), 6-9 Fraco (revisão grande), 0-5 Crítico (problemas fundamentais)

### Veredito de conformidade com a plataforma
**Comece aqui.** Aprovado/reprovado: isto lê como um app nativo ou como um site portado? Liste violações específicas. Seja brutalmente honesto.

### Resumo executivo
- Pontuação de saúde da auditoria: **??/20** ([faixa de avaliação])
- Total de problemas encontrados (contagem por severidade: P0/P1/P2/P3)
- Top 3-5 problemas críticos
- Próximos passos recomendados

### Achados detalhados por severidade

Classifique cada problema com **severidade P0-P3**:
- **P0 Bloqueante**: Impede a conclusão da tarefa. Corrigir imediatamente
- **P1 Grave**: Dificuldade significativa ou violação de diretriz da plataforma. Corrigir antes do lançamento
- **P2 Menor**: Incômodo, existe contorno. Corrigir na próxima passada
- **P3 Polimento**: Bom corrigir, sem impacto real no usuário. Corrigir se houver tempo

Para cada problema, documente:
- **[P?] Nome do problema**
- **Localização**: Tela, arquivo, linha
- **Categoria**: Acessibilidade / Performance / Theming / Conformidade / Adaptatividade
- **Impacto**: Como afeta os usuários
- **Diretriz**: A regra do HIG / Material que viola (se aplicável)
- **Recomendação**: Como corrigir
- **Comando sugerido**: Qual comando usar (prefira: shape, init, document, extract, critique, audit, polish, bolder, quieter, distill, harden, onboard, animate, colorize, typeset, layout, delight, overdrive, clarify, adapt, optimize, live, generate)

### Padrões e problemas sistêmicos

Identifique problemas recorrentes que indicam lacunas sistêmicas em vez de erros isolados:
- "Cores hard-coded aparecem em 15+ telas, deveriam usar cores semânticas"
- "Alvos de toque consistentemente abaixo de 44 pt em toda a tab bar e nas linhas de lista"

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

Depois de entregar o relatório, salve uma cópia para que os achados sobrevivam a esta conversa: escreva-o, da tabela de pontuação até Ações recomendadas, num arquivo temporário. Escreva as pontuações como JSON num segundo arquivo temporário usando sua ferramenta de escrita de arquivos; se tiver apenas shell, use um heredoc cujo delimitador esteja entre aspas (`<<'AUDIT_META'`). Depois rode o comando de gravação e apague os dois arquivos temporários:

```json
{"target":"<user phrasing, or .>","total_score":<n>,"max_score":20,"p0_count":<n>,"p1_count":<n>,"p2_count":<n>,"p3_count":<n>}
```

```bash
scripts/design-craft audit-storage write '<resolved target, or . for the whole project>' <temp-file> --meta <meta-file>
```

O helper imprime o caminho que gravou, o qual você menciona em uma linha; `REPORTS OFF:` significa que o projeto optou por não salvar, e você não menciona nada. Salvar nunca substitui entregar: o usuário lê o relatório no chat primeiro.
