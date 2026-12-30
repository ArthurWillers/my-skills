# Shape

Descubra o que deve ser feito e como deve funcionar, e então entregue um brief de design confirmado, sem código.

## Fase 1: Entrevista de descoberta

Ainda não escreva código nem escolha a direção visual. Quando o app não puder rodar, inspecione goldens de regressão visual ou fixtures de screenshot commitados contra o código/tokens atuais antes de planejar.

### Cadência

- Use a ferramenta de perguntas estruturadas quando disponível; caso contrário, pergunte e pare.
- Faça duas ou três perguntas relacionadas por rodada e aguarde. Uma rodada é o padrão; adicione uma segunda apenas quando as respostas expuserem uma lacuna relevante.
- Não despeje um questionário, não repita fatos já definidos nem transforme fatos óbvios em menus. Afirme a leitura provável e convide correção.
- Um prompt vago exige pelo menos uma rodada de respostas. Um prompt preciso pode precisar só de uma confirmação enxuta.

### Rodada 1: propósito, pessoas e resultado

Escolha as duas ou três perguntas que mais mudam o resultado:

- Para que serve esta superfície ou funcionalidade, e qual problema ela precisa resolver?
- Quem especificamente chega até ela, em que situação e estado de espírito?
- Qual é a principal coisa que essa pessoa precisa entender ou fazer? Como é o sucesso?
- O que é exclusivamente verdadeiro aqui que um produto vizinho ou template genérico não poderia afirmar?

### Rodada 2: material, comportamento e limites

Rode apenas para decisões relevantes ainda em aberto:

- Qual conteúdo real, evidência, dados e assets a experiência precisa carregar? Quais são as faixas realistas de mínimo, típico e máximo?
- Quais estados e transições importam: primeiro uso, vazio, carregamento, erro, sucesso, permissões, overflow ou uso avançado?
- Qual é a fidelidade, amplitude e interatividade pretendidas: exploração, tela pronta para produção, fluxo completo ou superfície mais ampla?
- O que precisa permanecer intocado? O que faria o resultado parecer errado mesmo estando polido?
- Quais restrições de plataforma, framework, performance, acessibilidade, localização ou entrega são obrigatórias?

Nunca peça valores de CSS nem estilos estéticos enlatados. O `new-work` é quem decide o mundo visual e o conceito.

## Fase 2: Resolva a direção de design

Para superfícies novas, expansão de marca ou substituição, siga [new-work.md](new-work.md) passando por autoridade visual, qualquer workshop de mundo visual e escolha de conceito. Reaproveite a descoberta e volte antes do contrato, persistência ou implementação. Dentro de um mundo já estabelecido, use o processo de conceito dele apenas quando a composição ou interação continuarem materialmente em aberto.

Antes de codar um conceito candidato, rode duas checagens rápidas:

- **Swap test:** troque os substantivos e ícones pelos de outra indústria. Se o layout e a coreografia continuarem servindo sem mudança, redesenhe a hierarquia ou a interação — outra cor de acento não vai resolver.
- **Freeze test:** congele o fluxo ou transição principal em `0%`, `35%`, `70%` e `100%`. Cada quadro precisa ter um sujeito claro; corrija sobreposições ilegíveis e intervalos vazios antes de adicionar efeitos.

## Fase 3: Escreva o brief

Escreva o menor brief útil:

1. **Trabalho e público:** quem chega, contexto, necessidade e modo do visitante.
2. **Resultado e prova:** tarefa/ação principal, sucesso, evidência real e verdade específica do produto.
3. **Direção escolhida:** autoridade visual, tese estrutural/de interação, sequência, momento focal e consequência na implementação.
4. **Escopo e limites:** fidelidade, amplitude, interatividade, alvo nomeado, o que permanece intocado e anti-objetivos explícitos.
5. **Estados e faixas:** faixas realistas de conteúdo/dados e estados relevantes.
6. **Interação e layout:** hierarquia, topologia, responsividade, affordances, feedback e transições; intenção, não CSS.
7. **Restrições e decisões em aberto:** plataforma, entrega, acessibilidade, localização, componentes reutilizáveis e escolhas que quem constrói não deve inventar.

Use de três a cinco bullets quando a tarefa estiver bem fechada; use a estrutura completa apenas para planejamento ambíguo, multitela ou autônomo. Não repita a conversa.

## Confirme e pare

Apresente o brief para confirmação explícita ou uma rodada de correção e depois pare: `shape` nunca escreve código nem contrato de direção.

Quando não houver humano nem mecanismo estruturado de resposta, marque as premissas claramente, devolva o brief e pare.
