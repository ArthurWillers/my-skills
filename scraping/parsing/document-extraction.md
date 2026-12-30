# Extração de Documentos — PDF, XLSX, CSV, Word

## Princípio central

Sempre tente baixar programaticamente primeiro. Só peça para o usuário baixar manualmente como último recurso e, quando fizer isso, forneça os caminhos exatos das pastas e gere um plano de extração antes de ele baixar qualquer coisa.

---

## Escada de tentativas de download

```
1. Tente download direto por URL (requests)
   ↓ se 403/auth obrigatório

2. Tente com cookies de sessão do HAR/curl
   ↓ se a URL for dinâmica (assinada, gerada por JS)

3. Use Playwright para clicar no botão de Download e interceptar o request
   ↓ se a URL de download for genuinamente inextratível

4. Peça ao usuário para baixar manualmente → salve em raw/source/documents/
```

---

## Passo 1 — Download programático

```python
import requests
from pathlib import Path

def download_file(url: str, dest: Path, session: requests.Session | None = None) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    s = session or requests.Session()
    s.headers["User-Agent"] = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"

    with s.get(url, stream=True, timeout=120) as r:
        r.raise_for_status()
        ct = r.headers.get("content-type", "")

        # Detect file type from Content-Type if not known
        ext_map = {
            "application/pdf": ".pdf",
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": ".xlsx",
            "application/vnd.ms-excel": ".xls",
            "text/csv": ".csv",
            "application/zip": ".zip",
        }
        if dest.suffix == "" and ct in ext_map:
            dest = dest.with_suffix(ext_map[ct])

        with dest.open("wb") as f:
            for chunk in r.iter_content(1024 * 1024):
                f.write(chunk)

    print(f"Downloaded: {dest} ({dest.stat().st_size / 1024:.1f} KB)")
    return dest
```

---

## Passo 3 — Interceptação de download com Playwright

Quando a URL é gerada por JS ao clicar no botão:

```python
from playwright.sync_api import sync_playwright
from pathlib import Path

def download_via_playwright(page_url: str, download_trigger: str, dest_dir: Path) -> Path:
    """Click a download button and save the resulting file."""
    dest_dir.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(accept_downloads=True)
        page = ctx.new_page()
        page.goto(page_url, wait_until="networkidle")

        with page.expect_download() as dl_info:
            page.click(download_trigger)

        download = dl_info.value
        dest = dest_dir / download.suggested_filename
        download.save_as(str(dest))
        browser.close()

    print(f"Downloaded via browser: {dest}")
    return dest
```

---

## Passo 4 — Pedido de download manual

Se todas as tentativas programáticas falharem, peça ao usuário com os caminhos exatos:

```
Não consegui baixar este arquivo automaticamente (a URL é autenticada/dinâmica).

Por favor:
1. Acesse: {url}
2. Baixe o arquivo manualmente
3. Salve em: data/{source}/raw/source/documents/
4. Me avise o nome do arquivo quando terminar — eu construo o extrator

Diretório pronto: data/{source}/raw/source/documents/
```

Sempre execute `mkdir -p` no diretório antes de pedir.

---

## Geração do INDEX.md do documento

Depois que qualquer documento for colocado em `raw/source/documents/`, gere um arquivo de análise:

```python
import json
from pathlib import Path

def generate_document_index(doc_path: Path, source: str, notes: str = "") -> Path:
    """Generate a human-readable summary of what's in a document."""
    index_path = doc_path.parent / f"{doc_path.stem}_INDEX.md"

    # Quick content scan
    content_summary = scan_document(doc_path)

    lines = [
        f"# {doc_path.name}",
        "",
        f"**Source:** {source}  ",
        f"**File:** `{doc_path.name}`  ",
        f"**Size:** {doc_path.stat().st_size / 1024:.1f} KB  ",
        f"**Type:** {doc_path.suffix.upper()}  ",
        "",
        "## Content Summary",
        "",
        content_summary,
        "",
    ]

    if notes:
        lines += ["## Notes", "", notes, ""]

    lines += [
        "## Extraction Plan",
        "",
        "*(To be filled after document inspection)*",
        "",
        "| Field | Source (page/sheet/column) | Notes |",
        "|-------|---------------------------|-------|",
        "| | | |",
        "",
    ]

    index_path.write_text("\n".join(lines), encoding="utf-8")
    return index_path
```

---

## Extração de PDF

### Seleção de estratégia

```
Tipo de PDF             → Melhor ferramenta
─────────────────────────────────────────────────────────
Tabelas baseadas em texto → pdfplumber (primeira tentativa)
Tabelas complexas         → camelot (modo lattice ou stream)
Texto + tabelas mistos    → páginas com pdfplumber + tabelas com camelot
PDF escaneado / imagem    → pytesseract (OCR) ou ocrmypdf
Formulários               → pdfplumber (campos de formulário)
```

### pdfplumber (tabelas baseadas em texto)

```python
import pdfplumber

def extract_pdf_tables(pdf_path: str) -> list[list[list]]:
    all_tables = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            tables = page.extract_tables()
            all_tables.extend(tables)
    return all_tables

def extract_pdf_text(pdf_path: str) -> str:
    with pdfplumber.open(pdf_path) as pdf:
        return "\n\n".join(p.extract_text() or "" for p in pdf.pages)
```

### camelot (tabelas complexas/multicoluna)

```python
import camelot

# lattice: uses table lines (grid-like tables)
tables = camelot.read_pdf("report.pdf", pages="all", flavor="lattice")

# stream: uses whitespace (no visible grid)
tables = camelot.read_pdf("report.pdf", pages="all", flavor="stream")

for i, t in enumerate(tables):
    print(f"Table {i}: accuracy={t.parsing_report['accuracy']:.1f}%")
    print(t.df.head())
    t.to_csv(f"table_{i}.csv")
```

### PDFs escaneados (OCR)

```python
import pytesseract
from pdf2image import convert_from_path
from PIL import Image

def ocr_pdf(pdf_path: str, lang: str = "eng") -> str:
    images = convert_from_path(pdf_path, dpi=300)
    text = []
    for i, img in enumerate(images):
        page_text = pytesseract.image_to_string(img, lang=lang)
        text.append(f"--- PAGE {i+1} ---\n{page_text}")
    return "\n\n".join(text)

# For EU documents: also try "eng+fra+deu" for multilingual
```

---

## Extração de XLSX

### Padrão (arquivos pequenos)

```python
import openpyxl

def read_xlsx(path: str, sheet_name: str | None = None) -> list[dict]:
    wb = openpyxl.load_workbook(path, data_only=True)
    ws = wb[sheet_name] if sheet_name else wb.active
    rows = ws.iter_rows(values_only=True)
    header = [str(h or f"col_{i}") for i, h in enumerate(next(rows))]
    return [dict(zip(header, row)) for row in rows if any(v is not None for v in row)]
```

### Arquivos grandes (streaming, seguro em memória)

```python
def read_xlsx_streaming(path: str) -> list[dict]:
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    ws = wb.active
    rows = ws.iter_rows(values_only=True)
    header = [str(h or f"col_{i}") for i, h in enumerate(next(rows))]
    records = []
    for row in rows:
        if any(v is not None for v in row):
            records.append(dict(zip(header, row)))
    wb.close()
    return records
```

### Múltiplas abas

```python
def read_all_sheets(path: str) -> dict[str, list[dict]]:
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    result = {}
    for name in wb.sheetnames:
        ws = wb[name]
        rows = list(ws.iter_rows(values_only=True))
        if not rows:
            continue
        header = [str(h or f"col_{i}") for i, h in enumerate(rows[0])]
        result[name] = [dict(zip(header, r)) for r in rows[1:] if any(v is not None for v in r)]
    wb.close()
    return result
```

---

## Extração de CSV

```python
import csv

def read_csv(path: str, encoding: str = "utf-8-sig") -> list[dict]:
    with open(path, encoding=encoding) as f:
        reader = csv.DictReader(f)
        return list(reader)

# Try utf-8-sig first (handles BOM from Excel exports)
# Fallback: latin-1 for older EU government exports
```

---

## Estrutura de pastas de documentos

```
data/{source}/
└── raw/
    └── source/
        └── documents/
            ├── report_2024.pdf
            ├── report_2024_INDEX.md        ← análise gerada automaticamente
            ├── data_table.xlsx
            └── data_table_INDEX.md
```

O arquivo `_INDEX.md` contém:
- O que o documento contém (páginas, tabelas, principais dados encontrados)
- Plano de extração (quais páginas/abas/colunas extrair e para quais campos)
- Notas sobre qualidade dos dados, lacunas ou anomalias

Sempre gere esse arquivo antes de escrever o transformer.
