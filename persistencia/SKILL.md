---
name: persistencia
description: "Usar o banco a partir da aplicação: query, índice, transação, concorrência, migração segura, backfill. Usar ao escrever consulta, diagnosticar lentidão ou lock, e ao evoluir schema em produção. Modelagem fica na skill banco."
---

# Persistência — uso na aplicação

## Modo leve (padrão)
Checklist desta página. Completo: tabela grande, migração em
produção, lentidão sem causa óbvia.

## Query e índice
- Índice serve query real medida, não palpite. Plano de execução
  antes de criar; índice sem uso se apaga, ele custa toda escrita.
- Índice composto: igualdade primeiro, faixa por último; a coluna da
  esquerda manda. Função na coluna mata o índice, salvo índice de
  expressão. Curinga no começo de busca textual não usa índice comum.
- Índice parcial pra subconjunto quente; cobrindo quando a query só
  lê colunas dele. Seletividade baixa raramente paga.
- N+1 é bug: relação carregada em lote. Paginação por cursor em
  lista grande; deslocamento varre e descarta cada vez mais.
- Predicado de dono dentro da query, não filtrado depois em memória.
  Selecionar só as colunas usadas em caminho quente.

## Transação e concorrência
- Transação curta, sem chamada externa dentro. Lock em ordem
  consistente pra não dar deadlock.
- Isolamento padrão não impede tudo: atualização perdida e anomalia
  entre linhas pedem constraint, lock explícito ou nível mais forte
  no trecho certo. Invariante se garante no banco, não com leitura
  prévia de conferência.
- Operação repetível ganha chave de idempotência única: retry não
  duplica efeito. Efeito externo sai por caixa de saída gravada na
  mesma transação.
- Fila de trabalho no próprio banco quando volume é pequeno: menos
  peça móvel que broker dedicado.

## Migração
- Toda mudança é migração versionada; nunca na mão em produção, nunca
  editar migração aplicada. Uma por mudança lógica; schema e backfill
  separados.
- Código antigo continua funcionando após a migração: versões
  coexistem no mesmo schema durante a troca.
- Quebra vira expandir-e-contrair: adiciona o novo, escreve nos dois,
  backfill em lote, lê do novo, remove o velho em release futura.
- Coluna nova anulável ou com padrão constante; obrigatoriedade só
  depois do backfill com constraint validada. Índice criado sem
  travar escrita. Constraint grande validada em passo separado.
- Tempo limite curto esperando lock em toda migração: esperar
  enfileira todo mundo atrás. Falhar e tentar de novo vence travar.
- Backfill em lotes com pausa e retomada, idempotente. Testar
  sobe-desce-sobe em banco de verdade do mesmo motor.

## Modo completo
Além do leve: auditoria de índices e queries quentes com plano,
plano de migração com calendário e estimativa de lock, análise de
isolamento nos fluxos que mexem em invariante.

## Referências de técnica
Use The Index, Luke (Winand); Designing Data-Intensive Applications
(Kleppmann), cap. 3 e 7; documentação oficial do motor em uso.
Texto reescrito.
