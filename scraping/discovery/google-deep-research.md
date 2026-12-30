# Fluxo de deep-research no Google

Quando o usuário **não tem uma URL inicial** (ou tem apenas um tema vago), use os operadores de busca avançada do Google como uma ferramenta estruturada de descoberta para trazer à tona fontes candidatas antes de fazer scraping de qualquer coisa. Este arquivo é um fluxo de trabalho, não apenas uma cola rápida — siga a receita abaixo em ordem.

## Quando usar isto

- O usuário respondeu Q1 com "(c) Não tenho nenhuma URL — só sei que tipo de dados eu quero"
- O usuário tem uma URL inicial, mas você suspeita que os dados também existam em outros sites (ex.: espelhos de dados abertos, publicações de órgãos reguladores) que valham a pena mapear
- Você está auditando quantas fontes publicam um determinado conjunto de dados

Se o usuário já tem a URL exata dos dados, **pule este arquivo** — vá direto para `har-driven-workflow.md`.

## As quatro fases

```
Fase 1 — Levantamento de palavras-chave  (peça 2–10 sementes ao usuário)
Fase 2 — Expansão de palavras-chave      (você gera mais 10+)
Fase 3 — Matriz de consultas             (≥300 consultas a partir de ≥12 palavras-chave × ≥25 templates)
Fase 4 — Execução e triagem              (executar, deduplicar, pontuar, apresentar os melhores candidatos)
```

---

## Fase 1 — Levantamento de palavras-chave

Peça ao usuário **2–10 palavras-chave semente** que descrevam os dados que ele quer. Adapte o pedido ao nível de experiência dele (veja os arquivos em `../approach/` para o tom).

```
Me diga de 2 a 10 palavras-chave que descrevam os dados que você quer.

Busque uma mistura de:
- A coisa em si (ex.: "catálogo de produtos", "agenda de eventos", "vagas de emprego")
- Quem publica (ex.: "varejista", "marketplace", "organizador de eventos")
- Contexto geográfico (ex.: a cidade, região ou país relevante para sua busca)
- Um nome de campo que você espera ver (ex.: "código do produto", "data de publicação", "categoria")
- Um tipo de documento, se relevante (ex.: "catálogo", "exportação CSV", "feed JSON")

Mesmo 2 palavras-chave já bastam para começar — eu expando a lista.
```

Se o usuário fornecer menos de 2, insista com jeitinho e peça pelo menos mais uma. Se fornecer mais de 10, pegue as primeiras 10 — retornos decrescentes depois disso.

---

## Fase 2 — Expansão de palavras-chave

Gere **pelo menos 10 palavras-chave adicionais** a partir das sementes. Busque variedade, não apenas sinônimos. Puxe destes eixos de expansão:

| Eixo | Exemplo dada a semente do usuário: "anúncios de carros usados" |
|---|---|
| Sinônimos / variantes terminológicas | "veículos seminovos", "carros de segunda mão", "autos usados", "estoque de concessionária" |
| Nomes de donos / publicadores | "grupo de concessionárias", "marketplace", "site de classificados", "seminovos certificados da montadora" |
| Instâncias específicas (top-N fontes mais prováveis) | cite 5 marketplaces / grandes redes de concessionárias específicos no mercado-alvo |
| Nomes de campos/colunas visíveis nesse tipo de dado | "marca", "modelo", "ano", "quilometragem", "chassi/VIN", "preço" |
| Tipos de documento | "relatório anual", "dicionário de dados", "documentação de API", "catálogo de dados abertos" |
| Jargão do setor / nomes de plataforma | "consulta chassi/VIN", "versão", "odômetro", "feed de estoque" |
| Espaço negativo (o que excluir) — útil depois nas consultas | "-novo", "-aluguel", "-financiamento" — reduz ruído |
| Idioma local se o alvo não for em inglês | traduza as sementes para o(s) idioma(s) local(is) |

Mire em **12+ palavras-chave no total** após a expansão. Salve-as como uma lista.

---

## Fase 3 — Matriz de consultas

Produza **≥300 consultas distintas no Google** aplicando um conjunto de ~25 templates a cada uma das 12+ palavras-chave. A conta: 12 palavras-chave × 25 templates = 300; mais palavras-chave → mais consultas automaticamente.

### Cola rápida de operadores (referência)

| Operador | Efeito | Exemplo |
|---|---|---|
| `"..."` | Correspondência exata de frase | `"product code"` |
| `-term` | Excluir | `used cars -rental` |
| `OR` (maiúsculas) | União | `"used car" OR "pre-owned"` |
| `( )` | Agrupar | `(catalog OR inventory) site:example.com` |
| `site:` | Restringir a domínio ou TLD | `site:example.com` |
| `inurl:` | Termo deve aparecer na URL | `inurl:catalog` |
| `intitle:` | Termo deve aparecer em `<title>` | `intitle:"product catalog"` |
| `intext:` | Termo deve aparecer no corpo | `intext:"open data"` |
| `filetype:` | Restringir por extensão de arquivo | `filetype:pdf`, `filetype:xlsx`, `filetype:csv`, `filetype:json` |
| `*` | Curinga para uma palavra | `"catalog * 2024"` |
| `..` | Faixa numérica | `used car 2018..2024` |
| `cache:` | Cópia em cache do Google | `cache:example.com/page` |
| `related:` | Sites similares à URL fornecida | `related:example.com` |
| `AROUND(N)` | Dois termos a no máximo N palavras um do outro | `mileage AROUND(5) price` |

`+` foi descontinuado pelo Google (~2011) — use `"..."` para forçar inclusão em vez disso.

### Os 25 templates padrão de consulta

Para cada uma das 12+ palavras-chave `K`, gere consultas a partir destes templates. Onde duas palavras-chave aparecem em um template, itere sobre pares `(Ki, Kj)`.

| # | Template | O que traz à tona |
|---|---|---|
| 1 | `K` | Linha de base |
| 2 | `"K"` | Variante de frase exata |
| 3 | `K site:.gov` (ou TLD do país: `.gov.au`, `.gov.br`, `.gov.uk`) | Fontes governamentais |
| 4 | `K site:.edu` | Acadêmico / pesquisa |
| 5 | `K site:.org` | ONGs, sociedade civil |
| 6 | `K filetype:pdf` | Publicações em PDF |
| 7 | `K filetype:xlsx OR filetype:xls` | Dados em planilha |
| 8 | `K filetype:csv` | Dumps de dados tabulares |
| 9 | `K filetype:json OR filetype:xml` | Feeds legíveis por máquina |
| 10 | `K inurl:download OR inurl:data` | Páginas de download de dados |
| 11 | `K intitle:"register" OR intitle:"directory"` | Registros e diretórios |
| 12 | `K intitle:"index of"` | Listagens abertas de arquivos |
| 13 | `K "open data" OR "open access"` | Portais de dados abertos |
| 14 | `K "API" OR "endpoint"` | APIs documentadas |
| 15 | `K "data dictionary" OR "schema"` | Definições de campos |
| 16 | `K "annual report" OR "statistics"` | Publicações periódicas |
| 17 | `K cache:K` (use após encontrar um link desatualizado) | Recuperar páginas fora do ar |
| 18 | `Ki Kj` | Interseção de pares (principais pares por relevância) |
| 19 | `Ki Kj site:.gov` | Interseção de pares em governo |
| 20 | `Ki Kj filetype:pdf` | PDFs de pares |
| 21 | `Ki Kj filetype:xlsx OR filetype:csv` | Dados tabulares de pares |
| 22 | `K 2020..2025` | Faixa numérica de anos recentes |
| 23 | `K -K_noise` (com palavra-chave negativa da Fase 2) | Filtrado contra ruído |
| 24 | `K archive.org OR web.archive.org` | Wayback / versões arquivadas |
| 25 | `K "robots.txt"` ou `K "sitemap.xml"` | Vazamento de configuração de rastreamento |

Para os templates de pares (`Ki Kj`), escolha os ~10 pares mais informativos em vez de todo o conjunto C(12,2)=66 — foque em pares que combinam uma palavra-chave de "o quê" com uma palavra-chave de "quem" ou "onde".

**Checagem concreta de contagem:** 12 palavras-chave × 17 templates de palavra-chave única (#1-17) = 204 consultas de palavra-chave única. Mais ~10 pares × 4 templates de par (#18-21) = 40 consultas de par. Mais ~12 palavras-chave × 4 templates restantes (#22-25) = 48. Total = **292** — logo abaixo de 300; expanda a contagem de pares ou adicione mais palavras-chave para ultrapassar o limite.

---

## Fase 4 — Execução e triagem

### Executando as consultas

Três opções para rodar 300+ buscas no Google programaticamente:

1. **Ferramenta WebSearch (embutida no Claude Code; `search_web` no Antigravity)** — melhor quando disponível. Tem limite de taxa, mas é gratuita. Execute consultas em lotes de ~10, deduplice URLs entre os resultados e salve em um armazenamento estruturado.
2. **API de busca paga** — SerpAPI, Serper, endpoint de Google da ScraperAPI, ValueSERP, Zenserp. ~$1-5 por 1000 buscas. Necessária em escala de produção ou quando a cota do WebSearch se esgotar.
3. **Navegador headless no duckduckgo.com ou Bing** — quando o Google especificamente limita o IP por taxa. A interface HTML do DDG (`html.duckduckgo.com/html`) não exige autenticação e é tolerante. A API do Bing é paga, mas documentada.

**Nunca faça scraping de google.com diretamente com `requests` ou `httpx`** — o Google faz fingerprinting agressivo e você vai levar 429s em ~10 consultas. Use uma das três opções acima.

### Armazenando os resultados

Para cada consulta, salve:

```python
{
    "query": "used car inventory site:example.com filetype:csv",
    "template_id": 6,
    "keyword": "used car inventory",
    "result_rank": 1,
    "url": "https://example.com/inventory/export.csv",
    "title": "Used Vehicle Inventory — CSV Export",
    "snippet": "...",
    "ts": "2026-05-15T14:00:00Z",
}
```

JSONL funciona bem. Deduplice por `url` em todas as consultas — o mesmo site normalmente aparece sob múltiplas combinações de palavras-chave.

### Triagem e pontuação

Após a execução, pontue cada URL única com base nestes sinais:

| Sinal | Peso | Como detectar |
|---|---|---|
| Autoridade do domínio para o tema | alto | publicador oficial / fonte reconhecida para o tema; `.gov.<tld>` para dados públicos; resultado no topo em múltiplas consultas |
| Filetype compatível com o formato esperado dos dados | alto | `.csv` / `.xlsx` / `.json` se o usuário quer dados tabulares; `.pdf` se quer documentos |
| Caminho da URL semanticamente relacionado | médio | contém `data`, `download`, `export`, `inventory`, `listings`, `catalog`, `api` |
| Snippet contém palavras-chave da descrição de dados do usuário | médio | correspondência de substring em `snippet` |
| Múltiplas consultas trouxeram esta URL | médio | contagem de deduplicação — mesma URL aparecendo em muitas consultas → candidato forte |
| Hosts de portais de dados abertos | alto | caminho contém `/dataset/`, `/api/3/action/`, `/explore/`, host é data.gov.X |
| Sinais negativos | negativo forte | apenas filetype `.html`, página raiz sem caminho de dados, domínios de notícias/blogs, sites agregadores de scrapers |

Ordene as URLs por pontuação; apresente as **top 10–20 ao usuário** com descrições de uma linha. Deixe que ele escolha com quais prosseguir — não comece a fazer scraping de todas automaticamente.

---

## Saída para o usuário

Após a Fase 4, resuma para o usuário assim:

```
Executei 312 consultas no Google em 14 palavras-chave. Surgiram 89 URLs únicas.

Principais candidatos ordenados por relevância:

1. https://data.example.com/dataset/vehicle-inventory — portal de dados abertos / API, 17 conjuntos de dados compatíveis com as palavras-chave
2. https://marketplace.example.com/search — interface de busca com tabela + paginação
3. https://example.com/downloads/inventory-2024.xlsx — arquivo XLSX direto
[...]

Por qual destes devo começar? Ou devo abrir mais a rede (rodar mais consultas)?
```

Sempre ofereça abrir mais a rede — às vezes a fonte certa está no fundo da cauda longa.

---

## Pegadinhas

- **O Google personaliza resultados.** Duas execuções da mesma consulta a partir de IPs / sessões diferentes podem divergir. Se reprodutibilidade importar, registre o HTML bruto junto aos resultados processados, ou use uma API paga que retorne saída determinística.
- **Limites de taxa batem rápido no Google padrão.** Lotes na ferramenta WebSearch ajudam. Scraping direto = banido em dezenas de consultas.
- **País/região afeta enormemente os resultados.** A mesma consulta de um IP dos EUA retorna sites diferentes de um IP da Austrália. Fixe a região via parâmetros `gl=` / `cr=` da API quando possível.
- **`site:` não é exato.** `site:example.com` inclui todos os subdomínios — `data.example.com`, `shop.example.com`, etc. Às vezes é isso que você quer, às vezes não; verifique os domínios nos resultados.
- **Operadores podem ser empilhados, mas a ordem importa cognitivamente, não tecnicamente.** `site:.gov filetype:csv "inventory"` e `"inventory" filetype:csv site:.gov` retornam os mesmos resultados — o Google não se importa com a ordem.
- **`AROUND(N)` e `..` não são documentados, mas ainda funcionam** na maioria dos casos. Não dependa deles em produção; podem parar de funcionar silenciosamente.
- **Palavras-chave de cauda longa vencem as curtas** na descoberta. `"used car inventory export"` (4 palavras) geralmente encontra a página real de dados; `cars` (1 palavra) encontra notícias e páginas de venda de SaaS. Direcione a expansão de palavras-chave para frases de 2–4 palavras.

---

## Relacionados

- `link-graph-traversal.md` — depois de escolher um site candidato na triagem do Google, percorra seu grafo de links para encontrar a página real de dados
- `autonomous-discovery.md` — para uma única URL conhecida, o checklist de 5 minutos antes de envolver o usuário
- `har-driven-workflow.md` — para capturar como o site escolhido realmente serve os dados
