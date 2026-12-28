# Arquitetura medallion — bronze primeiro, silver por adesão

O contrato de saída padrão da skill. Todo scrape cai primeiro em uma camada **bronze** (bruta). Limpeza, tipagem, deduplicação e visões analíticas (silver / gold) são etapas seguintes explícitas, nunca passos silenciosos.

## O que significam as três camadas

| Camada | Conteúdo | Schema | Mutabilidade |
|---|---|---|---|
| **Bronze** (também chamada de bruta / raw) | Tudo o que a fonte retornou, persistido exatamente como veio — payload JSON completo, resposta HTML completa, linha CSV completa, blob PDF. Mais metadados mínimos de captura. | Uma linha por registro da fonte (ou um arquivo por página). Coluna JSON ampla / coluna blob para o payload. | Somente append (append-only); nunca editada in-place. |
| **Silver** (também chamada de limpa / tipada) | Os dados de bronze, normalizados: datas parseadas, strings sem espaços extras, tipos convertidos, duplicatas mescladas, tabela opcional de rejeições para linhas malformadas. | Schema tipado e restrito desenhado para os dados, uma linha por registro lógico. | Recalculada a partir de bronze; pode ser reconstruída do zero. |
| **Gold** (também chamada de analítica / serving) | Agregações, joins entre fontes, métricas derivadas, rollups de séries temporais, relatórios. | O que o consumidor precisar — tabelas fato/dimensão, materialized views, features desnormalizadas. | Recalculada a partir de silver. |

As camadas formam um pipeline unidirecional: **bronze → silver → gold**. Cada camada downstream pode ser reconstruída a partir da camada anterior sem refazer o scraping.

## Por que bronze primeiro importa

1. **Durabilidade como fonte da verdade.** O site que você está fazendo scraping hoje pode mudar amanhã — campos renomeados, layout reorganizado, fornecedor trocado. Bronze preserva o payload original para que você possa recalcular novos schemas silver depois sem precisar fazer scraping novamente.
2. **Histórico de alterações.** Calcular o hash de cada linha bronze pelo conteúdo permite detectar quando um registro mudou (preço atualizado, disponibilidade alterada) — impossível se você guardasse apenas a versão limpa.
3. **Falhas honestas.** Um bug no parser da camada silver não destrói dados; você corrige o parser e reexecuta silver a partir de bronze. Sem bronze, bugs de parser viram perda silenciosa de dados.
4. **Incrementalidade barata.** Bronze faz upsert por chave natural + hash de conteúdo. Silver é reconstruída a partir dos deltas, não do conjunto inteiro.

## Schema mínimo de bronze

Para qualquer novo scrape, a tabela bronze deve ter pelo menos:

```
source            text       -- which scraper/source produced this row
source_record_id  text       -- the source's own ID for this record
fetched_at        timestamptz -- when we captured it
content_hash      text       -- sha256 of the canonical-JSON payload
payload           jsonb      -- the full raw response
```

Chave natural: `(source, source_record_id, content_hash)` — o mesmo registro coletado duas vezes sem alterações é deduplicado; alterações geram uma nova linha (histórico de alterações).

Para scrapes de páginas HTML, persista também o HTML original em `payload` — reparsear o mesmo HTML com um extrator corrigido é mais barato do que buscar a página novamente.

## Quando propor silver ao usuário

**Padrão: não proponha.** Bronze é o contrato. Silver é trabalho extra que o usuário precisa escolher explicitamente.

| Nível do usuário | Política de oferta de silver |
|---|---|
| Iniciante em scraping | **Nunca pergunte.** Entregue bronze no formato escolhido (CSV / JSON / Excel / banco de dados) e pare. Ele vai avisar se quiser algo além. |
| Alguma experiência | **Ofereça uma vez, em uma linha**, depois que bronze for entregue e confirmado: *"Quer que eu limpe e tipe isso — parsear datas, deduplicar, remover linhas vazias?"* Se ele disser não, pare. |
| Experiente | **Pergunte explicitamente** depois que bronze for confirmado: *"Bronze entregue. Quer silver (tipado/limpo) por cima? Ou gold (agregações, joins, métricas derivadas)?"* Revise o schema silver proposto antes de construir. |

**Nunca transforme silenciosamente.** Se o usuário disser "me dê a lista de produtos em CSV", o CSV é bronze: todas as colunas que a fonte expôs, datas como strings, status com o valor bruto, sem campos derivados. Silver é opt-in.

**Nunca proponha silver durante o intake inicial.** Faça bronze funcionar de ponta a ponta primeiro. Só depois de o usuário confirmar que bronze atende à necessidade dele é que silver vira assunto.

## Por que não perguntamos sobre silver ao usuário iniciante

Quem faz scraping pela primeira vez pensa em uma única saída: a planilha no final. Perguntar "você gostaria de uma camada silver normalizada?" força a pessoa a avaliar um conceito que ela não domina. O comportamento certo é: construa bronze, entregue a planilha, deixe-a ver que funciona e deixe que peça o próximo passo. Se ela nunca pedir, bronze era o escopo certo.

## Como fica o "formato bronze" conforme a escolha de saída

| Saída que o usuário pediu | Forma bronze |
|---|---|
| CSV | Uma linha por registro da fonte, colunas = tudo o que a fonte expõe (sem renomear), datas como strings. Adicione as colunas `fetched_at` e `source_url`. |
| Excel (.xlsx) | Igual ao CSV. Uma aba por fonte ou por tipo de página. |
| JSON | Array de objetos; um objeto por registro da fonte, chaves = as próprias chaves da fonte. Adicione um envelope de nível superior `meta: {fetched_at, source_url, source}`. |
| Banco de dados | Uma tabela por fonte. Schema = o schema mínimo de bronze acima. Índice em `(source_record_id, content_hash)` para upsert. |

## Blob-bronze: bytes brutos em object storage + manifest sidecar

O schema mínimo de bronze acima serve bem para fontes **em formato de linhas** (registros no Postgres). Para fontes de **arquivo/documento/dump de API** — downloads de XLSX/ZIP/PDF/NetCDF, ou uma resposta de API que você quer preservar byte a byte — o padrão durável é **bytes brutos em object storage (S3/GCS) com um manifest sidecar em JSON**, e não uma linha de banco de dados. Persista a resposta *exatamente como recebida* (sem decodificar, sem remodelar) para que silver possa ser reconstruída a partir dos bytes originais para sempre.

**Layout — snapshot datado + ponteiro `latest`, cada um com um sidecar `.meta.json`:**

```
s3://<bucket>/<domain>/<slug>/raw/2026-07-02T14-03-01Z.xlsx        # immutable dated snapshot
s3://<bucket>/<domain>/<slug>/raw/2026-07-02T14-03-01Z.meta.json   # its manifest
s3://<bucket>/<domain>/<slug>/raw/latest.xlsx                      # pointer to newest
s3://<bucket>/<domain>/<slug>/raw/latest.meta.json
```

Para execuções com vários arquivos (ex.: uma resposta por área × ano), grave uma **pasta de execução** com um manifest no nível da execução listando cada arquivo + seu tamanho + hash:

```
raw/2026-07-02T14-03-01Z/<area>-<year>.json   (many)
raw/2026-07-02T14-03-01Z.meta.json            # {files:[{name, bytes, sha256}], stats:{...}}
```

**Manifest sidecar** — a trilha de auditoria que torna bronze confiável:

```json
{
  "source": "entsoe_spot", "upstream_url": "https://...",
  "fetched_at": "2026-07-02T14-03-01Z", "sha256": "…", "bytes": 184320,
  "content_type": "application/vnd.ms-excel",
  "run_id": "<orchestrator-run-id>",           // ties the artifact back to the flow run
  "schema": "entso_tyndp_v2024", "coverage": {"countries": ["DE","FR"], "years": [2024]},
  "stats": {"rows": null, "note": "parsing deferred to silver"}
}
```

**Idempotência endereçada por conteúdo.** Calcule o hash dos bytes brutos; se o hash coincidir com o último snapshot, a fonte não mudou — pule a gravação (ou grave apenas um ponteiro, não uma duplicata). Chaves endereçadas por conteúdo (`…/<stem>.<sha256[:16]>.<ext>`) nunca são sobrescritas, então reexecuções são seguras e o histórico fica preservado de graça.

**Emita também uma linha de metadados bronze** (um registro leve no banco, uma linha por execução de extração) junto com a gravação no S3 — isso torna as execuções consultáveis ("o que coletamos, quando, qual o tamanho, mudou?") sem precisar listar o bucket. Isso espelha o contrato medallion: os *bytes* são bronze; parseá-los em linhas tipadas é silver.

## Relacionados

- `../site-patterns/templated-cms-schema-drift.md` — o problema de renomeação silenciosa contra o qual bronze protege
- `../site-patterns/odata.md`, `../site-patterns/pxweb.md`, `../site-patterns/sdmx-jsonstat.md` — APIs estatísticas cujos joins código→rótulo pertencem à camada silver, não à coleta bruta
- `../reliability/` — sincronização incremental, watermarks, extração reiniciável; todos assumem bronze como camada de persistência
- `../reliability/idempotent-runs.md` — mecânica de pular antes de buscar baseada em hash de conteúdo
- `common-patterns.md` — convenções mais amplas da skill (fallback de fixtures, fontes espelho)
