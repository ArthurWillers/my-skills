# Rubrica de crítica

A rubrica da Avaliação A em [critique.md](critique.md): carga cognitiva, notas das heurísticas e personas. As bandas de nota e a severidade P0 a P3 ficam em critique.md, onde o relatório as utiliza.

### Avaliação de Carga Cognitiva

Carga cognitiva é o esforço mental total necessário para usar uma interface. Usuários sobrecarregados erram, se frustram e vão embora. Esta referência ajuda a identificar e corrigir sobrecarga cognitiva.

---

#### Três tipos de carga cognitiva

##### Carga intrínseca: a tarefa em si
Complexidade inerente ao que o usuário está tentando fazer. Você não consegue eliminar isso, mas pode estruturar.

**Como gerenciar**:
- Quebrar tarefas complexas em passos discretos
- Oferecer andaimes (templates, padrões, exemplos)
- Revelação progressiva: mostrar o que é necessário agora, esconder o resto
- Agrupar decisões relacionadas

##### Carga extrínseca: design ruim
Esforço mental causado por escolhas ruins de design. **Elimine isso sem dó.** É puro desperdício.

**Fontes comuns**:
- Navegação confusa que exige mapeamento mental
- Rótulos pouco claros que obrigam o usuário a adivinhar o sentido
- Poluição visual competindo por atenção
- Padrões inconsistentes que impedem o aprendizado
- Passos desnecessários entre a intenção do usuário e o resultado

##### Carga pertinente: esforço de aprendizado
Esforço mental gasto construindo entendimento. É carga cognitiva *boa*; leva ao domínio.

**Como apoiar**:
- Revelação progressiva que mostra a complexidade aos poucos
- Padrões consistentes que recompensam o aprendizado
- Feedback que confirma o entendimento correto
- Onboarding que ensina pela ação, não por paredes de texto

---

#### Checklist de Carga Cognitiva

Avalie a interface contra estes 8 itens:

- [ ] **Foco único**: o usuário consegue concluir a tarefa principal sem distração de elementos concorrentes?
- [ ] **Agrupamento (chunking)**: a informação é apresentada em grupos digeríveis (≤4 itens por grupo)?
- [ ] **Agrupamento visual**: itens relacionados estão agrupados visualmente (proximidade, bordas, fundo compartilhado)?
- [ ] **Hierarquia visual**: fica claro de imediato o que é mais importante na tela?
- [ ] **Uma coisa por vez**: o usuário consegue focar em uma única decisão antes de passar para a próxima?
- [ ] **Escolhas mínimas**: as decisões estão simplificadas (≤4 opções visíveis em qualquer ponto de decisão)?
- [ ] **Memória de trabalho**: o usuário precisa lembrar informação de uma tela anterior para agir na atual?
- [ ] **Revelação progressiva**: a complexidade só aparece quando o usuário precisa dela?

**Pontuação**: conte os itens que falharam. 0–1 falhas = carga cognitiva baixa (bom). 2–3 = moderada (resolva em breve). 4+ = carga cognitiva alta (correção crítica necessária).

---

#### A regra da memória de trabalho

**Humanos conseguem manter ≤4 itens na memória de trabalho ao mesmo tempo** (Lei de Miller revisada por Cowan, 2001).

Em qualquer ponto de decisão, conte quantas opções, ações ou informações distintas o usuário precisa considerar simultaneamente:
- **≤4 itens**: dentro dos limites da memória de trabalho, gerenciável
- **5–7 itens**: forçando o limite; considere agrupar ou usar revelação progressiva
- **8+ itens**: sobrecarregado; usuários vão pular, clicar errado ou abandonar

**Aplicações práticas**:
- Botões de ação: 1 primário, 1–2 secundários, agrupe o resto em um menu
- Menus de navegação: ≤5 itens de primeiro nível (agrupe o resto em categorias claras)
- Artigos longos: um único caminho de leitura; reúna links relacionados em um único bloco no final em vez de espalhá-los no meio do fluxo
- Sidebars de documentação: ≤4 escolhas irmãs visíveis por nível antes de começar a agrupar
- Índices de portfólio e galeria: uma decisão por tela (qual trabalho abrir), não controles de filtro, ordenação e tags tudo ao mesmo tempo

---

#### Violações comuns de carga cognitiva

##### 1. A parede de opções
**Problema**: apresentar 10+ escolhas de uma vez sem hierarquia.
**Conserto**: agrupe em categorias, destaque a recomendada, use revelação progressiva.

##### 2. A ponte de memória
**Problema**: o usuário precisa lembrar informação do passo 1 para concluir o passo 3.
**Conserto**: mantenha o contexto relevante visível ou repita onde for necessário.

##### 3. A navegação escondida
**Problema**: o usuário precisa construir um mapa mental de onde as coisas estão.
**Conserto**: sempre mostre a localização atual (breadcrumbs, estados ativos, indicadores de progresso).

##### 4. A barreira de jargão
**Problema**: linguagem técnica ou de domínio força esforço de tradução.
**Conserto**: use linguagem simples. Se termos de domínio forem inevitáveis, defina-os inline.

##### 5. O piso de ruído visual
**Problema**: todo elemento tem o mesmo peso visual; nada se destaca.
**Conserto**: estabeleça hierarquia clara: um elemento primário, 2–3 secundários, todo o resto contido.

##### 6. O padrão inconsistente
**Problema**: ações semelhantes funcionam de jeitos diferentes em lugares diferentes.
**Conserto**: padronize os padrões de interação. Mesmo tipo de ação = mesmo tipo de UI.

##### 7. A demanda multitarefa
**Problema**: a interface exige processar múltiplas entradas simultâneas (ler + decidir + navegar).
**Conserto**: sequencie os passos. Deixe o usuário fazer uma coisa de cada vez.

##### 8. A troca de contexto
**Problema**: o usuário precisa pular entre telas/abas/modais para reunir informação para uma única decisão.
**Conserto**: reúna no mesmo lugar a informação necessária para cada decisão. Reduza o vai e vem.

### Guia de Pontuação das Heurísticas

Pontue cada uma das 10 Heurísticas de Usabilidade de Nielsen em uma escala de 0–4. Seja honesto: 4 significa genuinamente excelente, não "bom o bastante".

#### As 10 Heurísticas de Nielsen

##### 1. Visibilidade do status do sistema

Mantenha os usuários informados sobre o que está acontecendo por meio de feedback oportuno e apropriado.

**Verifique**:
- Indicadores de carregamento durante operações assíncronas
- Confirmação de ações do usuário (salvar, enviar, excluir)
- Indicadores de progresso para processos em múltiplas etapas
- Localização atual na navegação (breadcrumbs, estados ativos)
- Feedback de validação de formulário (inline, não só no envio)

**Pontuação**:
| Nota | Critério |
|-------|----------|
| 0 | Sem feedback; usuário fica adivinhando o que aconteceu |
| 1 | Feedback raro; a maioria das ações não produz resposta visível |
| 2 | Parcial; alguns estados são comunicados, restam lacunas grandes |
| 3 | Bom; a maioria das operações dá feedback claro, lacunas pequenas |
| 4 | Excelente; toda ação confirma, progresso está sempre visível |

##### 2. Correspondência entre sistema e mundo real

Fale a linguagem do usuário. Siga convenções do mundo real. A informação aparece em ordem natural e lógica.

**Verifique**:
- Terminologia familiar (sem jargão sem explicação)
- Ordem lógica das informações alinhada às expectativas do usuário
- Ícones e metáforas reconhecíveis
- Linguagem adequada ao domínio do público-alvo
- Fluxo natural de leitura (prioridade esquerda-direita, cima-baixo)

**Pontuação**:
| Nota | Critério |
|-------|----------|
| 0 | Puro jargão técnico, estranho aos usuários |
| 1 | Majoritariamente confuso; exige conhecimento de domínio para navegar |
| 2 | Misto; alguma linguagem simples, algum jargão vaza |
| 3 | Majoritariamente natural; termo ocasional precisa de contexto |
| 4 | Fala a linguagem do usuário com fluência do início ao fim |

##### 3. Controle e liberdade do usuário

Usuários precisam de uma "saída de emergência" clara para sair de estados indesejados sem diálogos longos.

**Verifique**:
- Funcionalidade de desfazer/refazer
- Botões de cancelar em formulários e modais
- Navegação clara de volta à segurança (início, anterior)
- Jeito fácil de limpar filtros, busca, seleções
- Saída de processos longos ou em múltiplas etapas

**Pontuação**:
| Nota | Critério |
|-------|----------|
| 0 | Usuários ficam presos; não há como sair sem recarregar |
| 1 | Saídas difíceis; precisa achar caminhos obscuros para escapar |
| 2 | Algumas saídas; fluxos principais têm escape, edge cases não |
| 3 | Bom controle; usuários conseguem sair e desfazer a maioria das ações |
| 4 | Controle total; desfazer, cancelar, voltar e sair em todo lugar |

##### 4. Consistência e padrões

Usuários não deveriam ter dúvida se palavras, situações ou ações diferentes significam a mesma coisa.

**Verifique**:
- Terminologia consistente por toda a interface
- Mesmas ações produzem mesmos resultados em todo lugar
- Convenções da plataforma seguidas (padrões usuais de UI)
- Consistência visual (cores, tipografia, espaçamento, componentes)
- Padrões de interação consistentes (mesmo gesto = mesmo comportamento)

**Pontuação**:
| Nota | Critério |
|-------|----------|
| 0 | Inconsistente em tudo; parece vários produtos costurados juntos |
| 1 | Muitas inconsistências; coisas parecidas têm aparência/comportamento diferente |
| 2 | Parcialmente consistente; fluxos principais batem, detalhes divergem |
| 3 | Majoritariamente consistente; desvio ocasional, nada confuso |
| 4 | Totalmente consistente; sistema coeso, comportamento previsível |

##### 5. Prevenção de erros

Melhor do que boas mensagens de erro é um design que evita problemas desde o início.

**Verifique**:
- Confirmação antes de ações destrutivas (excluir, sobrescrever)
- Restrições que impedem entrada inválida (seletores de data, dropdowns)
- Padrões inteligentes que reduzem erros
- Rótulos claros que evitam mal-entendidos
- Salvamento automático e recuperação de rascunho

**Pontuação**:
| Nota | Critério |
|-------|----------|
| 0 | Fácil de errar; nenhuma proteção em lugar nenhum |
| 1 | Poucas salvaguardas; algumas entradas validadas, a maioria não |
| 2 | Prevenção parcial; erros comuns são pegos, edge cases escapam |
| 3 | Boa prevenção; a maioria dos caminhos de erro bloqueada proativamente |
| 4 | Excelente; erros quase impossíveis graças a restrições inteligentes |

##### 6. Reconhecimento em vez de memorização

Minimize a carga de memória. Torne objetos, ações e opções visíveis ou facilmente recuperáveis.

**Verifique**:
- Opções visíveis (não enterradas em menus escondidos)
- Ajuda contextual quando necessária (tooltips, dicas inline)
- Itens recentes e histórico
- Autocomplete e sugestões
- Rótulos nos ícones (não navegação só com ícone)

**Pontuação**:
| Nota | Critério |
|-------|----------|
| 0 | Memorização pesada; usuários precisam decorar caminhos e comandos |
| 1 | Quase tudo na memória; muitos recursos escondidos, poucas pistas visíveis |
| 2 | Algumas ajudas; ações principais visíveis, recursos secundários escondidos |
| 3 | Bom reconhecimento; maioria descobrível, pouca exigência de memória |
| 4 | Tudo descobrível; usuários nunca precisam memorizar |

##### 7. Flexibilidade e eficiência de uso

Aceleradores, invisíveis para iniciantes, aceleram a interação de especialistas.

**Verifique**:
- Atalhos de teclado para ações comuns
- Elementos de interface personalizáveis
- Itens recentes e favoritos
- Ações em lote
- Recursos de power user que não complicam o básico

**Pontuação**:
| Nota | Critério |
|-------|----------|
| 0 | Um caminho rígido; sem atalhos nem alternativas |
| 1 | Flexibilidade limitada; poucas alternativas ao caminho principal |
| 2 | Alguns atalhos; suporte básico de teclado, ações em lote limitadas |
| 3 | Bons aceleradores; navegação por teclado, alguma personalização |
| 4 | Altamente flexível; múltiplos caminhos, recursos avançados, personalizável |

##### 8. Estética e design minimalista

Interfaces não devem conter informação irrelevante ou raramente necessária. Cada elemento precisa cumprir um propósito.

**Verifique**:
- Apenas a informação necessária visível em cada etapa
- Hierarquia visual clara direcionando a atenção
- Uso intencional de cor e ênfase
- Sem poluição decorativa competindo por atenção
- Layouts focados e limpos

**Pontuação**:
| Nota | Critério |
|-------|----------|
| 0 | Avassalador; tudo compete por atenção igualmente |
| 1 | Poluído; ruído demais, difícil achar o que importa |
| 2 | Alguma poluição; conteúdo principal claro, periferia barulhenta |
| 3 | Quase tudo limpo; design focado, pequeno ruído visual |
| 4 | Perfeitamente minimalista; cada elemento merece seu pixel |

##### 9. Ajudar usuários a reconhecer, diagnosticar e se recuperar de erros

Mensagens de erro devem usar linguagem simples, indicar o problema com precisão e sugerir uma solução construtiva.

**Verifique**:
- Mensagens de erro em linguagem simples (sem códigos de erro para usuários)
- Identificação específica do problema ("Falta @ no e-mail", não "Entrada inválida")
- Sugestões acionáveis de recuperação
- Erros exibidos perto da origem do problema
- Tratamento de erro não bloqueante (não apagar o formulário)

**Pontuação**:
| Nota | Critério |
|-------|----------|
| 0 | Erros crípticos; códigos, jargão ou nenhuma mensagem |
| 1 | Erros vagos; "Algo deu errado" sem orientação |
| 2 | Claro mas pouco útil; nomeia o problema, não o conserto |
| 3 | Claro com sugestões; identifica o problema e oferece próximos passos |
| 4 | Recuperação perfeita; aponta o erro, sugere o conserto, preserva o trabalho do usuário |

##### 10. Ajuda e documentação

Mesmo que o sistema seja usável sem documentação, a ajuda deve ser fácil de achar, focada em tarefas e concisa.

**Verifique**:
- Ajuda ou documentação pesquisável
- Ajuda contextual (tooltips, dicas inline, tours guiados)
- Organização focada em tarefas (não organizada por features)
- Conteúdo conciso e escaneável
- Acesso fácil sem sair do contexto atual

**Pontuação**:
| Nota | Critério |
|-------|----------|
| 0 | Nenhuma ajuda disponível em lugar nenhum |
| 1 | Ajuda existe, mas é difícil de achar ou irrelevante |
| 2 | Ajuda básica; existe FAQ ou docs, sem contexto |
| 3 | Boa documentação; pesquisável, majoritariamente focada em tarefas |
| 4 | Excelente ajuda contextual; informação certa na hora certa |

### Testes de design baseados em personas

Teste a interface pelos olhos de 5 arquétipos distintos de usuários. Cada persona expõe modos de falha diferentes que uma única perspectiva de "diretor de design" deixaria passar.

**Como usar**: selecione 2–3 personas mais relevantes para a interface em crítica. Percorra a ação principal como cada persona. Reporte sinais de alerta específicos, não preocupações genéricas.

---

#### 1. Power User Impaciente: "Alex"


**Perfil**: Especialista em produtos parecidos. Espera eficiência, odeia ser carregado no colo. Vai achar atalhos ou sair.

**Comportamentos**:
- Pula todo onboarding e instruções
- Procura atalhos de teclado imediatamente
- Tenta selecionar em massa, editar em lote e automatizar
- Se frustra com passos obrigatórios que parecem desnecessários
- Abandona se qualquer coisa parecer lenta ou condescendente

**Perguntas de teste**:
- Alex consegue concluir a tarefa central em menos de 60 segundos?
- Existem atalhos de teclado para ações comuns?
- O onboarding pode ser pulado por completo?
- Modais fecham pelo teclado (Esc)?
- Existe um caminho de "power user" (atalhos, ações em lote)?

**Sinais de alerta** (reporte estes especificamente):
- Tutoriais forçados ou onboarding impossível de pular
- Sem navegação por teclado para ações principais
- Animações lentas que não podem ser puladas
- Fluxos um-item-por-vez onde lote seria natural
- Etapas redundantes de confirmação para ações de baixo risco

---

#### 2. Iniciante Confuso: "Jordan"

**Perfil**: Nunca usou esse tipo de produto. Precisa de orientação em cada passo. Vai abandonar em vez de tentar decifrar.

**Comportamentos**:
- Lê todas as instruções com cuidado
- Hesita antes de clicar em qualquer coisa desconhecida
- Procura ajuda ou suporte o tempo todo
- Interpreta mal jargões e abreviações
- Leva qualquer rótulo ao pé da letra

**Perguntas de teste**:
- A primeira ação fica óbvia em até 5 segundos?
- Todos os ícones têm rótulo em texto?
- Há ajuda contextual nos pontos de decisão?
- A terminologia pressupõe conhecimento prévio?
- Existe um "voltar" ou "desfazer" claro em cada passo?

**Sinais de alerta** (reporte estes especificamente):
- Navegação só com ícones sem rótulos
- Jargão técnico sem explicação
- Nenhuma opção visível de ajuda ou orientação
- Próximos passos ambíguos após concluir uma ação
- Nenhuma confirmação de que uma ação deu certo

---

#### 3. Usuário Dependente de Acessibilidade: "Sam"

**Perfil**: Usa leitor de tela (VoiceOver/NVDA), navegação somente por teclado. Pode ter baixa visão, limitação motora ou diferenças cognitivas.

**Comportamentos**:
- Navega pela interface com Tab linearmente
- Depende de rótulos ARIA e estrutura de títulos
- Não vê estados de hover nem indicadores puramente visuais
- Precisa de contraste de cor adequado (mínimo 4.5:1)
- Pode usar zoom do navegador até 200%

**Perguntas de teste**:
- Todo o fluxo principal pode ser concluído só no teclado?
- Todos os elementos interativos recebem foco com indicadores visíveis?
- Imagens têm alt text significativo?
- O contraste de cor atende WCAG AA (4.5:1 para texto)?
- O leitor de tela anuncia mudanças de estado (carregando, sucesso, erros)?

**Sinais de alerta** (reporte estes especificamente):
- Interações somente por clique sem alternativa no teclado
- Indicadores de foco ausentes ou invisíveis
- Sentido transmitido apenas por cor (vermelho = erro, verde = sucesso)
- Campos de formulário ou botões sem rótulo
- Ações com limite de tempo sem opção de estender
- Componentes customizados que quebram o fluxo do leitor de tela

---

#### 4. Testador de Estresse Deliberado: "Riley"

**Perfil**: Usuário metódico que empurra a interface além do caminho feliz. Testa edge cases, tenta entradas inesperadas e procura brechas na experiência.

**Comportamentos**:
- Testa edge cases de propósito (estados vazios, strings longas, caracteres especiais)
- Envia formulários com dados inesperados (emoji, texto RTL, valores muito longos)
- Tenta quebrar fluxos voltando no navegador, recarregando no meio do fluxo ou abrindo em várias abas
- Procura inconsistências entre o que a UI promete e o que realmente acontece
- Documenta problemas metodicamente

**Perguntas de teste**:
- O que acontece nos extremos (0 itens, 1000 itens, texto muito longo)?
- Estados de erro se recuperam bem ou deixam a UI quebrada?
- O que acontece ao recarregar no meio do fluxo? O estado é preservado?
- Há recursos que parecem funcionar mas produzem resultados quebrados?
- Como a UI lida com entrada inesperada (emoji, caracteres especiais, colar do Excel)?

**Sinais de alerta** (reporte estes especificamente):
- Recursos que parecem funcionar mas falham silenciosamente ou geram resultados errados
- Tratamento de erro que expõe detalhes técnicos ou deixa a UI quebrada
- Estados vazios que não mostram nada útil ("Sem resultados" sem orientação)
- Fluxos que perdem dados do usuário ao recarregar ou navegar
- Comportamento inconsistente entre interações semelhantes em partes diferentes da UI

---

#### 5. Usuário Mobile Distraído: "Casey"

**Perfil**: Usando o celular com uma mão na rua. Frequentemente interrompido. Possivelmente em conexão lenta.

**Comportamentos**:
- Usa só o polegar; prefere ações na parte de baixo da tela
- É interrompido no meio do fluxo e volta depois
- Alterna entre apps com frequência
- Tem pouca atenção e baixa paciência
- Digita o mínimo possível, prefere toques e seleções

**Perguntas de teste**:
- As ações principais estão na zona do polegar (metade inferior da tela)?
- O estado é preservado se o usuário sair e voltar?
- Funciona em conexões lentas (3G)?
- Formulários usam autocomplete e padrões inteligentes?
- Alvos de toque têm pelo menos 44×44pt?

**Sinais de alerta** (reporte estes especificamente):
- Ações importantes posicionadas no topo da tela (fora do alcance do polegar)
- Sem persistência de estado; progresso perdido ao trocar de aba ou ser interrompido
- Campos longos de texto obrigatórios onde seleção resolveria
- Assets pesados carregando em toda página (sem lazy loading)
- Alvos de toque minúsculos ou próximos demais

---

#### Selecionando personas

Escolha personas conforme o tipo de interface:

| Tipo de interface | Personas principais | Por quê |
|---------------|-----------------|-----|
| Landing page / marketing | Jordan, Riley, Casey | Primeiras impressões, confiança, mobile |
| Dashboard / admin | Alex, Sam | Power users, acessibilidade |
| E-commerce / checkout | Casey, Riley, Jordan | Mobile, edge cases, clareza |
| Fluxo de onboarding | Jordan, Casey | Confusão, interrupção |
| Dados pesados / analytics | Alex, Sam | Eficiência, navegação por teclado |
| Formulários / wizard | Jordan, Sam, Casey | Clareza, acessibilidade, mobile |

---

#### Personas específicas do projeto

Se PRODUCT.md tiver uma seção `## Users` (escrita por `scripts/design-craft init`), derive 1–2 personas adicionais a partir dela e de `## Brand Commitments`:

1. Leia a descrição do público-alvo
2. Identifique o arquétipo principal de usuário não coberto pelas 5 personas predefinidas
3. Crie uma persona seguindo este template:

```
##### [Papel]: "[Nome]"

**Perfil**: [2-3 características principais derivadas do PRODUCT.md]

**Comportamentos**: [3-4 comportamentos específicos baseados no público descrito]

**Sinais de alerta**: [3-4 coisas que afastariam esse tipo específico de usuário]
```

Gere personas específicas do projeto apenas quando PRODUCT.md descrever usuários reais. Não invente detalhes do público; use as 5 personas predefinidas quando não houver contexto.
