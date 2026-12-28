# API PX-Web (institutos de estatística)

PX-Web é o motor de consultas por trás de muitos institutos nacionais de estatística — Statistics Finland (StatFi), Statistics Sweden (SCB), Noruega (SSB), Dinamarca e outros. Os dados são organizados como uma **árvore navegável de tabelas**; cada tabela folha é consultada enviando um **POST com uma seleção de variáveis** e recebendo JSON-stat (ou CSV/px) de volta. Depois que você conhece o formato, é uma API limpa e documentada.

## Quando você vê isso

- O caminho da URL contém `/api/v1/<lang>/...` sob o domínio de um instituto de estatística.
- Um GET em um nó retorna uma **lista de subnós ou IDs de tabela**; um GET em uma tabela retorna seus **metadados de variáveis**.
- Os dados são obtidos via **POST** com um corpo `{"query": [...], "response": {"format": "json-stat2"}}`.

---

## Como funciona

1. **Navegue pela árvore** (GET) da raiz do banco até um ID de tabela.
2. **Faça GET na tabela** → metadados: a lista de `variables`, cada uma com `code`, `text`, `values` (códigos), `valueTexts` (rótulos).
3. **Envie POST com uma seleção** → os dados da fatia escolhida, no formato solicitado.

```python
import httpx

BASE = "https://statistics.example.com/api/v1/en"  # illustrative; use the observed API root
TABLE_PATH = "<table_path>"  # discover a leaf table by navigating the API tree

def px_table_meta(table_path: str) -> dict:
    r = httpx.get(f"{BASE}/{table_path}", timeout=60); r.raise_for_status()
    return r.json()          # {"title":..., "variables":[{"code","text","values","valueTexts"}, ...]}

def px_fetch(table_path: str, selection: dict[str, list[str]]) -> dict:
    """selection: {variable_code: [value_codes]}. Use ['*'] to select all values of a variable."""
    body = {
        "query": [
            {"code": code, "selection": {"filter": "item", "values": values}}
            for code, values in selection.items()
        ],
        "response": {"format": "json-stat2"},
    }
    r = httpx.post(f"{BASE}/{table_path}", json=body, timeout=120)
    r.raise_for_status()
    return r.json()

meta = px_table_meta(TABLE_PATH)
# Start with one value per dimension; choose the required codes from the metadata.
selection = {
    variable["code"]: variable["values"][:1]
    for variable in meta["variables"]
}
data = px_fetch(TABLE_PATH, selection)
```

## Parseando a resposta (JSON-stat2)

JSON-stat é um cubo denso: um array plano `value` indexado pelo produto cartesiano dos tamanhos das dimensões. Use `pyjstat` para explodi-lo em linhas tabulares (tidy):

```python
from pyjstat import pyjstat
df = pyjstat.from_json_stat(data)[0]     # → tidy DataFrame, one row per cell, labels resolved
```

---

## Pegadinhas

- **Limite de células por consulta.** O PX-Web rejeita requisições que excedam um limite de células (geralmente ~100k–1M de células). Se `['*'] × ['*'] × ['*']` for grande demais, **fatie por uma variável** (normalmente ano ou região) e faça um loop — acumule no bronze.
- **`filter: "item"`** seleciona códigos de valor explícitos; `"all"` seleciona tudo; `"top"`/`"agg"` existem para top-N e agregações. Comece com `"item"` + `["*"]` e restrinja se bater no limite.
- **Rate limits são reais** e modestos (ex.: ~30 requisições/10s em algumas instâncias). Adicione `time.sleep()` entre fatias; respeite qualquer limite documentado.
- **`json-stat2` vs `json-stat`** — peça a v2 (`json-stat2`); o `pyjstat` lê ambas, mas a v2 é mais limpa.
- **Códigos vs rótulos** — o cubo carrega códigos de dimensão; guarde tanto `values` quanto `valueTexts` dos metadados para a camada silver mapear códigos → rótulos legíveis.
- **Regra do bronze**: persista a resposta JSON-stat bruta por fatia. Exploda em linhas na camada silver.

---

## Relacionados

- `site-patterns/sdmx-jsonstat.md` — SDMX-JSON / JSON-stat da OCDE/Eurostat/ECB (formato irmão)
- `site-patterns/odata.md` — APIs estatísticas OData (ex.: CBS Holanda)
- `reference/libraries.md` — `pyjstat` para JSON-stat, `sdmx1` para SDMX
