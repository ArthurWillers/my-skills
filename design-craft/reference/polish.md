> **Contexto adicional necessário**: barra de qualidade e restrições de entrega.

Polimento é refinamento, nunca redesign disfarçado. Preserve o mundo visual atual, o conteúdo, o comportamento e tudo o que estiver fora do escopo. Se o conceito em si estiver errado, diga isso e recomende redesign ou `bolder` em vez de embutir uma substituição por baixo dos panos.

O resultado de um detector é evidência de defeito, não prova de qualidade. Inspecione a experiência renderizada e o caminho real de interação.

## 1. Estabeleça o sistema

Leia o `DESIGN.md`, tokens representativos, componentes compartilhados, padrões e fluxos vizinhos, ou siga convenções coerentes do projeto quando não existir um sistema formal. Classifique cada desvio antes de corrigir: um **token ausente** que precisa de um valor reutilizável, uma **implementação pontual** que deveria ser substituída por um componente compartilhado, uma **incompatibilidade conceitual** com áreas comparáveis do produto, ou um **defeito local** incompleto ou inconsistente. Corrija a causa no nível mais estreito correto e pergunte sempre que um princípio obrigatório do sistema não puder ser inferido.

## 2. Reúna as evidências

Use a funcionalidade você mesmo nos tamanhos representativos: desktop e mobile na web (`scripts/design-craft shot <page or url>` captura ambos), ou classes de dispositivos suportados em plataformas nativas conforme a referência da plataforma. Verifique completude funcional, barra de qualidade, restrições de prazo e escopo, além de estados reais, tamanhos de conteúdo, papéis e métodos de entrada.

Quando `scripts/design-craft context` imprimir `INSTRUMENTS`, rode `scripts/design-craft measure align <target>` (passe `--selector <scope>` ao polir uma seção ou componente nomeado e ignore qualquer achado fora do escopo). Se não houver achados dentro do escopo, pule `--view guides` e não rode `measure align` de novo. Só quando aparecerem achados reais dentro do escopo, rode `scripts/design-craft shot <target> --view guides` para inspecioná-los, corrija dentro do escopo e rode `measure align` mais uma vez para confirmar que sumiram.

Se existir uma crítica anterior, leia-a como um dos insumos:

```bash
scripts/design-craft critique-storage latest '<resolved target>' --json
```

Exit 0 retorna JSON com o `body` do snapshot mais recente e a identidade exata em `snapshot_file`; guarde `snapshot_file` até o fim do passe. Para alvo em arquivo local, o helper compara a impressão digital exata do conteúdo atual do arquivo com o snapshot da crítica. Conteúdo inalterado em staged, unstaged ou untracked continua vigente; qualquer alteração de byte, remoção ou substituição por algo que não seja arquivo fecha o backlog preservando o histórico de tendência e retorna exit 2. Alvos em URL permanecem vigentes até serem fechados. Quando estiver vigente, incorpore os achados P0 e P1 relevantes de `body` no seu passe e informe qual snapshot foi lido. Exit 2 significa que não existe snapshot ou que o alvo mudou; rode um passe independente de qualquer forma.

## 3. Triagem

Corrija defeitos funcionais antes dos cosméticos, nesta ordem: (1) tarefas quebradas ou bloqueadas, perda de dados, estado enganoso e caminhos inacessíveis; (2) estados ausentes de carregamento, vazio, erro, sucesso, desabilitado e permissão; (3) desvios de fluxo, hierarquia, responsividade e design system; (4) inconsistências visuais e de movimento; (5) limpeza de código e assets. Não deixe um canto perfeito enquanto o resto fica abaixo da mesma barra de qualidade.

## 4. Faça o polimento do caminho inteiro

- **Fluxo e hierarquia:** Alinhe com modelos mentais, terminologia, revelação progressiva, roteamento e padrões de salvamento vizinhos. Deixe a tarefa principal e o estado óbvios sem achatar tudo no mesmo peso, e conecte chegada, transição, estado vazio e recuperação sem atrito.
- **Layout e tipografia:** Alinhe ao grid e à escala de espaçamento tanto opticamente quanto matematicamente, com grupos coesos e separação generosa. Mantenha a tipografia consistente para papéis iguais e teste largura de linha, quebra de linha, expansão de localização, zoom, carregamento de fontes e todos os viewports suportados.
- **Cor, imagens e ícones:** Use tokens semânticos entre temas, verifique o contraste de texto, controles e foco em todos os estados, mantenha famílias de ícones e alinhamento óptico coerentes, e evite layout shift de imagens com aspect ratios adequados e texto alternativo.
- **Interação e estado:** Complete estados default, hover, focus, active, disabled, loading, error e success com foco de teclado visível, ordem de tab lógica, rótulos e áreas de toque adequadas. Mantenha o movimento coerente, interrompível e com propósito, sem adicionar animação só para o polimento parecer visível, e teste conteúdo longo, ausente, localizado, offline, lento e com permissão limitada.
- **Conteúdo e código:** Mantenha terminologia, capitalização, pontuação e copy factual consistentes, e pergunte antes de alterar afirmações. Remova código de debug, estilos mortos e duplicação criada no polimento, substitua soluções pontuais por componentes compartilhados e promova a tokens apenas valores realmente reutilizáveis.

## 5. Verifique e finalize

Percorra o caminho completo novamente com mouse, teclado e toque em todos os viewports web suportados ou classes de dispositivos nativos e orientações. Confirme todos os estados, zoom, contraste, foco, nome para leitor de tela, saúde do console, layout shift, latência de interação, carregamento de imagens, comportamento nos navegadores ou sistemas operacionais suportados e aderência ao `DESIGN.md` e ao escopo.

Siga as orientações de qualidade de `scripts/design-craft context` e dos hooks ativos, e então rode os comandos de QA relevantes; nunca adicione um segundo passe de detector quando um hook já estiver ativo. Corrija defeitos reais, documente apenas exceções intencionais e estreitas, e finalize com um diff de código limpo, sem ruído acidental nem artefatos temporários.

Quando este passe zerar todas as Priority Issues trazidas de um snapshot, feche esse snapshot:

```bash
scripts/design-craft critique-storage close '<resolved target>' '<snapshot_file returned by latest>'
```

Isso fecha apenas o snapshot que este passe processou; se uma crítica mais recente entrou no meio tempo, o backlog dela continua ativo. Nunca feche quando nenhum snapshot foi lido, `snapshot_file` não foi guardado ou ainda restam Priority Issues.
