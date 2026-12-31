---
name: deploy
description: "Publicar e operar serviço self-hosted (servidor próprio, container ou não): deploy reproduzível, backup com restore testado, rollback, health check, log e alerta. Usar ao subir, atualizar ou recuperar serviço."
---

# Deploy

## Modo leve (padrão)
Checklist desta página pra serviço pequeno. Completo quando: dado de
terceiro envolvido, migração junto, exposição pública nova, ou pedido.

## Regras
- Deploy reproduzível e reversível em minutos. Versão fixada por tag
  ou digest, nunca latest solto: atualização silenciosa é incidente
  esperando.
- Estado fora da camada gravável do container: volume ou bind mount
  nomeado, com dono e caminho conhecidos. Container descartável, dado não.
- Segredo fora de imagem, repo, log e relatório. .env não sincroniza
  pra host remoto; segredo entra por canal próprio.
- Superfície pública mínima: banco, cache, painel admin e porta
  interna não expõem. Só o proxy reverso fala com a rua, com TLS.
- Antes de subir: validar config efetiva sem vazar segredo, confirmar
  imagem disponível, backup do estado afetado, plano de rollback
  escrito. Sem rollback testado, não é produção.
- Rollback de container não desfaz migração incompatível: caminho de
  recuperação do dado se estabelece antes de aplicar a migração.
- Health check de verdade depois do deploy: rota pública responde,
  TLS ok, log sem erro novo, fluxo principal funciona. Container Up
  não é serviço saudável.
- Backup só existe se restore foi testado em alvo isolado. Nunca
  restaurar por cima do dado vivo como teste casual. Backup de banco é
  dump consistente, nunca cópia de volume com banco rodando.
- Limite de memória/CPU por serviço: um serviço faminto não pode
  derrubar o banco nem a máquina. OOM tem que matar o culpado.
- Atualização é ato deliberado com aviso, não automática silenciosa
  em serviço que importa. Versão nova entra, health confirma, versão
  anterior fica retida pra voltar.
- Log com rotação e retenção; alerta só do que exige ação, senão vira
  ruído ignorado. Serviço caído avisa por canal que chega.
- Apagar volume nunca é reflexo de limpeza: parar, recriar e
  apagar são três atos diferentes, o último pede confirmação.

## Modo completo
Além do leve: inventário do host (serviços, portas, volumes, dono),
plano de backup 3-2-1 com restore ensaiado, ensaio de rollback,
revisão de exposição (firewall, proxy, DNS), capacidade e crescimento
de disco, runbook de recuperação do zero.

## Referências de técnica
Prática de operação self-hosted: deploy reversível, backup com
restore ensaiado, superfície pública mínima. Texto reescrito.
