---
name: seo
description: SEO honesto para site pessoal, blog e projetos web. Modo simples (padrão) checa o essencial que muda indexação; modo completo faz auditoria funda com nota e plano. Use quando pedirem SEO, meta tags, sitemap, dados estruturados, ser achado no Google ou em busca de IA.
---

# SEO

SEO serve pra ser achado — pelo nome, pelo projeto, pelo assunto do
artigo. Não serve pra vender, não promete posição e nunca piora a
leitura pra agradar robô. Usabilidade e texto bom primeiro; o resto é
higiene técnica.

## Regras da casa

- **Evidência antes de opinião.** Meça (scanner, fonte, HTTP) antes de
  afirmar. Nunca invente ranking, volume de busca, Core Web Vitals de
  campo ou backlink que não mediu. O que não deu pra verificar, diga
  que não deu.
- **Sem promessa de ranking.** Nota de auditoria é heurística de
  checklist, não previsão de posição. Indexação se confirma no Search
  Console, não aqui.
- **Sem truque.** Nada de keyword stuffing, texto escondido, conteúdo
  gerado em massa, página porta, link comprado. Se a correção piora a
  experiência de quem lê, ela está errada.
- **llms.txt é experimental**, não padrão de nenhum buscador. Pode
  existir, não é fator de ranking nem de citação. Nunca priorize isso
  acima de HTML semântico, meta correta e conteúdo útil.
- **Comprimento de title/meta é régua, não lei.** ~50–60 caracteres de
  title e ~150–160 de description são proxy de lint; o Google trunca
  por largura e pode reescrever os dois. Corrija imprecisão e
  duplicação, não persiga número.
- Corrija **na fonte** (template/gerador), não na página gerada, e
  recheque com a mesma ferramenta depois.

## Os dois modos

### Modo simples (padrão)

Pra site pessoal, blog e página de projeto. Checagem rápida do que
realmente muda indexação e apresentação no resultado:

1. Rode o scanner na home e em 1–2 páginas internas:
   `python3 scripts/seo_scan.py <url> [<url>...]`
2. Confira, nesta ordem:
   - HTTPS, status 200, sem redirect desnecessário
   - `robots.txt` existe, não bloqueia o que importa, declara sitemap
   - `sitemap.xml` existe, lista só URL canônica indexável, `lastmod` real
   - title único e descritivo por página; meta description única
   - canonical autorreferente em toda página
   - sem `noindex` acidental em página importante
   - OG/Twitter completos (título, descrição, imagem, tipo)
   - JSON-LD básico: `Person` + `WebSite` na home, `BlogPosting` no
     artigo, `SoftwareSourceCode`/`CreativeWork` em projeto quando couber
   - um H1 descritivo, hierarquia de headings sem pulo
   - imagem com `alt` que descreve; link interno com texto descritivo
   - `lang` correto, viewport responsivo
   - RSS descoberto no `<head>`; llms.txt se já existir, só conferir
3. Entregue relatório curto: o que está quebrado primeiro, correção
   aplicada na fonte, rechecagem mostrando que fechou. Sem nota.

Detalhe de cada item: `references/tecnico.md` e `references/schema.md`.

### Modo completo

Quando pedirem auditoria funda, o site for grande, ou houver queda de
tráfego pra diagnosticar. Aí sim:

1. Scanner em amostra representativa (home, listagem, artigo, projeto,
   página institucional) + sitemap inteiro.
2. Técnico nas 9 categorias: rastreabilidade, indexabilidade,
   segurança/HTTPS, URL, mobile, performance/CWV, renderização,
   dados estruturados, descoberta (sitemap/IndexNow quando aplicável).
3. Conteúdo e E-E-A-T (`references/conteudo-eeat.md`): teste
   Quem/Como/Por quê, experiência de primeira mão, autoria visível.
4. Schema avançado (`references/schema.md`): tipos certos, propriedades
   obrigatórias, validação, nada de tipo pra caçar rich result.
5. GEO / busca de IA (`references/geo-busca-ia.md`): acesso dos
   crawlers de busca de IA, clareza de entidade, passagem citável.
6. Imagens e performance (`references/imagens-performance.md`).
7. Arquitetura de links: profundidade, órfãs, texto âncora, breadcrumb.
8. hreflang só se houver mais de um idioma de verdade.
9. Drift: compare com baseline anterior se existir; guarde o JSON do
   scanner como baseline da próxima.
10. Nota 0–100 ponderada e plano de ação priorizado por impacto ×
    esforço (`references/relatorio.md`). A nota é heurística declarada.
11. Local, e-commerce e backlinks: **só se o site for disso**, marcados
    como opcionais no relatório. Site pessoal não ganha seção de
    Google Meu Negócio nem de link building.

## Loop de trabalho

1. **Meça** — scanner + fonte + HTTP. Separe fato medido de julgamento.
2. **Priorize** — o que bloqueia indexação > o que quebra apresentação
   > o que é polimento.
3. **Corrija na fonte** — template, gerador, configuração. Um commit
   por correção quando o projeto usa git.
4. **Recheque** — mesma ferramenta, mesma URL. Mostre antes/depois.
5. **Declare o pendente** — o que só o buscador confirma (indexação,
   rich result, posição) fica como "aguardando validação do buscador".

## Contexto do Arthur

Site pessoal/blog estático e projetos Laravel/Livewire. O objetivo é
ser achado pelo nome e pelos projetos, com texto na voz dele, sem
oversell e sem dizer que está atrás de emprego. SEO aqui é higiene:
meta certa, sitemap certo, schema honesto, artigo bem estruturado.
Qualquer sugestão que soe agência de marketing está fora.
