---
name: dados
description: "Importar, limpar e deduplicar dado externo (CSV, OFX, planilha, JSON): perfil, staging, mapeamento, normalização, quarentena e relatório. Usar em importação geral ou por módulo, migração de dado e limpeza de base."
---

# Dados

## Modo leve (padrão)
Arquivo pequeno e conhecido: perfilar, mapear, importar com relatório.
Completo: arquivo grande, origem nova, dado financeiro, ou duplicata
com consequência.

## Regras
- Original intocado. Trabalha-se em cópia/staging; importação nunca
  escreve direto na tabela final sem passar por staging validado.
- Perfilar antes de importar: linhas, colunas, codificação, separador,
  formato de data e número, nulos, duplicatas, valores fora do padrão.
  Arquivo brasileiro: separador ponto e vírgula, decimal com vírgula,
  data dia/mês, codificação que mente. Detectar, não presumir.
- Mapeamento coluna-campo explícito e salvo pra reusar. Formato
  padrão do sistema importa direto; formato estrangeiro abre mapeamento
  com prévia e validação antes de confirmar.
- Normalizar pra comparar, preservar pra exibir: trim, caixa, acento,
  telefone, documento e valor ganham forma canônica de comparação sem
  destruir o original.
- Deduplicar em camadas: exato, semântico pós-normalização, fuzzy com
  limiar e revisão humana. Duplicata provável se sinaliza pra pessoa
  decidir, nunca se descarta em silêncio. Identificador forte igual
  (mesmo FITID, mesmo documento) é duplicata certa: pula e conta.
- Linha inválida vai pra quarentena com motivo, não some nem trava o
  lote inteiro. Relatório final: entrou, pulou, quarentena, por quê.
- Idempotente: importar o mesmo arquivo duas vezes dá o mesmo
  resultado. Assinatura de deduplicação estável por registro.
- Nunca modificar no lugar sem volta: coluna/tabela temporária,
  valida, troca. DELETE sem backup da seleção é proibido.
- Lote, não linha a linha. Transação por lote com ponto de retomada
  em arquivo grande.
- Dado pessoal e financeiro: mínimo necessário, nada em log, relatório
  com contagem e motivo, não com o dado.
- Conferência de fechamento: soma, contagem e período batem com a
  origem antes de declarar importado.

## Modo completo
Além do leve: regras de qualidade por campo com métrica, fuzzy com
amostra revisada, reconciliação com totais da origem, plano de
desfazer a importação inteira, mapeamento versionado.

## Referências de técnica
Prática de importação: staging, quarentena, idempotência,
reconciliação. Texto reescrito.
