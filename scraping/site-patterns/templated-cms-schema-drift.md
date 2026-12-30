# CMS baseado em template — schema drift entre implantações

Um padrão que pega todo mundo na primeira vez: um fornecedor vende um produto de CMS / portal para muitos clientes. Cada cliente implanta o mesmo template, mas **nomes de campos, cabeçalhos de coluna e chaves JSON sofrem drift entre instalações**. O mapeamento que você escreveu para o cliente A vai perder silenciosamente dados do cliente B.

## Quando você vê isso

- Múltiplos sites usam o que é obviamente o mesmo template (mesmo layout, mesmos controles de UI, mesmos bundles JS)
- Marca do fornecedor presente (rodapé "Powered by X", namespace JS, padrões de URL)
- Você fica tentado a escrever um único mapeamento de schema hardcoded ("a coluna de data sempre se chama 'Created At'")

Infratores comuns:
- Instalações WordPress com o mesmo plugin (nomes de campos personalizados variam)
- Orgs Salesforce compartilhando um pacote gerenciado (traduções de rótulos variam)
- Instâncias ServiceNow em diferentes empresas
- Catálogos de produtos implantados em várias lojas
- Plataformas bancárias (Temenos, Finastra) implantadas em vários bancos

## Como dá errado

Em um exemplo ilustrativo de catálogo, a implantação A rotula um campo como `"Created At"`. A implantação B usa `"Created at"` (`a` minúsculo), `"Creation Date"` ou omite o campo. Fixar um único rótulo no código torna o mapeamento frágil.

Seu código:
```python
created_at = payload["Created At"]  # KeyError on deployment B
```

…produz silenciosamente valores nulos para uma porcentagem desconhecida de registros, e você só descobre semanas depois quando alguém pergunta por que um dashboard está errado.

## Mitigação — nunca assuma, sempre valide

**Regra 1:** Ao configurar uma nova implantação, valide contra dados reais antes de mapear:

```sql
-- Check what keys actually appear in raw payloads
SELECT k, COUNT(*) FILTER (WHERE coalesce(payload->>k, '') <> '') AS non_empty
FROM raw_records, jsonb_object_keys(payload) k
WHERE source = :deployment_name
  AND lower(k) ~ '(created|creation|date)'
GROUP BY k ORDER BY non_empty DESC;
```

Essa única consulta, executada em ~50 registros, mostra qual chave realmente guarda os dados.

**Regra 2:** Armazene o mapeamento por implantação em configuração, não em código:

```python
# config.py — one entry per deployment
FIELD_MAPPING_PER_DEPLOYMENT: dict[str, dict[str, list[str]]] = {
    "deployment_a": {"created_at": ["Created At"]},
    "deployment_b": {"created_at": ["Created at"]},
    "deployment_c": {"created_at": ["Creation Date"]},
    "deployment_d": {"created_at": ["Date"]},  # contextually disambiguated upstream
}
```

Assim o crawler permanece genérico e a configuração é o único lugar que muda por implantação.

**Regra 3:** Normalize no parser, não no consumidor. Se a implantação D usa `Date` mas o nome canônico é `Created At`, renomeie no momento da extração:

```python
def _normalize_created_at(payload: dict, deployment_key: str) -> dict:
    raw_keys = FIELD_MAPPING_PER_DEPLOYMENT[deployment_key]["created_at"]
    for key in raw_keys:
        if payload.get(key):
            payload["Created At"] = payload[key]  # canonical name
            break
    return payload
```

O código downstream só conhece `Created At`. Adicionar uma implantação com `Creation Timestamp` vira uma edição de uma linha na configuração.

## Quando o campo está genuinamente ausente

Às vezes uma implantação legitimamente não expõe o campo. Deixe isso explícito:

```python
FIELD_MAPPING_PER_DEPLOYMENT = {
    ...
    "deployment_e": {"created_at": None},  # this deployment doesn't have it
}
```

Assim os dashboards conseguem distinguir "0% porque o campo não é exposto" de "0% porque nosso mapeamento está errado" — uma diferença crítica na depuração.

## Sensibilidade a maiúsculas/minúsculas é o bug mais comum

Entre todos os tipos de drift, a capitalização ASCII é de longe a mais comum: `Order Date` vs `Order date`, `Total Cost` vs `Total cost`, `Item Number` vs `Item number`. Muitas conversões de DOM para texto removem exatamente um espaço ou mudam exatamente uma letra.

Ao depurar um problema do tipo "este campo está vazio apenas nesta implantação", **sempre** imprima a chave exata incluindo maiúsculas/minúsculas antes de assumir que é um problema de qualidade dos dados.

## Consulta de descoberta de campos (execute para qualquer nova implantação)

```sql
-- All payload keys observed in this deployment, sorted by occurrence
SELECT k, COUNT(*) AS n
FROM raw_records, jsonb_object_keys(payload) k
WHERE source = :deployment
GROUP BY k ORDER BY n DESC LIMIT 50;
```

Execute isso imediatamente após o primeiro lote chegar. Essa lista é a sua fonte da verdade — não confie na intuição vinda de outra implantação.

## Relacionados

- `../discovery/devtools-workflow.md` — como inspecionar uma nova implantação de forma limpa
- `../parsing/document-extraction.md` — estratégias para extrair dados de templates com drift
