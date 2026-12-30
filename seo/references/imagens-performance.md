# Imagens e performance

## Imagens
- `alt` descreve a imagem pra quem não vê; decorativa leva `alt=""`.
  Alt cheio de palavra-chave é spam e péssimo pra acessibilidade.
- Nome de arquivo descritivo, formato moderno (WebP/AVIF) com
  fallback quando precisar, dimensão declarada (`width`/`height`)
  pra página não pular.
- `loading="lazy"` abaixo da dobra; imagem principal carrega cedo.
- OG image própria por página importante, 1200×630, legível em
  miniatura.

## Performance e Core Web Vitals
- CWV de campo vem do Chrome UX Report / Search Console. Sem acesso
  a isso, você tem medição de laboratório (Lighthouse/PageSpeed) —
  declare qual é qual, nunca apresente lab como campo.
- O que costuma pesar em site pessoal: fonte sem `font-display`,
  imagem gigante, JS de enfeite, CSS bloqueante. Corrija a causa,
  não persiga ponto de score.
- LCP: elemento principal rápido (texto ou imagem otimizada).
  CLS: dimensão reservada pra imagem/embed/fonte. INP: pouco JS
  bloqueando toque e clique.
- Site estático bem feito já nasce rápido; se está lento, algo foi
  adicionado que não precisava.

## Ferramentas
PageSpeed Insights e Lighthouse pra laboratório; Search Console pra
campo e indexação. Sem conta, o scanner desta skill cobre o HTML;
performance medida fica declarada como pendente.
