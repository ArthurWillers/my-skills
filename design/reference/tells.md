# Catálogo de tells de UI gerada por IA

Classes:
- **A · assinatura de template:** uma ocorrência já justifica correção.
- **B · sistema padrão:** importa quando 2+ aparecem juntos.
- **C · fraco sozinho:** aja apenas quando aparecer junto com A ou B na mesma página.

Os IDs correspondem à saída de `scripts/audit.py` (`A*`, `B*`, `C*`, `E*`).

## A · Assinaturas de template

| ID | Tell | Sinal / código | Por que entrega IA | Correção | Exceção legítima |
|---|---|---|---|---|---|
| A1 | Eyebrow acima do título | Rótulo pequeno em caixa alta com espaçamento largo acima de `h1`/`h2` (`uppercase tracking-widest text-xs`, `.eyebrow`, `.kicker`, frequentemente com `—`/`•`/`✨`). | Hierarquia barata de template SaaS sem trabalho de conteúdo. | Corte; mova metadados reais (categoria, data, nº da seção) para breadcrumb, linha de metadados ou título. | Categoria editorial acima da manchete, docs numerados; nunca em todas as seções. |
| A2 | Palavra em gradiente no título | 1–2 palavras do título em gradiente (`bg-clip-text text-transparent bg-gradient-to-*`). | Clichê padrão de ênfase de startup. | Cor sólida no título; enfatize com copy, peso, tamanho ou imagem. | A identidade da marca é literalmente um gradiente. |
| A3 | Título bicolor | Título escuro com as últimas 1–3 palavras na cor de acento (`<h1>...<span class="text-primary">`). | Irmão "sóbrio" do A2. | Título em uma única cor. | Uma vez em lockup editorial/hero com motivo claro. |
| A4 | Serifada display + cauda em itálico | Serifada display (`Playfair`, `Instrument Serif`, `Fraunces`, etc.) com as últimas 1–2 palavras em itálico sobre pastel bege/creme/oliva. | Segundo template de IA (padrão "editorial/calmo"). | Use serifada só se o conteúdo/marca sustentar, sem truque de itálico nem paleta bege pronta. | Fonte da marca, ou itálico editorial real (títulos de obras, termos estrangeiros). |
| A5 | Card com faixa colorida na lateral/topo | Barra colorida de 3–4px na esquerda/topo dos cards (`border-l-4`, `border-t-4`, sombra interna). | Diferenciação barata sem estrutura. | Card simples; use agrupamento, títulos ou alerta próprio do DS com ícone+texto. | Componente semântico consistente de alerta/status do DS. |
| A6 | Bloco de citação decorativo | `“` gigante ou `<blockquote>` com faixa envolvendo copy de marketing inventada. | Enchimento para quebrar o ritmo da página. | Citação real atribuída (pessoa, cargo, fonte) ou transforme em texto comum / corte. | Citação real atribuída. |
| A7 | Ponto "live" pulsando falso | Badge "● Live / Available now" com `animate-ping`/`animate-pulse` sem feed em tempo real. | Simula vida/urgência sem dados ao vivo. | Corte; pulse apenas quando for realmente ao vivo. | Página de status em tempo real, transmissão ao vivo, monitor ativo de operações. |
| A8 | Pílula com brilho no hero | Pílula pequena acima do hero (`✨ New: AI powered`, `rounded-full` + `Sparkles`). | Versão de hero do A1. | Corte; novidade real ganha barra de anúncio datada ou frase concreta. | Anúncio de lançamento real e datado com link. |
| A9 | Emoji como ícone | `🚀 ⚡ ✨ 🔒 📊` usados como ícones de recurso, bullets, botões. | Substituto sem importação no lugar de ícones reais. | Conjunto real de ícones **preenchidos** (veja `craft-floor.md`) ou nenhum ícone. | Voz de marca informal (com parcimônia) ou conteúdo gerado por usuários. |
| A10 | Roxo/índigo padrão do Tailwind | `violet-500/600`, `indigo-500/600`, `purple-*`, glow roxo em fundo escuro. | Padrão da documentação do Tailwind/shadcn, hoje "a cor de IA". | Acento derivado da marca/produto/foto, usado com parcimônia. | A marca é genuinamente roxa (use o hex exato da marca). |
| A11 | Círculos numerados em 3 passos | 3 colunas com círculos `1/2/3` + títulos de uma palavra ("Configure. Build. Ship."). | Enchimento genérico de SaaS que serve em qualquer produto. | Mostre screenshots reais do produto, vídeo curto ou exemplo concreto; corte se for óbvio. | Processo realmente sequencial e não óbvio com passos específicos. |
| A12 | Glassmorphism | Cards translúcidos borrados (`backdrop-blur-*`, `bg-white/10`) sobre blobs/gradientes. | Disfarça a falta de imagens reais. | Superfícies sólidas; use blur apenas sobre foto/vídeo/conteúdo real. | Linguagem nativa de material do SO (macOS/iOS). |
| A13 | Card falso-clicável | `div` estático com `hover:-translate-y-1`, `hover:scale-105`, `cursor-pointer` e sem link/ação. | Hover aplicado indiscriminadamente em tudo. | Hover apenas em elementos interativos; transforme em link real ou remova o hover. | Nunca sem ação. |

## B · Sistema padrão

| ID | Tell | Sinal / código | Correção |
|---|---|---|---|
| B1 | Template SaaS para qualquer negócio | Hero abstrato + 2 CTAs + "sem cartão de crédito" + logos + recursos em 3 col + preços em 3 níveis + FAQ em sites não-SaaS. | Combine com o tipo real de site (padaria: cardápio/horários/endereço; agência: portfólio/equipe/contato; governo: serviços/busca). |
| B2 | Grid de cards pasteurizado | 3–6 cards idênticos `rounded-xl border p-6` (quadrado de ícone + título + 2 linhas) ou bento grid arbitrário. | Deixe o conteúdo escolher a forma: lista, tabela, hierarquia assimétrica, screenshot real ou texto corrido. |
| B3 | Ícone em quadrado colorido | Ícone dentro de `rounded-lg bg-primary/10 p-2` em todo card/recurso. | Ícone solto quando ajuda a escanear; remova o ícone quando não ajuda. |
| B4 | Ausência de imagens | Só texto, ícones, gradientes e cards — zero fotos, screenshots ou gráficos de dados. | Fotos/screenshots/gráficos reais; se não houver, use placeholders explícitos e sinalize. |
| B5 | Pílula / tudo arredondado demais | `rounded-full` ou `rounded-2xl/3xl` igualmente em botões, tags, inputs, cards, abas. | Escala pequena de raios (ex.: 0/4/8 ou 8/12); reserve pílula para no máximo um papel. |
| B6 | Gradientes de fundo / glow / neon | Blobs, gradientes mesh/radiais, orbes `blur-3xl`, glow neon (`box-shadow: 0 0 40px`), divisores em onda SVG. | Superfícies sólidas; cor vem de imagens ou dados (exceção: marca ou escala de dados). |
| B7 | Movimento decorativo genérico | Toda seção faz fade-up no scroll (`whileInView`, `data-aos`), números estáticos de marketing contam `0→N`, marquees infinitos, lifts de hover idênticos. | Use movimento com propósito (`morph.md`): morph de estado, reflow de filtro, colapso ao deletar, números rolling ao vivo, stagger curto de lista; conteúdo estático entra parado. |
| B8 | Tema padrão de biblioteca | Padrões intocados de shadcn/zinc/slate, raios/sombras/sidebars idênticos. | Aplique os tokens do projeto (cor, tipografia, raio, densidade); use bibliotecas pelo comportamento/a11y, não pelo visual padrão. |
| B9 | Ritmo monótono de seções | Mesmo padding, max-width, título centralizado, faixas alternadas claro/cinza do início ao fim. | Ritmo guiado pelo conteúdo: alinhamento à esquerda como padrão, proporções variadas, quebras full-bleed quando merecidas. |
| B10 | Mockup inclinado flutuante + UI falsa | Laptop/celular inclinado em 3D cercado por toasts falsos flutuantes ("+32% este mês"). | Screenshot grande, reto e legível do produto real com dados plausíveis (ou moldura mobile limpa sem poluição flutuante). |
| B11 | Copy de template | Manchetes abstratas, "Tudo em um só lugar", "Sem cartão de crédito", prova social genérica, "SAIBA MAIS →" em caixa alta. | Linguagem específica do produto (veja `clarify.md`). |

## C · Fracos sozinhos (aja quando combinados com A/B)

| ID | Tell | Quando agir |
|---|---|---|
| C1 | Sans padrão (`Inter`, `Geist`, `Plus Jakarta`, `DM Sans`, `Manrope`) + título "minimalista" | Junto com A/B; uma boa sans ainda pode ser a escolha certa. |
| C2 | Cores arbitrárias / famílias tipográficas demais | Quando nenhum sistema as governa. |
| C3 | Sombras suaves idênticas em tudo | Junto com B2. |
| C4 | CTA em caixa alta com seta (`LEARN MORE →`) | Junto com A1. |
| C5 | Carrossel com ponto ativo expandindo em pílula | Quando o carrossel esconde conteúdo importante. |
| C6 | Checkmarks em círculo colorido em listas | Junto com B2/B11. |
| C7 | Microcopy "zero fricção" sob o CTA ("Sem cartão · Cancele quando quiser") | Junto com B1. |
| C8 | Dark mode azul-marinho quase preto com texto cinza lavado como única opção | Junto com B6. |
| C9 | Toggle de tema na navbar de uma landing page | Quando ninguém pediu por isso. |

## E · Catálogo estendido anti-slop

### Hero, superfície e ritmo (E1–E14)

| ID | Tell | Sinal / código | Correção | Exceção |
|---|---|---|---|---|
| E1 (A) | Faixa atmosférica no hero | Substantivos abstratos mono/caixa alta (`BRAND · MOTION · SPACE`) na borda do hero. | Borda vazia ou um fato concreto do produto. | Nunca como padrão. |
| E2 (A) | Indicador de scroll | "Role para explorar" ou chevron/mouse com `animate-bounce`. | Corte; a página já rola. | Nunca. |
| E3 (A) | Cursor piscando em texto estático | Caret `@keyframes blink` em manchete ou terminal falso. | Caret apenas em campos editáveis/terminais reais. | Input/terminal real. |
| E4 (A) | Pílula de versão/status no hero | `BETA`, `V0.6`, `EARLY ACCESS` no hero fora de um brief de lançamento. | Mova para a nav ou link de changelog. | Anúncio de lançamento datado. |
| E5 (A) | Chip irrelevante de hora/clima | Relógio ao vivo ou chip de cidade/temperatura sem relação com o produto. | Corte. | Produto de localização/viagem/clima. |
| E6 (B) | Fundo decorativo de grid/pontos | Papel milimetrado ou pontos `radial-gradient` sumindo com `mask-image` atrás de UI que não é canvas. | Superfície sólida, imagem real ou espaço em branco. | Ferramenta de medição/canvas com grid nítido. |
| E7 (B) | Números decorativos de seção | `01`, `02`, `03` em seções não sequenciais. | Numere apenas passos ordenados. | Passos sequenciais reais. |
| E8 (B) | Faixa de estatísticas sem fonte | 3+ números enormes (`99%`, `2.4M`, `150+`) com rótulos minúsculos abaixo do hero. | Uma métrica real atribuída com contexto, ou corte. | Métrica real atribuída. |
| E9 (B) | Spring/bounce em UI rotineira | `animate-bounce`, `easeOutBack`, `cubic-bezier` com overshoot (`y1`/`y2` <0 ou >1) em diálogos/menus/chips. | Acomodação ease-out limpa de uma vez; se merecido, aplique overshoot apenas ao container, nunca ao glifo de texto (**E49**). | Marca explicitamente lúdica (nunca em diálogos). |
| E10 (B) | Virada de tema no meio da página | Página clara cai de repente em faixa escura (ou vice-versa) sem motivo. | Escolha claro/escuro/sistema uma vez; faixa de contraste só para um CTA ou mídia real. | Única quebra deliberada de CTA/mídia. |
| E11 (C) | Tratamento duplo de borda | Borda de 1px **e** sombra larga no mesmo card; `border-t` + `border-b` em toda linha. | Escolha borda **ou** sombra; um único divisor entre linhas. | Junto com B2/B9. |
| E12 (C) | Raio extremo em card pequeno | Card pequeno com `rounded-3xl` espremendo o conteúdo. | Combine o raio ao papel; reserve raios enormes para pílulas/mídia. | Junto com B5. |
| E13 (C) | Texto cinza em superfície colorida | `text-gray-400` sobre painel saturado. | Tinta clara ou matiz da própria superfície atendendo ao contraste. | — |
| E14 (C) | Corpo justificado ou em caixa alta | `text-align: justify` ou `uppercase` em parágrafos. | Alinhado à esquerda em caixa de frase. | Apenas rótulos curtos. |

### Telas funcionais, dashboards e cards de produto (E15–E38)

| ID | Tell | Sinal / código | Por que entrega IA | Correção | Exceção |
|---|---|---|---|---|---|
| E15 (A) | Modal dentro de modal | `<Dialog>`/`<Modal>`/`role="dialog"` aninhado (`audit.py`). | Resolve cada subfluxo com outro diálogo em vez de estado inline. | Seletor inline, popover, expansão dentro do modal ou rota dedicada. | Confirmação irreversível de descarte dentro de um modal de edição (profundidade máx. 2). |
| E16 (A) | Layout shift por mídia sem espaço reservado | `<img>` sem `width`+`height`, `aspect-ratio` ou tamanho fixo (`audit.py`). | Espera o CSS refazer o layout após o carregamento, causando CLS. | Reserve a caixa via dimensões intrínsecas, `aspect-*` ou container fixo + `object-cover`. | Mídia abaixo da dobra de proporção desconhecida sem conteúdo interativo abaixo. |
| E17 (A) | Geometria de skeleton incompatível | `<Skeleton>` genérico de 3 barras/monolito trocando para tabela ou grid multicoluna (`audit.py`). | Cola placeholder genérico sem espelhar o layout real. | Espelhe colunas, linhas e alturas exatas do layout final. | Shell inicial de rota antes do tipo de visão ser conhecido. |
| E18 (A) | Copy de marketing em UI de app | Slogans ("Potencialize seu fluxo") dentro de dashboards, configurações ou estados vazios. | Reaproveita tom de landing page em telas autenticadas. | Nomeie a tela, o estado atual ou a próxima ação concreta. | Paywall explícito de upgrade ou boas-vindas únicas de onboarding. |
| E19 (B) | Excesso / onipresença de badges | Badge em ≥80% das linhas incluindo estados normais ("Ativo", "Pago") (`audit.py`), ou 3+ badges empilhados (status + tag + tipo + alerta) numa mesma linha. | Mapeia cada enum para um `<Badge>` colorido, quebrando Von Restorff. | Texto simples para estados padrão; mantenha no máximo o badge que muda uma decisão (exceções: vencido, erro, bloqueado). | Pipelines de comparação de status/monitores de CI usando tom neutro para o normal. |
| E20 (B) | Texto de ajuda redundante | Texto de ajuda repetindo o rótulo ("Digite seu endereço de e-mail"). | Preenche o slot `FormDescription` em todo campo por reflexo. | Corte, a menos que responda a uma restrição real não óbvia (formato, privacidade, permanência). | Regra genuinamente não óbvia. |
| E21 (B) | Cabeçalho decorativo acima de lista curta | Banner de boas-vindas + cards de KPI óbvios ("Total: 4") + barra de filtros acima de um punhado de itens. | Carimba template de dashboard SaaS em listas simples. | Comece direto com título, ação principal e itens; adicione filtros/KPIs só quando o volume pedir. | Dashboard analítico real ou lista pesquisável de alto volume. |
| E22 (B) | Alvo de clique minúsculo numa linha inteira | Só o chevron na borda direita ou link "Abrir" é clicável enquanto o corpo da linha não faz nada (Fitts). | Coloca `onClick`/`<Link>` apenas no ícone final. | Torne a linha inteira clicável (+ foco de teclado) com `stopPropagation` nas ações secundárias. | Linhas multiação de mesmo peso, células editáveis inline ou logs pesados de cópia. |
| E23 (B) | Layout inventado para fluxo padrão | Arranjo exótico para configurações, caixa de entrada, lista+detalhe, login ou checkout (Jakob). | Aplica novidade de Persuade em fluxos Operate. | Use o padrão familiar da categoria; invista o capricho em clareza, velocidade e estados. | O brief testa explicitamente um fluxo comprovadamente mais curto. |
| E24 (B) | Scrollbar padrão grossa deslocando o layout | Scrollbar nativa larga dentro de painéis/drawers causando salto horizontal ao alternar overflow. | Usa `overflow-y-auto` sem estilização nem gutter. | Scrollbar fina/discreta (`scrollbar-width: thin`) + `scrollbar-gutter: stable`. | Scroll principal da página onde o padrão do SO ou barra larga de a11y é esperado. |
| E25 (A) | Rótulo de botão vago | Botão diz apenas `OK`, `Submit`, `Confirm`, `Send`, `Yes`, `Continue`, `Click here` (`audit.py`). | Placeholder genérico ignorando o contexto da ação. | Nomeie verbo + objeto ("Salvar transação", "Excluir conta", "Adicionar ao carrinho"). | Aviso puramente de leitura ("Entendi") ou passo inequívoco logo abaixo de um título verbal. |
| E26 (B) | Tamanhos de fonte demais num componente | 5+ valores distintos de `font-size` dentro de um card/painel (`audit.py`). | Ajusta cada linha avulsamente em vez de usar uma escala enxuta. | Limite a ≤3 tamanhos por componente; use peso, cor e espaçamento para hierarquia. | Ficha técnica/recibo denso com níveis intencionais do DS. |
| E27 (B) | Símbolos / separadores ornamentais | `¶`, `§`, `✦`, `❖`, travessão `—` em rótulos curtos de UI, ou `a · b` / `a \| b` substituindo layout (`audit.py`). | Imita ornamento impresso em vez de espaçamento de layout. | Remova o ornamento; separe com layout/espaçamento e pontuação simples. | `§` jurídico ou prosa editorial longa. |
| E28 (B) | Controles misturados para a mesma decisão | Mesma escolha booleana renderizada como checkbox, switch, segmented toggle e radio na mesma tela. | Gera cada bloco de formulário de forma independente. | Escolha uma regra (ex.: switch = efeito imediato, checkbox = envio do formulário) e mantenha consistente. | A semântica realmente difere (imediato vs. salvo ao enviar). |
| E29 (B) | Um card por métrica | 4–6 cards com borda separados, cada um com um número de KPI relacionado. | Envolve toda métrica em `<Card>`. | Agrupe métricas relacionadas em um único container segmentado com divisores sutis. | Cada card navega/age de forma independente ou cobre domínios sem relação. |
| E30 (B) | Métrica vazia com valor zero | Card de KPI exibindo `0` ("Cancelados: 0") sem ação (`audit.py`). | Renderiza todo estado do enum para preencher uma linha de 4 colunas. | Oculte zeros sem ação ou rebaixe para detalhe secundário. | Zero é a meta monitorada de SLA/saúde ("Incidentes abertos: 0"). |
| E31 (B) | Número grande sem contexto | KPI cru (`42`) sem delta, período ou hierarquia entre rótulo e valor. | Joga `label`+`value` sem dados de comparação. | Valor grande em `tabular-nums`, rótulo discreto e delta/comparação ("+12% vs. 30d"). | Contagem absoluta autoexplicativa ("12 membros na equipe"). |
| E32 (B) | Cor semântica em tudo (ou em nada) | Cores arco-íris arbitrárias em cards/gráficos, ou cinza chapado escondendo estados reais. | Decora blocos com cores da paleta ou arranca todos os sinais de estado. | Base neutra + hierarquia por tamanho/peso; cor apenas onde significa algo (status, delta, série, CTA principal). | Gráfico de marca/categórico com legenda estável. |
| E33 (B) | Donut/pizza onde barra lê direto | Gráfico de rosca para 3–5 estados simples forçando saltos de olho para a legenda. | Ornamento reflexivo de "dashboard". | Barra horizontal segmentada ou números diretos com rótulos inline. | Única meta dominante de progresso parte-do-todo. |
| E34 (A) | Botões primários competindo | 2+ botões primários preenchidos lado a lado na mesma visão/card. | Usa a variante padrão de `<Button>` em toda ação. | Um CTA primário preenchido por visão/card; rebaixe ações secundárias para outline/ghost/link. | Escolha genuinamente simétrica sem recomendação. |
| E35 (B) | Foto de produto pequena demais | Imagem do produto encolhida dentro de padding largo `p-6` com margem morta. | Aplica padding de card de texto no card inteiro. | Foto full-bleed no topo com `aspect-ratio` reservado (**E16**); aplique padding só na área de texto. | Itens de catálogo recortados que precisam de respiro uniforme. |
| E36 (B) | Preço achatado/opaco | Preço final, preço antigo e desconto no mesmo peso/tamanho; sem economia explícita nem nota de imposto. | Despeja os campos do produto em uma linha plana. | Preço final grande primeiro, preço antigo menor e riscado, economia explícita, nota de imposto/incluso. | Item B2B apenas sob cotação ou sem desconto. |
| E37 (B) | Variantes escondidas em dropdown | `<select>` fechado para 2–5 opções óbvias (cor, tamanho, plano). | Trata toda variante como select genérico de formulário. | Exponha variantes curtas inline (amostras de cor/chips com estado selecionado acessível). | >6–8 opções que quebrariam o ritmo do card. |
| E38 (B) | Taxas/frete surpresa no checkout | Card esconde custo de frete, prazo de entrega ou taxas obrigatórias até o passo final. | Monta o card só com título, foto, preço e botão. | Mostre frete/taxas e estimativa de entrega direto no card/resumo. | Frete dependente de endereço: informe "Frete calculado no CEP" em vez de esconder. |

### Contraste de interface, navegação, locale, ícones e movimento (E39–E57)

| ID | Tell | Sinal / código | Por que entrega IA | Correção | Exceção |
|---|---|---|---|---|---|
| E39 (B) | Título de seção em caixa alta lavado | Título de seção (`h2`/`h3`) em `UPPERCASE` pequeno cinza-claro com baixo contraste (diferente de **A1**, que fica *acima* de um título). | Rebaixa títulos a rótulos desbotados, achatando a hierarquia. | Caixa de frase, tamanho/peso acima do corpo, contraste ≥4.5:1. | Cabeçalho de grupo em sidebar/tabela densa ainda com ≥4.5:1. |
| E40 (A) | Metadado pequeno cinza-claro sobre fundo texturizado/pontilhado | Texto suave de 11–13 px diretamente sobre grid de pontos, linhas ou ruído (agrava **E6**). | Combina dois padrões sem checar contraste sobre a textura. | Superfície sólida onde houver texto + contraste real ≥4.5:1. | Nunca com baixo contraste. |
| E41 (A) | Dois estados ativos de navegação competindo | Barra superior, sidebar ou abas exibindo dois itens ativos simultâneos com o mesmo peso (`aria-current="page"` duplicado). | Barras de navegação geradas separadamente sem estado ativo compartilhado. | Um estado ativo óbvio na nav principal; subnav claramente subordinada. | Rail pai + subaba claramente subordinada, nunca mesmo peso. |
| E42 (B) | Abas/menu horizontais cortados | `overflow-x-auto` cortando itens seco na borda do viewport sem fade lateral, seta ou próximo item espiando. | "Conserta" o mobile escondendo que há rolagem horizontal. | Deixe o próximo item espiar + fade sutil na borda (setas no desktop), ou agrupe/reduza itens. | Todos os itens cabem sem overflow. |
| E43 (B) | Formatação de locale inconsistente | Mistura de `.` e `,` em decimais; `-R$` num lugar e `- R$` em outro; formato de data estrangeiro em UI localizada. | Concatenação manual misturando padrões em inglês. | Único `Intl.NumberFormat`/`Intl.DateTimeFormat` para o locale do app + `tabular-nums`. | Logs técnicos, exportações ISO-8601 ou código. |
| E44 (A) | Ícone de ação minúsculo cinza-claro | Botão de ícone de 12–16 px com baixo contraste, sem rótulo/tooltip e alvo de toque <44 px. | Encolhe ações secundárias até sumirem. | Glifo ≥18 px em lista / ≥22 px em nav, alvo de toque ≥44 px, contraste real, `aria-label` + rótulo/tooltip. | Nunca sem alvo acessível e contraste. |
| E45 (A) | Switch desligado com cara de desabilitado | `aria-checked="false"` renderizado lavado como `disabled`, ou sem nome acessível. | Reusa `opacity-50` para o estado desligado. | Trilho/botão nítido para desligado (≥3:1); reserve opacidade reduzida para `disabled`; nome acessível obrigatório. | Nunca — desligado e desabilitado precisam sempre se distinguir. |
| E46 (B) | Ícones outline finos (Lucide) ou conjunto misturado | Ícones outline de traço fino como padrão, mistura de preenchido+outline na mesma tela, ou troca preenchido↔outline para estado ativo. | `lucide-react` é o import padrão de geração de código. | Ícones **preenchidos** de um único conjunto consistente; ativo = preenchido + cor, inativo = preenchido neutro (`craft-floor.md`). | O brief fixa explicitamente um sistema outline (registre a exceção; nunca misture). |
| E47 (B) | Transição linear em UI interativa | `transition: ... linear`, `transition-timing-function: linear`, `ease-linear` (`audit.py`). | Movimento de UI mecânico e sem vida. | Use acomodação ease-out (`cubic-bezier(0.22, 0.8, 0.2, 1)`) ou troca local (`cubic-bezier(0.4, 0, 0.2, 1)`) conforme `morph.md`. | Barra contínua de progresso/segurar-para-excluir, spinner ou shimmer em `@keyframes`. |
| E48 (B) | Duração de transição de UI fora da tabela | `transition-duration` / `transition` / `duration-*` > 800 ms ou 1–59 ms (`audit.py`). | Ou parece latência (>800 ms) ou salto instantâneo (<60 ms). | Use a tabela de `morph.md` (90–780 ms por papel; 250–450 ms no morph principal); corte tempo morto antes de acelerar. | `motion-reduce:duration-0`, `@keyframes` contínuos (shimmer 1.4–1.8 s, segurar 2 s). |
| E49 (B) | Overshoot aplicado a glifo de texto | `animate-bounce`, `easeOutBack`, `backOut` ou `cubic-bezier` com overshoot direto em tags de texto `h1`–`h6`, `p`, `span`, `label`, `strong`, `em` (`audit.py`). | Distorce/treme a tipografia e fica borrachudo. | Mantenha o texto nítido; se o overshoot for merecido, aplique apenas ao container. | Nunca em glifos de texto. |

| E50 (A) | Imagem sem alt | `<img>` sem atributo `alt` (`audit.py`). | Gera markup visual e esquece quem não vê a imagem. | `alt` descritivo se informativa; `alt=""` se decorativa. | Nunca sem o atributo. |
| E51 (A) | Campo sem label | `input`/`select`/`textarea` sem label associado, wrapping ou `aria-label`; placeholder como único rótulo (`audit.py`). | Placeholder some ao digitar e não é nome acessível. | `<label for>` visível + erro anunciado. | `hidden`/`submit`. |
| E52 (A) | Botão/link sem nome acessível | `button`/`a` só com ícone, sem texto, `aria-label` ou img com alt dentro (`audit.py`). | Leitor de tela anuncia só "botão". | Nome acessível que diz a ação. | Nunca. |
| E53 (B) | Página sem idioma | `<html>` sem `lang` (`audit.py`). | Leitor de tela pronuncia com a voz errada. | `lang="pt-BR"` (ou o idioma real). | Nunca. |
| E54 (B) | tabindex positivo | `tabindex="1"` ou maior (`audit.py`). | Quebra a ordem natural de foco. | Ordem do DOM; `tabindex="0"`/`-1` só quando preciso. | Nunca positivo. |
| E55 (B) | ARIA redundante ou perigoso | `role="button"` em `<button>`, landmarks repetidos, `aria-hidden` em focável (`audit.py`). | ARIA por enfeite, sem testar no leitor. | Semântica nativa primeiro; primeira regra do ARIA é não usar ARIA. | Widget sem equivalente nativo. |
| E56 (A) | Foco removido sem substituto | `outline: none`/`outline-none` sem `focus:` visível no arquivo (`audit.py`). | "Limpa" o visual apagando quem navega de teclado. | Anel de foco visível, contraste ≥3:1. | Substituto declarado no mesmo arquivo. |
| E57 (A) | Contraste abaixo do mínimo | `color` + `background` no mesmo bloco com razão <4.5:1 (texto) ou <3:1 (texto grande), calculado (`audit.py`). | Cinza lavado "elegante" que ninguém lê. | Escurecer/clarear até passar, com o número no relatório. | Decorativo sem informação. |

## Trocas que continuam sendo o mesmo padrão (evite)

| Saindo de | Não troque por | Por quê |
|---|---|---|
| Roxo do Tailwind | Bege + oliva + serifada | Padrão do `/frontend-design` (A4) |
| Inter | Playfair com itálico | A4 |
| Gradiente | Glassmorphism | A12 |
| Emoji | Ícone outline fino (Lucide) em quadrado colorido | B3 + E46 |
| Eyebrow em caixa alta | Eyebrow em serifada itálica | Continua A1 |
| Cards com sombra | Cards com faixa lateral | A5 |
| Hero centralizado | Hero dividido com mockup flutuante | B10 |
| "Transforme seu negócio" | "Clareza para decidir melhor" | Continua abstrato |

A saída real é sempre a mesma: voltar ao conteúdo real, ao material real e às referências escolhidas pelo usuário.
