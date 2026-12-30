# Atribuição

Skill fundida de três fontes MIT, reescrita em pt-BR. Nenhum texto
longo foi copiado verbatim; estruturas, checklists e critérios foram
adaptados e enxutados pro contexto de site pessoal/blog.

## Fontes

- **AgriciDaniel/claude-seo** (MIT) — pack de 30 sub-skills.
  Veio daqui: técnico em 9 categorias, critérios de schema e tipos
  ativos/depreciados, GEO com fonte primária do Google, validação de
  sitemap, E-E-A-T com teste Quem/Como/Por quê, ideia de drift/baseline
  e de nota ponderada.
- **addyosmani/web-quality-skills**, skill `seo` (MIT).
  Veio daqui: o esqueleto de honestidade de evidência — medir antes de
  afirmar, não inventar peso de ranking, corrigir na fonte e rechecar,
  llms.txt experimental, title/meta como régua e não lei, controles de
  crawler de IA por produto, separação entre auditoria técnica e
  autoridade/conteúdo.
- **mykpono/ultimate-seo-geo** (MIT).
  Veio daqui: modos rápido × completo com roteamento enxuto, leitura
  de GEO/AEO como o mesmo SEO, crawl/indexação (orçamento de crawl só
  importa em site grande), toda descoberta vem com correção junto.

## Descartado, e por quê

- Local SEO, e-commerce, Shopify, backlinks, DataForSEO, PostHog,
  programmatic SEO, cluster de keywords, páginas de concorrente:
  site pessoal não é loja nem agência; viraram seção opcional marcada.
- 68 scripts e relatórios HTML/Excel/PDF do ultimate: excesso pra
  blog; ficou um scanner Python stdlib só.
- Estatísticas de mercado de IA (alcance, % de queries, correlações):
  envelhecem rápido e não mudam nenhuma correção prática aqui.
- Score sintético de autoridade/E-E-A-T como número preciso: virou
  julgamento qualitativo declarado.
- Dependência de ferramenta paga ou API com chave: o básico roda
  offline de conta, só com a rede do próprio site.
