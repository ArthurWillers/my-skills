# Referência

**Escopo:** Material de consulta rápida — bibliotecas, padrões prontos para copiar e colar, glossário, contratos válidos para toda a skill (arquitetura medalhão), anti-patterns, a disciplina de autocrítica e a especificação do relatório final em HTML. Sem narrativa; apenas consulte o que precisa.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `libraries.md` | Catálogo completo de bibliotecas — instalação, quando usar, exemplos. `curl_cffi`/`primp`/`rnet`, `playwright`/`patchright`/`camoufox`/`nodriver`, `scrapling`/`crawl4ai`/`firecrawl`, `beautifulsoup4`, `lxml`, `pdfplumber`, etc. |
| `ai-extraction.md` | Scraping adaptativo e orientado por LLM: `crawl4ai`, `firecrawl`, `scrapling`, `ScrapeGraphAI`, `browser-use`; o padrão faça-você-mesmo markdown→LLM→schema; quando NÃO usar IA. |
| `scrapling.md` | Guia aprofundado de Scrapling (~67k★): mapeamento das camadas de fetcher→escada de extração, seletores adaptativos, `solve_cloudflare`, HTTP/3, spider (pausa/retomada, multi-sessão), CLI, servidor MCP. |
| `common-patterns.md` | Trechos funcionais para copiar e colar para as necessidades mais comuns (configuração de sessão, fetch JSON paginado, parse de tabelas, fontes de fallback/mirror, fallback por fixture). |
| `medallion-architecture.md` | Contrato bronze-first de entrega. Define bronze / silver / gold, quando silver/gold são opt-in conforme o nível do usuário e o schema mínimo de bronze. |
| `anti-patterns.md` | "O que NÃO fazer" — pares de código ruim/bom cobrindo processo, escolha de stack, pegadinhas de site-patterns, validação e higiene. |
| `self-critique.md` | Checklist de cinco categorias (Lacunas / Não validado / Premissas / Desatualização / Recomendações) para rodar antes de declarar concluído. Calibrado por nível de usuário. |
| `recon-report.md` | Especificação do entregável final em HTML — relatório monocromático neutro que o agente gera ao final de todo scrape. Estrutura de seções, regras de estilo e boilerplate completo. |
