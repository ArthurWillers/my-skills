# Piso de craft

Carregue isso depois que a direção estiver definida; construa sem anunciar. Um brief fixado ou um mundo visual assumido sobrescreve qualquer item daqui, exceto um ban. Quando o hook de design estiver ativo, aja sobre os achados mecânicos dele em vez de reauditar tudo. <!-- rule:skill-craft-floor -->

## Verificar

Cheque tudo isso em conjunto em cada olhada em lote no render (web: `scripts/design shot <page or url>`). Quando o app não puder rodar, comece pelos goldens de regressão visual ou fixtures de screenshot commitados; verifique alvo e atualidade em relação aos tokens, CSS, componentes ou assets atuais, resolva conflitos e compare capturas de tema/variante.

- **Contraste:** corpo/placeholder ≥4.5:1, texto grande ≥3:1. Em superfícies coloridas, tinja o texto secundário a partir daquela matiz ou do primeiro plano; nunca cinza. <!-- rule:skill-color-verify-contrast -->
- **Profundidade:** sombras carregam deslocamento e desfoque suave; halos coloridos com deslocamento zero são decoração. <!-- rule:skill-color-no-glow-halo -->
- **Espaçamento:** grupos apertados, separação generosa, mais espaço acima de um título do que abaixo dele. No mobile, use espaçamento menor que no desktop (`16px` lateral, `10–12px` entre cards, `12–16px` interno, `24–32px` entre seções; sem padding aninhado; respeite safe area e alvos ≥44px — detalhes em `reference/mobile-web.md`, `mobile-web-ios.md` e `mobile-web-android.md`). **Padrão do Arthur — padding simétrico e raios concêntricos:** em elementos com borda dentro de outro container com borda (ex.: botão `Copiar` no header de bloco de código, controles em barra/card/modal), o **padding vertical e horizontal deve ser igual** (mesma folga no topo, base, esquerda e direita) e os **cantos arredondados devem ser concêntricos** (`raio_interno = max(0, raio_externo - padding)`). Padding assimétrico só em exceção muito específica e justificada. Cheque os valores computados. <!-- rule:skill-layout-spacing-rhythm -->
- **Alinhamento óptico de rótulo:** rótulo acima de container arredondado (campo, cartão, bloco) entra um pouco para dentro — recuo ≈ raio do canto ÷ 3 (raio 4–12px → recuo de ~1–4px). Alinhar pela caixa sem recuo deixa o rótulo visualmente para fora conforme o canto arredonda. É ajuste de percepção: não compense com margem no container nem quebre a coluna dos demais elementos. <!-- rule:skill-layout-optical-label-inset -->
- **Tipografia:** medida do corpo entre 65-75ch, display no máximo 6rem, piso de tracking em -0.04em, títulos balanceados, degraus claros de escala/peso. Teste copy real em cada breakpoint e corrija overflow. <!-- rule:skill-typo-floor --> <!-- rule:skill-ban-text-overflow -->
- **Motion:** morph é o padrão para mudanças rastreadas de estado/layout (250–450 ms, `cubic-bezier(0.22, 0.8, 0.2, 1)` / `cubic-bezier(0.16, 1, 0.3, 1)`, veja `reference/morph.md`); o único freio é movimento sem função. Interrupção limpa a partir do estado atual, overshoot raro e apenas no suporte/container (nunca nos glifos do texto). Verifique assistindo sem som no tamanho final (`rest, contact, midpoint, settled, expanded, dismissed`) + `prefers-reduced-motion`. Vá além de transform/opacity quando ficar fluido. <!-- rule:skill-motion-floor --> <!-- rule:skill-motion-materials-palette --> <!-- rule:skill-motion-no-section-fade -->
- **Performance e fluidez:** interface nunca pode travar ou engasgar (feedback visual ≤100ms; respostas <400ms — Doherty). Prefira animar propriedades compostas (`transform`, `opacity`), evite `backdrop-filter`/sombras pesadas em listas roláveis, reserve dimensões de mídia (zero layout shift) e não bloqueie a main thread (use `reference/optimize.md` para gargalos). <!-- rule:skill-perf-fluidity -->
- **Mostrar o trabalho:** espera inevitável mostra etapas e resultado parcial enquanto processa, nunca spinner genérico parado. Progresso é de verdade — etapa que está acontecendo, item que já chegou — nunca teatro para fingir esforço ou segurar resultado pronto. <!-- rule:skill-ux-show-the-work -->
- **Progresso determinado:** quando dá para estimar, mostre quanto falta (percentual, itens restantes, tempo estimado) em vez de espera indeterminada. Estimativa honesta e atualizada; se a estimativa não for confiável, mostre o que já foi feito em vez de inventar prazo. <!-- rule:skill-ux-determinate-progress -->
- **Ícones (filled como padrão):** **filled** é o padrão (outline fino estilo Lucide é um tell a evitar, salvo se fixado pelo brief). Um único conjunto consistente em peso/grid; nunca misture filled e outline na mesma tela (exceção apenas se registrada). Referência de estilo (29/12/2026): **bulk** (forma preenchida pesada com detalhe interno em segunda cor/opacidade e cantos arredondados — estilo do Hugeicons usado *só* como inspiração visual; SVGs deles nunca entram, a licença Pro proíbe redistribuir), com **duotone rounded** como alternativa onde bulk pesar demais. Regra de tamanho: **bulk** brilha em navegação e botões; abaixo de ~18 px o detalhe interno fecha e vira mancha — em lista densa com ícone pequeno, **duotone** respira melhor. Origem: ícones desenhados próprios em SVG puro nesse estilo, não copiados de biblioteca paga. *(Plano registrado, não executar agora: pacote próprio MIT com os ícones do James em repo separado na org `james-suite`, instalável via Composer como componentes Blade, quando o conjunto existir de verdade.)* Glifo ≥18 px em listas, ≥22 px na navegação; aumente a área de toque para ≥44×44 px sem inflar o glifo. Diferencie ícones pela forma, não por cor mais gritante. Ações somente com ícone precisam de nome acessível + rótulo ou tooltip em listas densas. Ativo = filled + cor, inativo = filled neutro — nunca troque filled↔outline para indicar estado. <!-- rule:skill-icons-filled-default -->
- **Consequência ao vivo antes de confirmar:** toda tela que configura, filtra, concede ou limita mostra o efeito da escolha enquanto ela é feita, não depois de salvar — quantos registros casam com o filtro, a projeção do mês contra o limite, o volume estimado de avisos, quem mais é afetado ao conceder algo sensível. Botão final só habilita quando o estado é válido, e o motivo de estar desabilitado fica visível. Contador animado e grade de pontinhos (waffle) servem para ler proporção de relance; número exato continua do lado. <!-- rule:skill-ux-live-consequence-preview -->
- **Estados:** idle, focus, hover, pressed, changing, settled, cancelled, disabled, loading, error, empty (apenas os que a superfície usa), além de fechamento limpo de painel devolvendo o foco ao gatilho, conteúdo real, controles funcionando, layout responsivo e foco de teclado. <!-- rule:skill-floor-shipping -->
- **Superfícies do navegador:** estilize seleção de texto, caret, scrollbars, anéis de foco, offset de sublinhado e numerais tabulares a partir da paleta em vez de entregar padrões do navegador. <!-- rule:skill-craft-browser-surfaces -->
- **Copy:** a própria linguagem do produto; controles nomeiam sua ação; erros nomeiam o problema e a recuperação. Pergunte antes de substituir copy factual ou adicionar afirmações. <!-- rule:skill-copy-design-material -->
- **Cobertura:** cada requisito do brief presente e encontrável em segundos. <!-- rule:skill-floor-brief-coverage -->

## Recusar

Padrões de categoria, não bans (exceto onde marcado como ban): o brief pode conquistá-los; se não forem escolhidos, reescreva o elemento.

Estruturas de página:

- Grades de cards do mesmo tamanho com ícone+título+texto como estrutura de página; cards aninhados estão sempre errados. <!-- rule:skill-ban-identical-card-grids --> <!-- rule:skill-layout-cards-lazy -->
- Template de hero-metric: número grande, rótulo pequeno, métricas de apoio, cor de destaque. <!-- rule:skill-ban-hero-metric -->
- Kicker ou eyebrow acima de um título (ban: nenhum brief reconquista isso; apague o rótulo). <!-- rule:skill-ban-eyebrow-on-every-section -->
- Números de seção (01 / 02 / 03), a menos que a sequência carregue informação necessária. <!-- rule:skill-ban-numbered-section-markers -->
- Modais para tarefas que não precisam nem de interrupção nem de foco protegido. <!-- rule:skill-reflex-modal-by-reflex -->

Hábitos de superfície:

- Texto em gradiente (use peso ou tamanho). <!-- rule:skill-ban-gradient-text -->
- Vidro e blur como decoração em vez de um efeito específico. <!-- rule:skill-ban-glassmorphism-default -->
- Uma barra descendo por um lado de uma caixa arredondada (borda de um lado só, sombra interna ou pseudo-elemento), em qualquer cor ou estado. Use borda completa, tinta de fundo ou ícone/rótulo inicial. <!-- rule:skill-ban-side-stripe-borders -->
- Sombras com deslocamento seco (`box-shadow: 4px 4px 0`) fora de um mundo genuinamente neobrutalista. <!-- rule:skill-ban-hard-offset-shadow -->
- Sparklines, anéis de progresso e retângulos arredondados com sombra suave fingindo ser conteúdo. <!-- rule:skill-reflex-decorative-chrome -->
- Monospace como fantasia de "técnico" em vez de código, dados ou medição. <!-- rule:skill-reflex-mono-as-technical -->
- Fontes display de sistema (Impact, Arial Black, sans da plataforma) como voz display de um mundo próprio. Busque e auto-hospede uma fonte compatível (Google: `scripts/design font-fetch <Family>`); a fonte instalada mais próxima é uma falha. <!-- rule:skill-ban-system-display-face -->
- Glifos Unicode, emoji ou padrões de contorno fino no lugar de ícones. Use uma biblioteca real de ícones **filled** ou SVG filled autoral em um único peso e grid consistentes (veja Verificar → Ícones). <!-- rule:skill-ban-glyph-icons -->
- Máscaras geométricas (círculo, polígono, recorte radial-gradient) aproximando um contorno fotográfico orgânico; derive um alpha matte ou produza um asset recortado. <!-- rule:skill-ban-geometric-occlusion-mask -->
- Símbolos carregados como ornamento (ban): emblemas ligados a militarismo, supremacia ou movimentos de ódio (ex.: raios do Sol Nascente, bandeira de batalha Confederada, insígnias da era nazista ou variantes estilizadas); busque formas neutras em vez disso. Documentação factual permanece como está. <!-- rule:skill-loaded-symbols -->
- Tema claro ou escuro escolhido por categoria em vez da cena física de uso (quem, onde, luz ambiente). <!-- rule:skill-reflex-theme-by-habit -->

<codex>
- Tracking para em -0.04em (-0.02 a -0.03em costuma ler melhor). <!-- rule:skill-typo-codex-tracking-repeat -->
- Declare elevação uma única vez: borda ou sombra (sem borda de 1px sob uma sombra ampla e suave). Raios de card em 12-16px; pills para controles pequenos. <!-- rule:skill-codex-elevation-radius --> <!-- rule:skill-ban-codex-ghost-card --> <!-- rule:skill-ban-codex-over-round -->
- Ilustração real ou nenhuma. Sem cenas SVG estilo rabisco, classes `loose-sketch`/`doodle` ou granulação `feTurbulence`. Formas vetoriais geométricas nítidas, diagramas, traços animados e shaders continuam permitidos; ilustrações sombreadas, em perspectiva ou com figuras são imagens, não geometria. <!-- rule:skill-ban-codex-sketchy-svg -->
- Fundos são superfícies texturizadas apenas a partir do mundo do assunto; listras `repeating-linear-gradient` e grades de dois eixos precisam de uma tela, mapa, planta baixa ou instrumento de medição real por baixo. <!-- rule:skill-ban-codex-stripes --> <!-- rule:skill-ban-codex-grid-backgrounds -->
- Afirmações e configurações vêm da verdade fornecida; rotule valores ilustrativos com honestidade. Nomear um conceito e depois ironizá-lo não é uma afirmação. <!-- rule:skill-codex-material-honesty --> <!-- rule:skill-ban-codex-x-theater -->
</codex>

O piso segura a mecânica, não a direção. Com toda checagem no verde, gaste a página no mundo assumido; na dúvida entre refinado e comprometido, comprometa-se. <!-- rule:skill-floor-not-ceiling -->
