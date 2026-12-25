# Catálogo de tells de UI gerada por IA

Formato de cada entrada:
- **Como reconhecer:** o que se vê na tela.
- **No código:** assinatura que o `scripts/audit.py` ou um grep acha.
- **Por que a IA faz:** de onde vem o default.
- **Quem citou:** respostas da thread de @greco_dev (out/2026). "Casos" = observado em sites reais auditados (Capelon, Detran-RO, Se Escute).
- **Troca:** o que fazer no lugar.
- **Pode ficar quando:** a exceção legítima.

Classes:
- **A · assinatura de template.** Uma ocorrência já justifica mudança.
- **B · sistema por padrão.** Pesa quando 2+ aparecem juntos.
- **C · fraco sozinho.** Só aja se já houver A ou B na mesma página.

---

## A · Assinatura de template

### A1. Eyebrow acima do título (o "sub sub sub titulo")

- **Como reconhecer:** texto pequeno acima de cada `h1`/`h2`, sans serif, caixa alta, `letter-spacing` largo, cor de acento ou cinza. Muitas vezes com traço `—`, ponto `•` ou ícone ✨ antes. Tamanho bem menor que o título. Aparece em toda seção ("RECURSOS", "COMO FUNCIONA", "PLANO PRO", "ANTES").
- **No código:** `uppercase tracking-widest text-xs`, `.eyebrow`, `.kicker`, `.overline`, `.section-label`, `text-transform: uppercase` + `letter-spacing: .1em+`, `<p>` ou `<span>` logo antes de `<h2>`.
- **Por que a IA faz:** é o jeito mais barato de "dar hierarquia" e organizar seções sem pensar no conteúdo. Virou padrão de template de SaaS.
- **Quem citou:** @greco_dev ("porra de novo esse sub sub sub titulo"), @ivanchagasp (".eyebrow antes de headings"), @antonioducs ("aquela tag pequena em cima do título com ícone de brilho"), @BertuPeter71 ("sans serif, caixa alta, bastante tracking, geralmente com traço na frente e tamanho consideravelmente menor que o título"). Casos: Capelon, Detran-RO.
- **Troca:** corte. Se a informação é útil (categoria do artigo, data, número da seção num documento longo), coloque onde ela serve: breadcrumb, meta do post, dentro do próprio título, num índice lateral. O título da seção tem que se sustentar sozinho.
- **Pode ficar quando:** editorial/revista com categoria real (ex.: "Política" acima da manchete), documentação com numeração de seção, um único uso com função clara. Nunca em toda seção.

### A2. Palavra do título em gradiente

- **Como reconhecer:** uma ou duas palavras do headline com gradiente (roxo→rosa, azul→ciano, laranja→rosa).
- **No código:** `bg-clip-text text-transparent bg-gradient-to-r`, `background-clip: text`, `-webkit-background-clip: text`, `-webkit-text-fill-color: transparent`.
- **Por que a IA faz:** "dar destaque" ao benefício do headline com o efeito que mais aparece nos sites de startup dos dados de treino.
- **Quem citou:** @antonioducs ("a palavra do título em gradiente"), @ivanchagasp, @opaulojunqueira, @Lukekw_, @bakanoobzin, @El_Sinisttro (gradiente em geral).
- **Troca:** título numa cor. A ênfase vem do texto (uma palavra concreta, um número) ou de tamanho e peso. Se precisa de destaque visual, use a imagem.
- **Pode ficar quando:** a marca é literalmente um gradiente (ex.: identidade definida assim no guia da marca).

### A3. Headline bicolor (últimas palavras em outra cor)

- **Como reconhecer:** headline em cinza escuro com as últimas 1–3 palavras na cor de acento ("Chega de perder horas com **sua escala.**", "Sua escala organizada. **Sem complicação.**", "Por que escolher a **Capelon?**"). Primo do A2, sem gradiente.
- **No código:** `<h1>...<span class="text-primary|text-blue-600|text-accent">...</span></h1>`.
- **Por que a IA faz:** mesmo motivo do A2, versão "sóbria".
- **Quem citou:** casos (Capelon, em três seções). É a mesma família do que @antonioducs descreveu.
- **Troca:** título numa cor só. Se tem um termo-chave, ele já está no texto.
- **Pode ficar quando:** uma vez, num contexto editorial com motivo (ex.: o nome do produto em destaque no próprio logotipo do hero).

### A4. Display serif + últimas palavras em itálico

- **Como reconhecer:** headline em serif de display com as 1–2 últimas palavras em itálico. Frequentemente com fundo bege/creme, paleta marrom claro, verde-oliva ou pastel, e texto "calmo" ("A slower kind of morning", "Clareza para decidir melhor.").
- **No código:** `Playfair Display`, `Instrument Serif`, `DM Serif Display`, `Fraunces`, `Cormorant`, `Newsreader`, `EB Garamond` + `<em>`/`<i>`/`italic` dentro do `h1`. Fundos `#f5f0e8`, `#faf7f2`, `stone-50`, `amber-50`.
- **Por que a IA faz:** é o default "elegante/editorial" das skills de frontend que tentam fugir do visual SaaS. Virou o segundo template.
- **Quem citou:** @BertuPeter71 ("provavelmente é em Playfair Display e as duas últimas palavras são em itálico"), @Dan3pm ("qualquer coisa gerada pela skill /Frontend-design. Quase sempre uma fonte serifada com paleta marrom clara / pastel"). Casos: o site do @OF3TA ("Se Escute").
- **Troca:** se serif tem motivo (editorial, marca, setor), use sem o truque do itálico e com uma paleta que venha do conteúdo. Se não tem, a família do design system.
- **Pode ficar quando:** a marca usa essa fonte, ou é uma revista/livro onde itálico tem função (título de obra, termo estrangeiro).

### A5. Card com borda lateral (ou superior) pintada

- **Como reconhecer:** card ou callout com uma listra colorida de 3–4px na esquerda. Variante: listra no topo de cada card (Detran-RO), cores diferentes por card (Se Escute: verde, terracota, azul).
- **No código:** `border-left: 3px|4px solid`, `border-l-4`, `border-l-[3px]`, `border-t-4` em card, `border-inline-start`, `box-shadow: inset 4px 0 0`.
- **Por que a IA faz:** jeito barato de diferenciar cards e "categorizar" sem pensar em conteúdo.
- **Quem citou:** @limasmjoao ("aqueles card com borda lateral pintada"), @ivanchagasp ("border-left"), @El_Sinisttro ("cards com listra do lado"). Casos: Se Escute, Detran-RO (no topo).
- **Troca:** card sem listra. Se a categoria importa, escreva a categoria ou use agrupamento (seções, título de grupo). Se é aviso, use o componente de aviso do design system com ícone e texto.
- **Pode ficar quando:** status semântico real num app (erro/aviso/sucesso) e consistente com o design system.

### A6. Quotation block decorativo

- **Como reconhecer:** bloco de citação com aspas gigantes ou listra lateral, usado pra destacar uma frase de marketing que ninguém disse.
- **No código:** `<blockquote>` com borda lateral, `“` gigante posicionado absoluto, `.quote`, `.callout`.
- **Por que a IA faz:** "quebra o ritmo" da página sem precisar de conteúdo novo.
- **Quem citou:** @ivanchagasp ("quotation block").
- **Troca:** se é citação real (com pessoa, cargo, foto, fonte), tipografia de citação simples. Se é frase de marketing, ela vai pro texto ou sai.
- **Pode ficar quando:** citação verdadeira e atribuída.

### A7. Chip com bolinha pulsando

- **Como reconhecer:** badge "● Disponível agora", "● Live", "● Novo recurso", "● Aceitando clientes" com ponto verde que pisca. Variante: toast flutuante "● Escala publicada" sobre o mockup (Capelon).
- **No código:** `animate-ping`, `animate-pulse`, `@keyframes pulse|ping|blink`, `span.rounded-full.bg-green-500` dentro de pill.
- **Por que a IA faz:** simula "vida" e urgência sem dado real.
- **Quem citou:** @joaquimcassano ("Chip + ausência de imagens é oq mais entrega"), @vborotoo ("Chips (ainda mais aquelas bolinhas pulsando)"). Casos: Capelon.
- **Troca:** corte. Indicador de status só com status real e atualizado (sistema que pode cair, evento ao vivo, estoque).
- **Pode ficar quando:** status page, live stream, dashboard operacional.

### A8. Pill/badge com sparkle acima do hero

- **Como reconhecer:** pill pequena acima do headline: "✨ Novo: IA integrada", "🚀 Lançamento", "Powered by AI", com ícone de brilho e às vezes seta.
- **No código:** `rounded-full border px-3 py-1 text-xs` antes do `h1`, ícone `Sparkles` (lucide), `✨`.
- **Por que a IA faz:** é o eyebrow (A1) versão hero, herdado de landing pages de startup.
- **Quem citou:** @antonioducs ("aquela tag pequena em cima do título com ícone de brilho"), @wdoug_alves (pills).
- **Troca:** corte. Se há novidade real, ela merece frase própria ou link no topo (barra de anúncio) com informação concreta.
- **Pode ficar quando:** um anúncio real e datado, com link pra onde explica.

### A9. Emoji no lugar de ícone

- **Como reconhecer:** 🚀 ⚡ ✨ 🔒 📊 💡 🎯 como ícones de feature, bullets, títulos de card, botões. Na versão extrema ("categoria fubanga"), emoji pra todo lado.
- **No código:** caracteres de emoji em HTML/JSX fora de conteúdo do usuário.
- **Por que a IA faz:** é o "ícone" que não precisa importar nada.
- **Quem citou:** @kmoonxd ("Emojis entrega muito"), @opaulojunqueira ("emojis (não ícones, emojis mesmo)"), @El_Sinisttro ("emoji pra todo lado").
- **Troca:** um set de ícones coerente (um só, mesmo peso de traço) ou nenhum. Lista de features muitas vezes fica melhor só com texto bem escrito.
- **Pode ficar quando:** a marca é informal e o emoji faz parte da voz (e é pontual), ou é conteúdo do usuário (chat, comentário).

### A10. Roxo/índigo padrão do Tailwind

- **Como reconhecer:** acento violeta/índigo, botão roxo, gradiente roxo→rosa ou roxo→azul, glow roxo em fundo escuro.
- **No código:** `violet-500/600`, `indigo-500/600`, `purple-*`, `fuchsia-*`, `#8b5cf6`, `#7c3aed`, `#6366f1`, `#4f46e5`, `#a855f7`, `#9333ea`.
- **Por que a IA faz:** é a cor de exemplo da documentação e dos templates de Tailwind/shadcn, e virou "a cor de IA".
- **Quem citou:** @Cirilorde ("A cor roxa padrão do tailwind").
- **Troca:** cor de acento que venha da marca, do produto, da foto principal ou do setor. Uma só, usada pouco (botão principal, link, um destaque).
- **Pode ficar quando:** a marca é roxa. Aí use o roxo exato da marca, não o `violet-600`.

### A11. "Como funciona" em 3 passos com número no círculo

- **Como reconhecer:** três colunas, círculo com 1/2/3, título de uma palavra ("Configure. Monte. Revise."), duas linhas de texto. Variante: card "Antes" vs. "Com [produto]" (Capelon).
- **No código:** `rounded-full w-10 h-10 flex items-center justify-center` com número, `grid-cols-3`, `steps`, `how-it-works`.
- **Por que a IA faz:** é a seção padrão de landing de SaaS, cabe em qualquer produto.
- **Quem citou:** @antonioducs ("a seção de como funciona em 3 passos com número dentro de um círculo"). Casos: Capelon ("Configure / Monte / Revise", "Antes / Com Capelon").
- **Troca:** mostre o processo de verdade: print do produto em cada etapa, vídeo curto, exemplo real ("a Maria da padaria X montou a escala de 12 pessoas em 4 minutos", se o usuário tiver esse dado). Se o processo é óbvio, corte a seção.
- **Pode ficar quando:** o processo é realmente sequencial e não óbvio (onboarding, compra com etapas), e com conteúdo específico.

### A12. Glassmorphism

- **Como reconhecer:** cards e navbar translúcidos com blur, borda branca fina, sobre gradiente ou blob colorido.
- **No código:** `backdrop-filter: blur`, `backdrop-blur-*`, `bg-white/5|10|20`, `border-white/10|20`.
- **Por que a IA faz:** "parece moderno" e disfarça a falta de imagem com fundo colorido borrado.
- **Quem citou:** @Ricowtf_ ("Aqueles cards em glass morphism já não dá mais").
- **Troca:** superfície sólida. Blur só onde há conteúdo real atrás (navbar sobre foto ou vídeo).
- **Pode ficar quando:** interface de sistema que segue a linguagem da plataforma (ex.: app macOS/iOS com materials nativos).

### A13. Card que parece clicável e não faz nada

- **Como reconhecer:** card levanta, ganha sombra ou borda colorida no hover, cursor vira mãozinha, e não tem link nem ação. "Você espera uma ação e encontra só mais um bloco decorativo."
- **No código:** `hover:-translate-y-1`, `hover:scale-105`, `hover:shadow-xl`, `cursor-pointer`, `transition-all` em `div` sem `href`/`onClick`.
- **Por que a IA faz:** aplica hover em todo card pra "dar interatividade".
- **Quem citou:** @Fagner_Souza.
- **Troca:** hover só em elemento interativo. Card estático não reage. Se o card deveria levar a algum lugar, faça ele ser um link de verdade.
- **Pode ficar quando:** nunca sem ação.

---

## B · Sistema por padrão

### B1. Cara de SaaS pra qualquer negócio

- **Como reconhecer:** hero com headline abstrata + subtítulo + 2 CTAs + microcopy "sem cartão de crédito", logos "trusted by", grid de features, como funciona, depoimentos, pricing com 3 planos e o do meio "mais popular", FAQ, CTA final, footer de 4 colunas. Num site de padaria, escritório de advocacia, evento, igreja, órgão público.
- **Por que a IA faz:** é a estrutura de página mais frequente nos dados de treino.
- **Quem citou:** @eucaioba ("todos sites parecem de uma startup vendendo um SaaS, por mais que o site seja de uma padaria"), @OF3TA ("estética-saas-2026"), @aloneinthesukya. Casos: os três.
- **Troca:** estrutura do tipo de site real. Padaria: fotos, cardápio, horário, endereço, encomenda. Escritório: quem são, áreas, casos, contato. Evento: data, lugar, programação, ingresso. Órgão público: a lista de serviços, busca, o que precisa levar.

### B2. Grid de cards pasteurizados

- **Como reconhecer:** 3, 4 ou 6 cards iguais, cada um com ícone num quadradinho colorido + título + 2 linhas, mesmo tamanho, mesmo raio, mesma sombra. Variante "bento grid" com tamanhos aleatórios sem relação com importância.
- **No código:** `grid-cols-3` + `rounded-xl border p-6` repetido, ícone `lucide-react` em `div.rounded-lg.bg-primary/10`.
- **Quem citou:** @eucaioba ("componentes de card extremamente pasteurizado"), @vborotoo ("card padrão no-brainer"), @opaulojunqueira. Casos: os três.
- **Troca:** a forma vem do conteúdo. Itens com o mesmo peso → lista simples ou tabela. Um item mais importante → ele grande, os outros pequenos. Feature que se mostra → print dela. Texto corrido também é uma opção.

### B3. Ícone em quadradinho colorido (icon tile)

- **Como reconhecer:** ícone de linha dentro de um quadrado arredondado com fundo da cor de acento a 10%. Em todo card, toda lista, todo item de feature.
- **No código:** `rounded-lg|xl bg-*-50|100 p-2|3` envolvendo `<svg>`, `bg-primary/10`.
- **Quem citou:** casos (Capelon, Detran-RO). Faz parte do "card padrão" de @vborotoo.
- **Troca:** ícone solto, sem caixa, quando ajuda a escanear; sem ícone quando não ajuda.

### B4. Ausência de imagens

- **Como reconhecer:** a página inteira é texto, ícone, gradiente e cards. Nenhuma foto, print, gráfico ou pessoa.
- **Quem citou:** @joaquimcassano, @vborotoo. Casos: Se Escute, Detran-RO.
- **Troca:** material real (fotos, prints, dados). Se ainda não existe, use placeholders explícitos e avise.

### B5. Pill e arredondado em tudo

- **Como reconhecer:** botões, badges, inputs, tags, abas, filtros, avatares, tudo `rounded-full`; todos os cards com raio grande; tudo "redondo/circular". Fileira de pills com setores ("Restaurantes, Bares, Clínicas...").
- **No código:** `rounded-full` em excesso, `rounded-2xl|3xl` em todo container, `border-radius: 9999px`.
- **Quem citou:** @wdoug_alves ("Shapes em forma de pill pra tudo quanto é lado"), @Lukekw_ ("botões arredondados"), @El_Sinisttro ("arredondamento pra todo lado"), @jeffpacheco_ ("muito redondo/circular"). Casos: Capelon (fileira de setores).
- **Troca:** escala de raio pequena (ex.: 0, 4, 8). Pill reservado a um tipo de elemento, se tanto. Cantos retos também são uma opção.

### B6. Gradiente de fundo / degradê colorido / neon

- **Como reconhecer:** blobs, mesh gradient, radial atrás do hero, seções alternando gradiente, glow neon em botão e borda, fundo escuro com padrão geométrico e divisor em onda (Detran-RO).
- **No código:** `bg-gradient-to-*`, `linear-gradient`, `radial-gradient`, `conic-gradient`, `blur-3xl` em div absoluto, `box-shadow: 0 0 40px <cor>`, `<svg>` de onda entre seções.
- **Quem citou:** @bakanoobzin ("uso exagerado de degradê colorido"), @opaulojunqueira, @ivanchagasp, @Lukekw_ ("Qualquer tipo de gradiente"), @El_Sinisttro ("Neon, Degradê").
- **Troca:** fundo sólido. A cor vem das fotos, da ilustração própria ou dos dados.
- **Pode ficar quando:** a marca usa, ou o gradiente representa algo (escala de dados, mapa de calor).

### B7. Animação genérica

- **Como reconhecer:** toda seção faz fade-up ao rolar, todo card faz `scale-105` ou sobe no hover, grids aparecem em stagger, números contam de 0 até o valor, marquee de logos infinito, hover idêntico em tudo.
- **No código:** `data-aos`, `framer-motion` com `whileInView`, `animate-fade-*`, `IntersectionObserver` + classe de entrada, `transition-all duration-300` em tudo.
- **Quem citou:** @slowrtz ("o estilo das animações da uma entregada firme"), @paaulo_133 ("As animações"), @Lukekw_ ("animação de hover sempre é a mesma").
- **Troca:** animação só onde explica algo: mudança de estado, feedback de clique, transição entre telas, revelar um dado. O resto entra parado. Respeite `prefers-reduced-motion`.

### B8. Biblioteca com tema de fábrica (shadcn, "standard claude library")

- **Como reconhecer:** componentes com o visual default intacto: cinzas zinc/slate, raio 0.5rem, `Card`/`Badge`/`Button`/`Tabs` de fábrica, sombra sutil igual, sidebar de app padrão. "A assinatura do Claude", reconhecível também em docs e slides.
- **Quem citou:** @metalheadlost ("Shadcn"), @accollctor ("o Claude principalmente parece que tem assinatura"), @gr33d1sg00d_ ("mais um com o standard claude library"), @iamgustavolima ("CLAUDE DESIGN"), @vborotoo ("Design system").
- **Troca:** aplicar os tokens do design system do projeto nos componentes (cor, raio, tipografia, espaçamento, densidade). Usar a biblioteca pela acessibilidade e comportamento, não pela aparência.

### B9. Layout padrão e divisão inorgânica das seções

- **Como reconhecer:** toda seção com o mesmo padding, mesma largura máxima, título centralizado + subtítulo centralizado + conteúdo, alternando fundo claro/cinza. Espaços vazios enormes sem motivo (Detran-RO). Ritmo idêntico do começo ao fim.
- **Quem citou:** @paaulo_133 ("divisão inorgânica das seções do site"), @vborotoo ("layout padrão"), @OnlyPedrinhu ("A organização do site"), @use_leadly ("formatação da página").
- **Troca:** ritmo vindo do conteúdo. Seções de tamanhos diferentes, alinhamento à esquerda como padrão, uma seção que quebra o grid quando merece (imagem sangrando, tabela larga), espaçamento que agrupa o que é relacionado.

### B10. Mockup de device flutuante + UI fake em volta

- **Como reconhecer:** print do produto dentro de um laptop/celular 3D inclinado, com sombra difusa, cercado de toasts e cards flutuantes ("● Escala publicada", "+32% este mês"), às vezes com dados claramente inventados.
- **Quem citou:** casos (Capelon).
- **Troca:** print real do produto, grande, reto, legível, com dados verossímeis do próprio usuário. Se quiser mostrar uma feature, recorte e amplie a parte que importa.
- **Pode ficar quando:** o mockup é a forma mais clara de mostrar que é um app mobile, sem os enfeites flutuantes.

### B11. Copy de template

Ver `reference/clarify.md`. Inclui headline abstrata, subtítulo que repete o headline, "Por que escolher a X?", "Mais X. Mais Y. Menos Z.", "Sem complicação", "Tudo em um só lugar", microcopy "Sem cartão de crédito · Cancele quando quiser", provas sociais genéricas, CTA "Consulte aqui" em caixa alta, excesso de texto.
- **Quem citou:** @OnlyPedrinhu ("as provas sociais a copy meio porca"), @ViUmaVaga ("Visual e palavras específicas"), @vborotoo ("excesso de texto").

---

## C · Fracos sozinhos

| ID | Tell | Quem citou | Quando agir |
|---|---|---|---|
| C1 | Fonte padrão (Inter, Geist, system, Plus Jakarta, DM Sans, Manrope) + "título minimalista" | @Lukekw_, @use_leadly | Junto com A/B. Uma sans boa pode ser a escolha certa. |
| C2 | Cada elemento de uma cor; várias fontes misturadas ("10 fontes") | @El_Sinisttro | Quando não há sistema por trás. |
| C3 | Sombras suaves e iguais em tudo | (extensão) | Junto com B2. |
| C4 | CTA de link em caixa alta com seta ("CONSULTE AQUI →", "SAIBA MAIS →") | casos (Detran-RO) | Junto com A1. |
| C5 | Carrossel com dots onde o ativo vira pill | casos (Detran-RO) | Se o carrossel esconde conteúdo importante. |
| C6 | Checklist com checks em círculo colorido | casos (Capelon) | Junto com B2/B11. |
| C7 | Microcopy de fricção zero sob o botão ("Sem cartão de crédito · 7 dias grátis · Cancelamento a qualquer momento") | casos (Capelon) | Junto com B1. |
| C8 | Dark mode azul-marinho quase preto com texto cinza claro como única opção | (extensão) | Junto com B6. |
| C9 | Botão de alternar tema na navbar de uma landing | casos (Capelon) | Se ninguém pediu. |

---

## Extensão · tells de fora da thread

A thread não citou estes, mas são a mesma escolha média aparecendo em detalhes, e aparecem muito em UI gerada depois que a pessoa já tirou o roxo e os cards. Marcados como extensão, no mesmo formato compacto. Classe pela regra de sempre (A age sozinho, B pesa em grupo, C só com A/B por perto).

| ID | Tell | Como reconhecer / no código | Troca | Pode ficar quando |
|---|---|---|---|---|
| E1 (A) | Faixa de atmosfera no hero | tira mono/caixa alta com substantivos abstratos ligados por ponto ou barra ("MARCA · MOVIMENTO · ESPAÇO", "TYPE / FORM / MOTION") na borda do hero | borda vazia, ou um fato concreto do produto ali | nunca como default |
| E2 (A) | "Role pra baixo" / scroll cue | "Scroll", "Role pra explorar", chevron ou mouse pulando; `animate-bounce` perto do fim do hero | corte: a página já rola, a próxima seção que convide pelo conteúdo | nunca |
| E3 (A) | Cursor piscando em texto estático | caret ou bloco piscando em headline ou terminal fake que ninguém edita; `@keyframes blink` em texto não editável | caret só onde dá pra digitar | campo de texto real, terminal real |
| E4 (A) | Pílula de versão/estado no hero | "BETA", "V0.6", "EARLY ACCESS", "INVITE-ONLY" no hero sem o brief ser de lançamento | status vai pra nav ou link de changelog; o hero vende o produto | anúncio real e datado de lançamento |
| E5 (A) | Faixa de hora/clima/local | chip tipo "Lisboa 14:23 · 18°C" ou relógio ao vivo que não é o produto | corte; hora e clima só se o produto é sobre lugar, viagem ou tempo | produto de lugar/viagem/tempo |
| E6 (B) | Fundo de grade ou bolinha decorativa | grade de linhas, papel milimetrado, pontos em `radial-gradient` esmaecendo na borda com `mask-image`, atrás de seção que não é canvas | superfície lisa, imagem real ou espaço | ferramenta que mede/alinha, com a grade nítida no workspace |
| E7 (B) | Número decorativo de seção | "01 — Descobrir", "02", "03" em seções que não são passos | numere só o que se lê/faz em ordem; senão o título basta | onboarding, processo com etapas reais |
| E8 (B) | Fileira de números grandes sem fonte | 3+ números enormes com legenda minúscula ("99%", "2.4M", "150+") logo abaixo do hero | um número só, real, com uma frase de contexto; senão corte | métrica real e atribuída |
| E9 (B) | Easing de mola/salto em UI de rotina | `animate-bounce`, `easeOutBack`/elastic, `cubic-bezier` com y < 0 ou > 1 em diálogo, menu, chip | ease-out curto que assenta uma vez | marca explicitamente lúdica, nunca em diálogo |
| E10 (B) | Virada de tema no meio da página | página clara que cai numa faixa escura (ou o contrário) no meio do scroll sem motivo de marca | escolha claro, escuro ou sistema uma vez; faixa contrária só pra um CTA/mídia real | uma única quebra para CTA ou mídia |
| E11 (C) | Duas bordas na mesma borda | borda de 1px **e** sombra larga definindo o mesmo card; ou `border-t` + `border-b` em toda linha de lista | escolha um tratamento de borda: fio **ou** elevação; um divisor só entre linhas | junto com B2/B9 |
| E12 (C) | Raio extremo em card pequeno | card pequeno com `rounded-3xl`/`rounded-[2rem+]` espremendo o conteúdo numa bolha | raio por papel: controle pequeno, card médio; raio grande é pra pill e mídia | junto com B5 |
| E13 (C) | Texto cinza sobre superfície colorida | `bg-*-600 text-gray-400`, cinza neutro sobre painel saturado | tinta clara, ou um tom da própria cor da superfície; confira o contraste | — |
| E14 (C) | Corpo justificado ou em caixa alta | `text-align: justify` ou `uppercase` em parágrafo | texto alinhado à esquerda, caixa de frase; caixa alta só em rótulo curto | rótulo curto, nunca parágrafo |

### Extensão · unslop de tela funcional (@gkurttech)

Fonte: vídeo "How to unslop your UI, part 1" (@gkurttech, `x.com/gkurttech/status/2136014514784989589`). A borda colorida decorativa em todo item de lista já está coberta em **A5**.

#### E15 (A). Modal dentro de modal

- **Como reconhecer:** abrir um modal, drawer ou dialog a partir de outro modal já aberto (ex.: modal de edição que abre segundo modal pra escolher item, confirmar opção ou selecionar data).
- **No código:** `<dialog>`, `<Modal>`, `<Dialog>`, `<AlertDialog>` ou `role="dialog"`/`aria-modal="true"` aninhado dentro de outro (checado pelo `scripts/audit.py`).
- **Por que a IA faz:** resolve cada subfluxo com o componente mais isolado que conhece (`Dialog`), empilhando camadas em vez de projetar o estado inline.
- **Troca:** use seletor inline, popover/combobox, expansão no próprio modal, ou troque o fluxo para uma página/rota dedicada com passo anterior claro.
- **Pode ficar quando:** confirmação destrutiva irreversível disparada de dentro de um editor em modal (ex.: "Descartar alterações?" ao fechar com rascunho sujo), e ainda assim com profundidade máxima 2.

#### E16 (A). Layout shift por imagem ou conteúdo tardio sem espaço reservado

- **Como reconhecer:** imagem, avatar, embed ou bloco assíncrono chega depois do primeiro render e empurra o restante da página pra baixo (CLS visível).
- **No código:** `<img>` sem `width`+`height`, sem `aspect-*`/`aspect-ratio` e sem dimensões fixas (`w-*` + `h-*` ou `size-*`) — inclusive `w-full h-auto` sem aspect-ratio (checado pelo `scripts/audit.py`).
- **Por que a IA faz:** escreve `<img src={url} className="w-full" />` esperando que o CSS "se ajuste sozinho" quando a imagem carregar.
- **Troca:** reserve o retângulo antes do carregamento com `width`/`height` intrínsecos, `aspect-ratio` (`aspect-video`, `aspect-square`, `aspect-[4/3]`) ou container de dimensão fixa com `object-cover`.
- **Pode ficar quando:** mídia cujo tamanho intrínseco é realmente desconhecido e renderizada abaixo da dobra sem conteúdo interativo logo abaixo, ou quando já envolve um container de altura fixa/min-height equivalente.

#### E17 (A). Skeleton que não casa com a geometria do layout final

- **Como reconhecer:** tela de carregamento mostra blocos genéricos (três barras horizontais, um retângulo grande ou 1 coluna) e, ao carregar, troca pra uma tabela, grid de 3 colunas ou cards com outra altura — causando salto visual.
- **No código:** branch de loading com `<Skeleton>` / `.skeleton` usando `<table>` ausente quando o layout final é tabela, `grid-cols-*` diferente do layout final, ou bloco monolítico (`h-48`–`h-96`) no lugar de lista/grid (checado pelo `scripts/audit.py`).
- **Por que a IA faz:** cola um placeholder genérico de 3 linhas de `<Skeleton>` sem espelhar o componente real que vai entrar no lugar.
- **Troca:** espelhe a mesma grade, número de colunas, altura aproximada de linha e hierarquia do conteúdo real (idealmente reutilizando o mesmo wrapper de layout).
- **Pode ficar quando:** carregamento inicial de tela inteira antes de saber qual tipo de visão será exibido (ex.: roteamento por permissão), mantendo a moldura principal estável.

#### E18 (A). Copy de marketing ou slogan em tela funcional

- **Como reconhecer:** frase de venda, promessa abstrata ou slogan ("Potencialize sua produtividade", "Sua gestão sem complicação", "Bem-vindo ao futuro do seu fluxo") dentro de dashboard, configurações, modal ou empty state de um app onde o usuário já está logado. (Complementa **B11**, que cobre clichês de copy em geral.)
- **No código:** revisão manual (o `B11` no `scripts/audit.py` já pega parte dos clichês de marketing).
- **Por que a IA faz:** reutiliza o tom de landing page em qualquer título ou estado vazio pra "preencher" a interface com entusiasmo.
- **Troca:** nomeie a tela, o estado atual ou a próxima ação concreta ("Nenhum pedido aberto", "Criar fatura", "Configurações de faturamento").
- **Pode ficar quando:** paywall/upsell explícito de upgrade de plano ou tela única de boas-vindas de onboarding onde o valor do recurso ainda precisa ser apresentado.

#### E19 (B). Badge/pill em todo estado (badge é pra exceção)

- **Como reconhecer:** toda linha de lista ou tabela carrega um badge colorido, inclusive para o estado normal/esperado ("Ativo", "Pago", "Ok", "Padrão"), transformando a lista num arco-íris onde nada chama atenção (viola o efeito Von Restorff).
- **No código:** lista (`<ul>`, `<ol>`, `<tbody>`) com badge/pill em ≥80% dos itens (mínimo 3) ou `<Badge>` renderizado incondicionalmente dentro de `.map()` (checado pelo `scripts/audit.py`).
- **Por que a IA faz:** mapeia toda coluna de `status` pra um `<Badge>` colorido por padrão, tratando estado normal e exceção com o mesmo peso visual.
- **Troca:** deixe o estado padrão em texto simples discreto (ou omita) e reserve badge/cor apenas para exceções que pedem ação ou atenção (atrasado, erro, pendente, bloqueado).
- **Pode ficar quando:** o status é o dado principal sendo comparado em todas as linhas (ex.: pipeline de pedidos em múltiplos estágios ativos, painel de monitoramento/CI), usando tom neutro para o estado normal.

#### E20 (B). Texto de ajuda explicando campo óbvio

- **Como reconhecer:** linha de helper text sob cada campo repetindo o próprio rótulo ("Digite seu endereço de e-mail", "Informe seu nome completo", "Escolha uma senha").
- **No código:** revisão manual (`<p>`/`<small>`/`FormDescription` logo após `<label>`/`<input>` que apenas parafraseia o rótulo).
- **Por que a IA faz:** preenche o slot `FormDescription` dos templates de formulário (shadcn/Radix) em todos os campos pra parecer "completo e amigável".
- **Troca:** corte. Só escreva helper text quando responder a uma dúvida real que o rótulo não resolve: regra de formato, limite, impacto de privacidade ou consequência da mudança.
- **Pode ficar quando:** há restrição real não óbvia (ex.: "Usado nas notas fiscais; não pode ser alterado depois", "Mínimo 12 caracteres", fuso horário aplicado).

#### E21 (B). Bloco decorativo acima da lista (boas-vindas, estatística e filtro sem uso)

- **Como reconhecer:** antes de mostrar a lista principal, a tela empilha um banner de boas-vindas ("Olá, Fulano!"), 3–4 cards de KPI óbvios ("Total: 4", "Ativos: 4") e uma barra de filtros/abas pra meia dúzia de itens, empurrando o trabalho real pra baixo da dobra.
- **No código:** revisão manual (header de boas-vindas + fileira de stat cards + barra de filtros acima de lista curta ou sem volume que justifique).
- **Por que a IA faz:** aplica o template genérico de "dashboard SaaS" em qualquer tela de listagem pra preencher espaço vertical.
- **Troca:** comece direto pelo título da lista, ação primária e os próprios itens. Traga métricas ou filtros só quando o volume ou a tarefa pedir — e em linha compacta quando precisarem existir.
- **Pode ficar quando:** dashboard analítico cujo objetivo principal é resumir grandes volumes antes do drill-down, ou lista com volume real onde filtro/busca é o caminho principal.

#### E22 (B). Alvo de clique pequeno quando a linha inteira pode ser o alvo

- **Como reconhecer:** linha de lista ou tabela onde só um chevron `>`, um ícone pequeno ou a palavra "Abrir" no canto direito é clicável, enquanto clicar no nome ou no corpo da linha não faz nada (viola a Lei de Fitts).
- **No código:** revisão manual (`<li>`/`<tr>` sem ação de linha, contendo apenas um botão/link pequeno na ponta direita).
- **Por que a IA faz:** coloca o `<Link>` ou `onClick` só no botão de ação da última coluna sem estender a área clicável pro item.
- **Troca:** torne a linha inteira clicável (link cobrindo a linha ou `onClick` + teclado/foco acessível) e mantenha ações secundárias pontuais com `stopPropagation` ou menu próprio.
- **Pode ficar quando:** a linha tem múltiplas ações independentes com mesmo peso, seleção de texto frequente (logs, IDs copiáveis) ou células editáveis inline.

#### E23 (B). Layout inventado pra fluxo comum

- **Como reconhecer:** fluxo padrão de app (configurações, caixa de entrada, lista+detalhe, login, checkout, perfil) montado com arranjo exótico — cards flutuantes em vez de lista, wizard pra 3 campos, navegação em lugares inesperados — obrigando o usuário a reaprender o básico (viola a Lei de Jakob).
- **No código:** revisão manual (comparar com o padrão estabelecido do tipo de tela em `reference/operate.md`).
- **Por que a IA faz:** tenta parecer "criativa" ou aplica estética de vitrine (Persuade) numa tela operacional (Operate).
- **Troca:** use o padrão de app real que o usuário já conhece (lista+detalhe, formulário vertical agrupado, abas de configurações) e invista o capricho em clareza, velocidade e estados reais.
- **Pode ficar quando:** o fluxo é genuinamente diferente do padrão de mercado e o novo arranjo reduz passos ou erro de forma mensurável (e está previsto no brief).

### Extensão · unslop parte 2 (@gkurttech + `gwevans/skills`)

Fontes: vídeo "How to unslop your UI, part 2" (@gkurttech, `x.com/gkurttech/status/2136422260567314558`) e `gwevans/skills` (`skills/deslop-ui`). Já cobertos acima e não duplicados: glow/gradiente roxo (**A10** + **B6**), emoji como ícone (**A9**), indicador pulsante sem tempo real (**A7**), eyebrow sem informação (**A1**) e métricas inventadas como prova social (**E8** + **B11**).

#### E24 (B). Scrollbar padrão grossa empurrando o layout

- **Como reconhecer:** barra de rolagem nativa larga ocupando largura útil em painéis internos, sidebars ou listas roláveis — e fazendo o conteúdo saltar horizontalmente quando a rolagem aparece ou some.
- **No código:** revisão manual (contêineres com `overflow-y: auto|scroll` sem `scrollbar-width: thin`, `scrollbar-gutter: stable` ou estilização discreta/overlay).
- **Por que a IA faz:** aplica `overflow-y-auto` em painéis e drawers sem estilizar a barra nem reservar a calha, herdando o chrome pesado do navegador.
- **Troca:** use barra fina e discreta (`scrollbar-width: thin`, cores do tema) e `scrollbar-gutter: stable` quando a rolagem alterna com frequência, mantendo o contraste suficiente pra arrastar.
- **Pode ficar quando:** rolagem principal da página onde o usuário espera o comportamento padrão do SO, ou plataforma que já usa overlay scrollbars nativas e o usuário depende de acessibilidade de barra larga.

#### E25 (A). Botão com rótulo genérico ("OK", "Confirmar", "Enviar")

- **Como reconhecer:** botão de ação ou diálogo rotulado com `OK`, `Confirmar`, `Enviar`, `Submit`, `Sim`, `Continuar` ou `Clique aqui` em vez de nomear o verbo e o objeto reais — inclusive CTAs vagos em cards de produto (@harshildesigner).
- **No código:** `<button>`/`<Button>` cujo texto inteiro é um rótulo genérico (`OK`, `Confirmar`, `Confirm`, `Submit`, `Enviar`, `Sim`, `Yes`, `Continuar`, `Continue`, `Clique aqui`, `Click here`) (checado pelo `scripts/audit.py`).
- **Por que a IA faz:** usa rótulos de placeholder que servem pra qualquer formulário ou diálogo sem ler o contexto da ação.
- **Troca:** nomeie exatamente o que acontece ao clicar ("Criar projeto", "Excluir conta", "Adicionar ao carrinho", "Salvar alterações"), como reforçado em `gwevans/skills` e `reference/clarify.md`.
- **Pode ficar quando:** aviso informativo puro sem consequência ("Entendi" / "OK" num alerta somente leitura) ou passo trivial cujo verbo já está inequívoco no título imediatamente acima.

#### E26 (B). Tamanhos de fonte demais no mesmo componente

- **Como reconhecer:** um único card, painel ou item de lista mistura 5–7 tamanhos de texto diferentes (micro-label, subtítulo, título, valor, unidade, badge, rodapé), quebrando a escala e gerando ruído visual.
- **No código:** 5 ou mais `font-size` distintos (`text-xs`..`text-*xl`, `text-[...]`, `font-size:`) dentro de um mesmo card/componente compacto (checado pelo `scripts/audit.py`).
- **Por que a IA faz:** ajusta cada linha isoladamente (`text-xs`, `text-sm`, `text-base`, `text-lg`, `text-2xl`) em vez de trabalhar com 2–3 degraus de tamanho + peso e cor.
- **Troca:** reduza para no máximo 3 tamanhos por componente (ex.: valor/título principal, corpo, metadado) e crie hierarquia com peso, cor e espaçamento.
- **Pode ficar quando:** componente denso de dados (ficha técnica, recibo, placa financeira) cuja tipografia exige níveis distintos e intencionais do design system.

#### E27 (B). Caractere incomum decorativo (¶, §, travessão longo, separadores)

- **Como reconhecer:** símbolos tipográficos raros (`¶`, `§`, `†`, `‡`, `✦`, `❖`), travessões longos (`—`) enfeitando títulos/rótulos de interface, ou palavras coladas com separadores (`word · word`, `a | b` — `gwevans/skills`) no lugar de espaçamento/layout.
- **No código:** caracteres decorativos (`¶`, `§`, `†`, `‡`, `✦`, `✧`, `❖`, `◈`, `❧`, `❦`) em texto de markup, ou travessão `—` dentro de rótulos curtos (`<h1..h6>`, `<button>`, `<label>`, `<span>`) (checado pelo `scripts/audit.py`).
- **Por que a IA faz:** imita prosa editorial ou tenta dar "sofisticação tipográfica" com caracteres ornamentais em vez de usar alinhamento e hierarquia.
- **Troca:** remova o ornamento e deixe o layout separar os elementos (colunas, espaçamento, quebra de linha). Em UI funcional, use pontuação simples e literal.
- **Pode ficar quando:** texto jurídico/acadêmico onde `§` (parágrafo de lei) ou `¶` tem significado técnico real, ou prosa editorial longa onde o travessão faz parte da redação.

#### E28 (B). Controles diferentes pra mesma decisão

- **Como reconhecer:** na mesma tela ou app, escolhas booleanas equivalentes (ligar/desligar, sim/não) aparecem ora como checkbox, ora como toggle switch, ora como botões segmentados Sim/Não, ora como radio buttons.
- **No código:** revisão manual (comparar os controles usados para decisões booleanas na mesma superfície).
- **Por que a IA faz:** gera cada seção ou formulário de forma independente e escolhe um controle diferente por bloco sem padronizar o vocabulário.
- **Troca:** defina uma regra única por tipo de decisão (ex.: switch para efeito imediato, checkbox para escolha salva no envio) e aplique a mesma convenção em toda a interface.
- **Pode ficar quando:** a semântica de aplicação muda de fato (switch aplica na hora vs. checkbox dentro de um formulário com botão "Salvar").

### Extensão · unslop de dashboard (@yasirahmadnoori + `gwevans/skills`)

Fonte: "Unslopping a vibecoded dashboard" (@yasirahmadnoori, `x.com/yasirahmadnoori/status/2136318444178198718`), complementado por `gwevans/skills`.

#### E29 (B). Cardificação de métricas relacionadas

- **Como reconhecer:** 4–6 cards separados com borda e sombra própria, cada um guardando um único número da mesma família (ex.: Total, Ativos, Pendentes, Concluídos), picotando a leitura em caixas repetitivas.
- **No código:** revisão manual (grade de cards individuais de KPI que pertencem ao mesmo domínio).
- **Por que a IA faz:** encapsula cada métrica num `<Card>` pronto de biblioteca em vez de compor um contêiner único com divisores leves.
- **Troca:** agrupe métricas da mesma família num único contêiner segmentado (faixa horizontal com divisores sutis ou grid interno sem bordas aninhadas), deixando o olho varrer os números em sequência.
- **Pode ficar quando:** cada card dispara uma navegação/ação própria ou representa fontes independentes com granularidades diferentes.

#### E30 (B). Métrica vazia ou sem ação exibida (ex. "Cancelled 0")

- **Como reconhecer:** card de KPI exibindo `0` ("Cancelados: 0", "Erros: 0", "Reembolsos: 0") com o mesmo destaque de métricas ativas, ocupando espaço nobre sem oferecer nenhuma ação ao usuário (`gwevans/skills`: remover dados de baixo valor em que o usuário não pode agir).
- **No código:** card/tile compacto de métrica exibindo valor literal `0` (`0`, `0%`, `$0`, `R$ 0`) ao lado de um rótulo curto (checado pelo `scripts/audit.py`).
- **Por que a IA faz:** renderiza todos os estados possíveis do enum como KPI tiles fixos pra "preencher" a fileira de 4 colunas.
- **Troca:** oculte métricas zeradas sem ação ou recolha-as num detalhe secundário; só mantenha um card visível quando o zero for um estado que precisa de confirmação ou tiver CTA claro.
- **Pode ficar quando:** zero é o próprio objetivo operacional monitorado (ex.: "Incidentes abertos: 0", "Alertas críticos: 0", "Faturas vencidas: 0" em painel de saúde/SLA).

#### E31 (B). Número de KPI sem contexto nem hierarquia

- **Como reconhecer:** métrica solta ("42") sem período, sem comparação/delta ("+3 esta semana", "vs. mês passado") e com o rótulo quase do mesmo tamanho/peso do número.
- **No código:** revisão manual (conferir se KPIs têm unidade/período, delta comparativo quando útil e contraste claro entre número grande e rótulo pequeno).
- **Por que a IA faz:** joga `label` + `value` num card mínimo sem modelar o dado de comparação nem calibrar a escala tipográfica.
- **Troca:** destaque o número (tamanho maior, `tabular-nums`), mantenha o rótulo curto e discreto, e inclua contexto ou variação ("+12% vs. 30d", "3 pendentes hoje") quando ajudar a decidir.
- **Pode ficar quando:** contagem absoluta autoexplicativa (ex.: "12 membros no time") onde variação temporal não ajuda a decisão.

#### E32 (B). Cor sem função ou monocromia total no dashboard

- **Como reconhecer:** dois extremos opostos — ou cada card/ícone/gráfico ganha uma cor arbitrária (arco-íris, primo de **C2**), ou a tela inteira fica cinza chapado sem sinalizar estado nem destaque.
- **No código:** revisão manual (avaliar se a cor aparece apenas onde carrega significado: estado, série de gráfico, status, ação primária).
- **Por que a IA faz:** ou decora cada bloco com uma cor da paleta pra "dar vida", ou remove todas as cores no modo neutro sem restabelecer sinais semânticos.
- **Troca:** mantenha a base neutra e construa hierarquia primeiro com tamanho e peso (`gwevans/skills`); aplique cor apenas onde significa algo (status, delta positivo/negativo, série de gráfico, ação primária).
- **Pode ficar quando:** marca explicitamente cromática ou visualização categórica onde cada cor mapeia uma legenda real e estável.

#### E33 (B). Gráfico de leitura indireta (donut de estados) onde barra segmentada lê direto

- **Como reconhecer:** gráfico de rosca/pizza (donut) para 3–5 estados simples, obrigando o olhar a cruzar fatias angulares com uma legenda distante pra descobrir qual proporção domina.
- **No código:** revisão manual (componentes `PieChart`/`Doughnut` usados para distribuição simples de poucas categorias).
- **Por que a IA faz:** associa "dashboard" automaticamente a um donut chart como decoração visual.
- **Troca:** troque por uma barra horizontal segmentada (stacked bar) com porcentagem e legenda direta logo abaixo — leitura instantânea em menos altura vertical.
- **Pode ficar quando:** a parte-do-todo precisa destacar um único percentual dominante (ex.: progresso único de meta) e o valor central já entrega a leitura sem cruzar legenda.

#### E34 (A). Ação primária com mesmo peso das secundárias (botões concorrendo)

- **Como reconhecer:** dois ou mais botões lado a lado com o mesmo preenchimento, tamanho e contraste (ex.: "Ver detalhes" e "Adicionar" preenchidos iguais, ou dois CTAs vagos competindo no card de produto — @yasirahmadnoori, @harshildesigner e `gwevans/skills`: "Use one filled primary button per view").
- **No código:** revisão manual (verificar se há mais de um botão primário preenchido competindo na mesma visão ou card).
- **Por que a IA faz:** aplica o estilo default de `<Button>` em toda ação sem decidir qual é o caminho principal da tela.
- **Troca:** deixe um único CTA dominante preenchido por visão/card nomeando a ação principal; rebaixe ações secundárias para outline, ghost ou link discreto.
- **Pode ficar quando:** decisão genuinamente simétrica onde duas escolhas têm exatamente o mesmo peso e nenhuma é recomendada (ex.: escolher entre dois modos equivalentes).

### Extensão · unslop de card de produto (@harshildesigner)

Fonte: "Solving UX issues for the product card" (@harshildesigner, `x.com/harshildesigner/status/2136472564553965929`). Botões vagos e concorrentes foram fundidos em **E25** e **E34**.

#### E35 (B). Foto do produto pequena com espaço morto no card

- **Como reconhecer:** imagem do produto encolhida dentro de uma caixa com padding largo, bordas sobrando e fundo vazio em volta, reduzindo o detalhe do item que o usuário quer avaliar.
- **No código:** revisão manual (checar se a foto do card está espremida por padding interno desnecessário em vez de ocupar o topo em full-bleed ou proporção generosa).
- **Por que a IA faz:** aplica o mesmo `p-6` do card de texto ao container inteiro, empurrando a foto pra dentro.
- **Troca:** coloque a foto full-bleed no topo do card (com `aspect-ratio` reservado, ver **E16**) e aplique o padding apenas na área de texto abaixo.
- **Pode ficar quando:** produto recortado em fundo transparente sobre superfície padronizada de catálogo (ex.: eletrônicos/calçados em grid técnico) onde respiro uniforme evita colisões entre fotos.

#### E36 (B). Preço sem hierarquia nem transparência

- **Como reconhecer:** preço final, preço antigo e desconto aparecem no mesmo tamanho/cor ou fora de ordem, omitindo quanto o usuário economiza em valor absoluto e se há impostos incluídos.
- **No código:** revisão manual (conferir ordem, escala tipográfica e clareza do bloco de preço em cards de produto/planos).
- **Por que a IA faz:** imprime os campos do objeto `product` numa linha genérica (`{oldPrice} {price} {discount}%`) sem priorizar o que decide a compra.
- **Troca:** mostre o preço final grande primeiro, o antigo menor e riscado ao lado, a economia em valor absoluto além do % quando relevante ("Economize R$ 80 (20%)") e indique no próprio card se impostos estão incluídos.
- **Pode ficar quando:** catálogo B2B sob consulta ou produto sem desconto/variação fiscal relevante (evite inventar preço riscado ou economia inexistente).

#### E37 (B). Opção escondida em dropdown quando cabe visível

- **Como reconhecer:** seletor `<select>` fechado pra 2–5 variantes óbvias (cores, tamanhos, planos) que caberiam visíveis em linha, escondendo as opções e exigindo cliques extras pra comparar.
- **No código:** revisão manual (`<select>`/`Dropdown` para listas curtas de variantes como cor ou tamanho).
- **Por que a IA faz:** trata toda propriedade selecionável como um `<select>` genérico de formulário.
- **Troca:** exponha variantes curtas diretamente no card — ex.: swatches de cor com nome da cor ativa e estado selecionado claro (borda/anel de foco e acessibilidade de teclado).
- **Pode ficar quando:** há muitas opções (ex.: >6–8 variantes ou grade longa de numerações) que quebrariam o ritmo visual do card se exibidas todas abertas.

#### E38 (B). Custo ou prazo surpresa só no checkout

- **Como reconhecer:** o card mostra apenas o preço do produto e esconde frete, estimativa de entrega ou taxas obrigatórias até o carrinho/checkout, causando abandono tardio.
- **No código:** revisão manual (verificar se informação essencial de frete/prazo aparece no card ou resumo do item quando disponível).
- **Por que a IA faz:** monta o card só com título, foto, preço e botão, ignorando o custo total e o tempo de entrega que decidem a compra.
- **Troca:** exiba frete (ex.: "Frete grátis" ou estimativa) e prazo de entrega diretamente no card quando conhecidos, reduzindo surpresa no checkout.
- **Pode ficar quando:** frete ou prazo depende obrigatoriamente de CEP/endereço ainda não informado — nesse caso indique isso de forma curta ("Frete calculado no CEP") em vez de omitir.

## Trocas que são o mesmo default (não faça)

| Saindo de | Não vá pra | Porque |
|---|---|---|
| Roxo do Tailwind | Bege + verde-oliva + serif | É o default do `/frontend-design` (A4) |
| Inter | Playfair com itálico | A4 |
| Gradiente | Glassmorphism | A12 |
| Emoji | Ícone lucide em quadradinho colorido | B3 |
| Eyebrow caixa alta | Eyebrow em serif itálico | Continua sendo A1 |
| Cards com sombra | Cards com borda lateral | A5 |
| Hero centralizado | Hero split texto/mockup flutuante | B10 |
| "Transforme seu negócio" | "Clareza para decidir melhor" | Continua abstrato |

A saída de verdade é sempre a mesma: voltar ao conteúdo, ao material real e às referências escolhidas pelo usuário.
