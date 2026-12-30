# Acessibilidade prática (WCAG 2.2 AA)

Capítulo único de acessibilidade da skill. `audit.md` pontua, `harden.md`
endurece, `morph.md` cuida do movimento — as regras e o método moram aqui.
Vale pros projetos da casa: Laravel/Livewire/Blade/Alpine, site estático e
PWA no celular. Usabilidade primeiro: acessibilidade bem feita é a mesma
coisa que interface clara pra todo mundo, não uma camada por cima.

Duas proibições antes de tudo:

- **Nada de overlay/widget de acessibilidade** (botão flutuante que promete
  consertar o site). Não conserta, atrapalha quem já usa tecnologia
  assistiva e é sinal de descaso.
- **Nada de promessa de conformidade legal.** Diga o que foi checado, como
  e o que ficou de fora. "Acessível" sem método declarado não vale nada.

## Método: automático pega pouco, pessoa pega o resto

Ferramenta automática (Lighthouse, axe, o `scripts/audit.py` da skill)
encontra cerca de **30%** dos problemas: alt ausente, contraste calculável,
label faltando, ARIA inválido. Os outros ~70% — ordem de foco faz sentido?
o leitor de tela anuncia a mudança? o erro é compreensível? — só aparecem
usando.

Ordem de trabalho:

1. **Scan automático** na página renderizada quando der (Lighthouse/axe) e
   no código-fonte (`python3 -I scripts/audit.py <arquivo-ou-pasta>`, que
   cobre E50–E57). Corrija na fonte — componente Blade, não a página gerada.
2. **Teclado**: Tab do começo ao fim sem mouse. Dá pra ver onde está? A
   ordem segue a leitura? Enter/Espaço ativam, Esc fecha, setas navegam
   onde o padrão pede (abas, menus, listas)? Nenhuma armadilha: tudo que
   recebe foco devolve o foco.
3. **Leitor de tela** (NVDA no Windows, VoiceOver no iPhone/Mac, TalkBack
   no Android): navegar por títulos, por landmarks e por links; preencher
   o formulário principal; disparar um erro e uma atualização dinâmica.
4. **Visual**: zoom 200%, janela de 320px, contraste medido, movimento
   reduzido ligado, tema claro e escuro.

No relatório, separe sempre: **checado por ferramenta** (qual, em qual
página) × **checado por pessoa** (teclado/leitor, qual par
navegador+leitor) × **não checado**. Scan verde nunca vira "está acessível".

## Semântica antes de ARIA

A primeira regra do ARIA é **não usar ARIA**: se existe elemento HTML que
faz o trabalho, ele já traz papel, estado, teclado e anúncio de graça.
`<button>` em vez de `<div onclick>`, `<a href>` pra navegar, `<label>`
pra rotular, `<nav>`, `<main>`, `<h1>`–`<h6>` em ordem, `<ul>` pra lista,
`<table>` pra dado tabular. ARIA entra só onde o HTML não expressa o
padrão (abas de verdade, combobox, árvore) — e aí entra inteiro: papel,
estado (`aria-expanded`, `aria-selected`, `aria-checked`) e o teclado que
o padrão promete. ARIA pela metade é pior que nenhum: anuncia uma coisa e
faz outra.

Armadilhas frequentes:

- `role` redundante (`<button role="button">`, `<nav role="navigation">`):
  ruído que o audit.py sinaliza (E55). Tire.
- `aria-label` em elemento sem papel interativo (`<div aria-label="...">`):
  a maioria dos leitores ignora.
- `aria-hidden="true"` em elemento focável ou com filho focável: o foco
  some da árvore de acessibilidade mas continua recebendo Tab.
- Ícone decorativo dentro de botão com texto: `aria-hidden="true"` no SVG,
  senão o leitor pode anunciar o nome do arquivo ou nada útil.
- Botão só de ícone: nome acessível obrigatório (`aria-label` ou texto
  visualmente oculto) — E52 no audit.py. Em lista densa, some
  rótulo/tooltip visível (ver `craft-floor.md`).

Livewire/Alpine: atualização parcial de DOM não anuncia nada sozinha.
Resultado de ação (salvou, excluiu, erro) vai pra uma região
`role="status"` (educada) ou `role="alert"` (só erro que interrompe), que
já existe no DOM antes da mudança — região criada junto com o texto nem
sempre é anunciada. Toast visual sem região viva é invisível pra leitor.

## Teclado e foco

- Tudo que clica, foca e ativa por teclado. Hover nunca é o único caminho
  pra uma ação ou informação.
- **Ordem de Tab = ordem de leitura.** `tabindex` positivo é proibido
  (E54): ele sequestra a ordem da página inteira. `tabindex="0"` só pra
  tornar focável o que não é; `tabindex="-1"` pra foco programático
  (mover foco pro título do modal, pro resumo de erros).
- **Foco visível sempre** (2.4.7): anel desenhado a partir da paleta
  (`craft-floor.md`), contraste ≥3:1 contra o fundo vizinho, nunca
  `outline: none` sem substituto (E56). `:focus-visible` pra não mostrar
  anel no clique de mouse sem tirar do teclado.
- **Foco não escondido** (2.4.11, novo no 2.2): header fixo, barra
  inferior de PWA e banner não podem cobrir o elemento focado. Resolva com
  `scroll-margin-top`/`scroll-padding-top` igual à altura do header —
  vale pro site com header sticky e pra âncora de sumário.
- Modal/painel: foco entra ao abrir, fica preso enquanto aberto, Esc
  fecha, e ao fechar o foco **volta pro gatilho** sem salto (regra já
  registrada em `morph.md`). `<dialog>` nativo com `showModal()` faz
  quase tudo isso; componente próprio precisa provar que faz.
- Link "pular pro conteúdo" em página com navegação longa (blog, painel).
- Atalho de teclado de tecla única (ex.: `/` pra busca) não pode disparar
  enquanto a pessoa digita num campo.

## Alvo, gesto e arrastar

- WCAG 2.2 AA pede alvo mínimo de **24×24 CSS px** (2.5.8), com exceção
  de espaçamento: alvo menor passa se um círculo de 24px centrado nele não
  encostar em outro alvo. **O piso da casa continua 44px no toque** —
  24 é o mínimo legal da norma, não meta de design. Ícone pequeno pode
  ter glifo de 18–22px com área de toque de 44px ao redor.
- **Arrastar tem alternativa de clique** (2.5.7): reordenar, slider,
  kanban e crop precisam de caminho sem arrastar — botões subir/descer,
  campo numérico ao lado do slider, tocar origem e destino. Gesto de
  caminho (desenhar, swipe preciso) idem.
- Nada depende só de hover, só de gesto multiponto ou só de tempo de
  reação. Timeout de sessão avisa antes e permite estender.

## Contraste medido, não estimado

Número na mesa, sempre: **4.5:1** pra texto normal, **3:1** pra texto
grande (≥24px, ou ≥18,66px em negrito) e pra componente de interface e
gráfico que carrega informação (borda de input, ícone de estado, foco).
Placeholder é texto: 4.5:1 também. Estado desabilitado é a única isenção
de verdade — e mesmo assim precisa ser reconhecível.

Referência de bolso sobre branco: `#767676` dá 4.54:1 e passa;
`#777777` dá 4.48:1 e falha. Um degrau de cinza decide. Cinza claro de
metadado (11–13px) sobre fundo texturizado/pontilhado é o erro clássico
da casa (E39/E40 em `tells.md`): superfície sólida onde há texto e razão
medida nos dois temas. O audit.py calcula a razão quando cor de texto e
fundo estão declarados juntos de forma simples (E57); o resto se mede no
render, incluindo hover, foco e estado de erro — não só o repouso.

Cor nunca é o único sinal: erro tem texto/ícone além do vermelho, estado
ativo tem peso/forma além da cor, link em parágrafo tem sublinhado ou
outro sinal além da cor.

## Formulário

- **Label visível e associado** (`<label for>` ou envolvendo o campo) em
  todo input/select/textarea (E51). Placeholder não é label: some ao
  digitar e tem contraste fraco. `aria-label` só quando o desenho
  realmente não comporta label visível (busca com ícone, por exemplo).
- Dica e formato antes do campo, ligados com `aria-describedby`; erro
  ligado ao campo do mesmo jeito, com `aria-invalid="true"` enquanto
  inválido. Erro diz o que corrigir, em pt-BR simples, perto do campo —
  e um resumo no topo com links pros campos quando há vários.
- Ao enviar com erro, o foco vai pro resumo ou pro primeiro campo inválido;
  a mudança é anunciada. Nunca limpe o que a pessoa já digitou.
- `autocomplete` correto (`name`, `email`, `tel`, `current-password`,
  `one-time-code`…): ajuda todo mundo e é requisito (1.3.5). Tipo de
  teclado certo no celular (`inputmode`) entra no mesmo pacote.
- Obrigatório indicado em texto, não só asterisco colorido. Grupo de
  radio/checkbox com `<fieldset>` + `<legend>`.
- **Autenticação acessível** (3.3.8): login não pode exigir teste
  cognitivo — nada de captcha de quebra-cabeça como único caminho, nada
  de bloquear colar a senha ou o código, gerenciador de senha e passkey
  bem-vindos. Se houver captcha, alternativa que não seja transcrever
  texto distorcido.
- Não peça de novo o que a pessoa já informou no mesmo fluxo (3.3.7):
  reaproveite e mostre pra confirmar.

## Imagem e mídia

Decisão por imagem, não por preguiça:

- **Informativa**: `alt` curto dizendo o que a imagem comunica naquele
  contexto ("Gráfico: vendas sobem 40% no trimestre"), não o nome do
  arquivo nem "imagem de".
- **Decorativa**: `alt=""` — presente e vazio, pra leitor pular. Sem o
  atributo é erro (E50); com `alt="decorativa"` é ruído.
- **Funcional** (imagem dentro de link/botão): o alt nomeia a ação ou o
  destino, não descreve a foto.
- **Complexa** (gráfico, infográfico): alt resume e o dado completo está
  em texto/tabela perto.
- Ícone SVG inline decorativo: `aria-hidden="true"`; ícone que é a única
  informação: nome acessível no controle que o contém.
- Vídeo com fala tem legenda; áudio tem transcrição; nada toca sozinho
  com som. Animação que pisca mais de 3×/s é proibida, sem exceção.

## Movimento, zoom e reflow

- `prefers-reduced-motion` respeitado de verdade (detalhe em `morph.md`):
  morph vira fade curto ou troca direta, parallax e scroll-reveal somem,
  estado e feedback continuam legíveis. Corte global de `0.01ms` que
  quebra feedback não conta.
- **Zoom 200%** sem perda de conteúdo nem rolagem horizontal (1.4.4) e
  **reflow em 320px** de largura (1.4.10): uma coluna, nada cortado,
  tabela larga rola dentro do próprio contêiner. Não desabilite zoom no
  viewport (`user-scalable=no` é falha, ponto).
- Espaçamento de texto aumentado pelo usuário (1.4.12) não pode cortar
  texto: altura de botão cresce, nada de `overflow: hidden` em rótulo.
- Orientação livre no celular; nada preso em retrato sem motivo essencial.

## Página: idioma, título, estrutura

- `<html lang="pt-BR">` sempre (E53); trecho em outro idioma ganha
  `lang` próprio pra pronúncia certa.
- `<title>` único e descritivo por página — é a primeira coisa que o
  leitor anuncia e o que aparece na aba/histórico. Padrão da casa:
  "Assunto · Nome do site".
- Um `<h1>` por página, headings em ordem sem pular nível por estética
  (tamanho é CSS, nível é estrutura). Landmarks: um `<main>`, `<nav>`
  rotulado quando há mais de um, `<header>`/`<footer>` da página.
- Texto de link diz o destino fora de contexto: "ver projetos" passa,
  "clique aqui" e "saiba mais" repetidos não.
- Navegação consistente entre páginas (3.2.3) e ajuda no mesmo lugar
  (3.2.6): menu, busca e contato não mudam de posição a cada tela.

## Checagens do audit.py (E50–E57)

Estáticas e determinísticas, no código-fonte (HTML/Blade/JSX/Vue/Svelte/
Astro): E50 img sem alt · E51 campo sem label · E52 botão/link sem nome
acessível · E53 html sem lang · E54 tabindex positivo · E55 role
redundante ou aria-hidden em focável · E56 outline removido sem
substituto de foco · E57 contraste calculado <4.5:1 quando texto e fundo
estão declarados juntos. São o piso automático dos ~30% — passar nelas
não dispensa teclado e leitor de tela.

## Fontes

Reescrito em pt-BR a partir de três skills MIT, sem copiar texto:

- **Addy Osmani — web-quality-skills/accessibility**: método guiado por
  evidência (Lighthouse → localizar no fonte → corrigir → rodar de novo),
  foco não escondido (2.4.11), alvo 24px (2.5.8), arrastar com
  alternativa (2.5.7), autenticação acessível (3.3.8).
- **Addy Osmani — agent-skills/accessibility-engineering**: triagem por
  severidade, ordem de correção (causa raiz semântica antes de ARIA),
  roteiro manual de teclado/leitor/visual, armadilhas de racionalização.
- **RampStack — accessibility-audit**: estrutura por princípios do WCAG,
  padrões e antipadrões de ARIA, regiões vivas, relatório separando
  método e evidência.

Descartado: promessa de conformidade legal e selo, overlay/widget,
relatório corporativo com roadmap e sign-off, ferramentas pagas como
requisito, e o que já vivia em `audit.md`/`harden.md`/`morph.md` sem
duplicar.
