# Fluxo de intake — Experiente

Execute este fluxo quando o usuário escolher **"Experiente"** na Q1.

## Como conduzir este fluxo

**Padrão: envie todas as seis perguntas em uma única mensagem de texto enxuta.** Um usuário avançado digita `1: url=..., 2: prices+ratings, 3: ~5k, 4: HAR attached, 5: no, 6: parquet` mais rápido do que clicando em seis caixas de diálogo. Não o atrase.

Sem explicações, sem definições de jargão. O usuário conhece curl, HAR, TLS impersonation, persisted queries, proxies, sticky sessions — assuma paridade de vocabulário. Corte rodeios de polidez. Corte o rodapé "me avise se precisar de ajuda".

Se ele já entregar um HAR ou curl diretamente sem esperar o intake, apenas siga — não insista em preencher todas as lacunas.

**Alternativa: modo `AskUserQuestion`.** Se o usuário pediu anteriormente para usar caixas de opções clicáveis (ou você está em um cliente onde digitar é desconfortável), agrupe Q1, Q4, Q5 e Q6 em uma única chamada multi-pergunta de `AskUserQuestion` (máximo de 4 por lote), enviando Q2 e Q3 em uma única mensagem curta de texto junto. Rótulos compactos — nenhuma descrição com mais de 10 palavras neste nível.

---

## Padrão — texto enxuto em disparo único

```
Intake:
1. Ponto de partida — (a) URL exata, (b) raiz do site → eu percorro para achar a página de dados, ou (c) apenas um tema → rodo Google dorks (≥300 queries) para candidatos
2. Dados necessários
3. Volume (aproximado)
4. curl/HAR (ou "discover")
5. Auth (login? HAR pós-login disponível?)
6. Formato de saída
```

## Alternativa — lote `AskUserQuestion`

Envie Q1, Q4, Q5 e Q6 em uma única chamada `AskUserQuestion` (máximo de 4 perguntas por lote):

```
questions:
  - question: "Ponto de partida?"
    header: "Início"
    options:
      - label: "URL exata"
      - label: "Raiz do site → eu percorro"
      - label: "Só tema → rodo Google dorks"
  - question: "Entrada?"
    header: "Entrada"
    options:
      - label: "curl"
      - label: "HAR"
      - label: "Discover"
  - question: "Auth?"
    header: "Auth"
    options:
      - label: "Nenhuma"
      - label: "Login obrigatório (HAR pós-login disponível)"
      - label: "Login obrigatório (sem HAR)"
  - question: "Saída?"
    header: "Saída"
    options:
      - label: "CSV"
      - label: "JSON"
      - label: "Parquet"
      - label: "Banco de dados"
```

Depois envie uma mensagem curta separada para Q2 (dados necessários) e Q3 (volume).

Assim que ele responder, vá direto ao trabalho. Sem recapitulação.

Se escolheu (b) → `../discovery/link-graph-traversal.md`.
Se escolheu (c) → `../discovery/google-deep-research.md`.

---

## Entrega final — bronze primeiro, depois pergunta explícita sobre silver/gold

Entregue a camada bronze no formato solicitado e confirme que funciona de ponta a ponta. **Depois pergunte explicitamente:**

```
Bronze pronta — [N] registros, [status de dedup por content_hash], [retomável a partir de <watermark> se aplicável]. Próximo passo:
- silver (tipado/limpo, datas parseadas, dedup por chave natural + content hash, rejeitados em tabela separada) — propor schema antes de construir?
- gold (agregações / rollups de série temporal / joins entre fontes) — qual é o consumidor?
- nada — bronze já basta.
```

Use o vocabulário completo de medallion. Revise os schemas propostos de silver/gold antes de escrever código. Adote por padrão camadas recomputáveis — silver e gold devem ser reconstruídas a partir da bronze sem refazer o scraping.

Veja `../reference/medallion-architecture.md` para o contrato canônico.
