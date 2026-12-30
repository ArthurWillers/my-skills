# Parsing

**Escopo:** transformar responses brutos em registros estruturados. HTML, JSON, PDF, XLSX, HAR. Tratamento de schema drift. Limites de paginação.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `structured-data.md` | **Verifique primeiro.** JSON-LD / microdata / RDFa / OpenGraph embutidos no markup da página — a extração mais barata e mais resistente a redesigns depois de uma API direta. `extruct` one-shot, mapa de tipos schema.org, `ItemList` como crawl frontier gratuita. |
| `document-extraction.md` | PDF (pdfplumber → camelot → fallback de OCR), XLSX (openpyxl streaming), CSV, tabelas HTML. Escada de download quando a coleta programática falha. |

**Nota:** limites de paginação de API e estratégias de fatiamento ficam em `../site-patterns/paginated-facet-search-api.md` — a seção "Bypassing the offset cap by facet-slicing" daquele padrão cobre esse assunto.
