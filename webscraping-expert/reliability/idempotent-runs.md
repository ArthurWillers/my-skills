# Execuções idempotentes / incrementais

Padrão para scrapers em produção: a **primeira** execução busca o histórico completo, e cada execução **subsequente** busca apenas registros novos. Isso é essencial quando:

- Um cron mensal dispara o crawler
- Falhas precisam ser recuperáveis sem buscar tudo de novo
- O alvo tem limites diários (orçamento de proxy, rate limit do alvo)
- Buscas de detalhe são caras (uma por registro)

## O padrão

Na inicialização, o crawler carrega o conjunto de IDs de registros já presentes no destino. Ele passa esse conjunto ao extrator. O extrator pula registros cujo ID está no conjunto — antes de qualquer busca cara.

```python
# At flow start
known: frozenset[str] = frozenset()
if params.skip_known:
    with Session(engine) as session:
        known = get_known_record_ids(session, source=SOURCE, ...)
    logger.info(f"Loaded {len(known)} known IDs — will skip")

records = crawl(
    from_year=2015,
    to_year=2026,
    proxy_url=settings.proxy_url,
    known_record_ids=known,
)
```

Dentro do crawler:

```python
def crawl(
    *, from_year: int, to_year: int, proxy_url: str | None,
    known_record_ids: frozenset[str] = frozenset(),
) -> Iterator[Record]:
    for page in iter_pages(...):
        for source_record_id, internal_id, row in parse_page(page):
            if source_record_id in known_record_ids:
                continue  # skip BEFORE the expensive detail fetch
            detail = fetch_detail(internal_id)  # only paid for new records
            yield Record(source_record_id=source_record_id, ..., **detail)
```

## Onde verificar o conjunto de conhecidos

**Pule o mais cedo possível** para maximizar a economia:

1. **Antes da busca de detalhe** (mais comum, maior economia)
2. **Antes da paginação** (quando a lista está ordenada do mais novo para o mais antigo e você já viu o ID conhecido mais recente, pode parar)
3. **Antes do upsert** (deduplicação de último recurso — o upsert no banco será no-op, mas você desperdiçou a requisição)

A maior economia vem do item 1. Um crawler N+1 típico custa 1 requisição de listagem por página + N requisições de detalhe por página. Pular registros conhecidos elimina todas as requisições de detalhe.

## Como obter o conjunto de conhecidos

A implementação depende do seu destino:

```python
# Postgres / SQLAlchemy
def get_known_record_ids(session: Session, *, source: str) -> frozenset[str]:
    stmt = select(BronzeRecord.source_record_id).where(BronzeRecord.source == source)
    return frozenset(session.execute(stmt).scalars().all())

# SQLite
def get_known_record_ids(conn: sqlite3.Connection, *, source: str) -> frozenset[str]:
    cur = conn.execute("SELECT id FROM records WHERE source = ?", (source,))
    return frozenset(row[0] for row in cur)

# JSON file
def get_known_record_ids(path: Path) -> frozenset[str]:
    if not path.exists():
        return frozenset()
    return frozenset(json.loads(path.read_text()))

# MongoDB
def get_known_record_ids(coll, *, source: str) -> frozenset[str]:
    return frozenset(doc["record_id"] for doc in coll.find({"source": source}, {"record_id": 1}))
```

O crawler não deve saber nada sobre o armazenamento — ele apenas recebe um `frozenset[str]`.

## Trade-offs

**Custo da primeira execução:** mais alto do que o normal. A primeira execução busca tudo porque `known_record_ids` está vazio. As execuções subsequentes são baratas.

**Memória:** um frozenset de 100k strings de 30 caracteres ocupa ~6 MB. Para 10M de registros, ~600 MB — nessa escala, troque por um Bloom filter ou uma consulta "desde o timestamp".

**Rebuscar quando registros mudam:** este padrão assume que o conteúdo de um registro não muda após a primeira ingestão. Se mudar (ex.: o preço ou status de um anúncio é atualizado depois), você precisa de um caminho adicional de atualização — normalmente uma "janela de atualização" periódica que rebusca os últimos N dias de registros independentemente de `known_record_ids`.

## A adição da "janela de atualização"

Para casos em que registros podem ser atualizados na origem após a primeira ingestão:

```python
def crawl(*, known_record_ids: frozenset[str], refresh_days: int = 30, ...):
    today = date.today()
    cutoff = today - timedelta(days=refresh_days)

    for source_record_id, internal_id, row in iter_records():
        created_at = parse_date(row.get("created_at"))
        # Always re-fetch recent records — they may have new info
        if created_at and created_at >= cutoff:
            yield fetch_full(internal_id)
            continue
        # Older records: only fetch if unknown
        if source_record_id in known_record_ids:
            continue
        yield fetch_full(internal_id)
```

Isso entrega:
- Registros novos: buscados (sempre)
- Registros recentes (últimos 30 dias): rebuscados em toda execução (captura atualizações)
- Registros antigos: buscados uma vez e pulados para sempre

## Não deduplicue com conjunto `seen` quando `known_record_ids` já cobre isso

Se você já tem `known_record_ids`, adicionar um conjunto `seen` separado dentro do crawler é redundante, a menos que a fonte realmente emita o mesmo registro duas vezes dentro de uma única execução.

```python
# Redundant when known_record_ids is used
seen: set[str] = set()
for rec in source:
    if rec.id in seen:  # ← redundant
        continue
    seen.add(rec.id)
    if rec.id in known_record_ids:
        continue
    yield rec
```

Remova `seen` a menos que você tenha evidência de duplicatas dentro da mesma execução.

## Combinado com checkpoints retomáveis

`known_record_ids` cobre "o que já foi feito historicamente". `checkpoint.json` cobre "onde estamos nesta execução". Use ambos em crawlers de produção:

- Queda no meio da execução → o checkpoint retoma o cursor de página/registro
- Reinício limpo → `known_record_ids` pula registros já concluídos
- Veja `resumable-extraction.md`

## Relacionados

- `resumable-extraction.md` — padrão de checkpoint para retomada no meio da execução
- `concurrency-curl-cffi.md` — quando pular registros conhecidos permite paralelizar o restante
