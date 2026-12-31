---
name: debug
description: Diagnosticar bug, teste falhando, regressão ou lentidão antes de corrigir. Usar quando algo está quebrado, intermitente, lento ou com causa não óbvia. Bug cabeludo escala pro cérebro maior com contexto montado.
---

# Debug

## Modo leve (padrão)
Bug com stack trace claro e padrão conhecido: reproduzir, corrigir a
causa, teste de regressão. Sem cerimônia.
Modo completo: causa desconhecida, intermitente, vários sistemas, ou
segunda tentativa de fix falhou.

## Regras
- Sem fix sem causa raiz. Patch em sintoma é fracasso disfarçado e
  cria o próximo bug.
- Primeiro o loop de retorno: um comando apertado que fica vermelho
  no sintoma exato e verde quando corrigir. Teste falhando, script
  HTTP, CLI com fixture, navegador headless. Sem loop, teoria é chute.
- Ler a mensagem de erro inteira antes de teorizar. Ela costuma dizer
  o quê, onde e às vezes por quê.
- Reproduzir sob demanda antes de mexer. Fix em bug não reproduzido é
  palpite. Intermitente: o objetivo é aumentar a taxa de reprodução,
  não reprodução perfeita.
- Checar o que mudou: diff recente, dependência, config, dado, relógio.
  Bug novo mora perto de mudança nova.
- Hipótese testável, uma por vez, mudança mínima pra testar. Se a
  hipótese cai, volta e forma outra; não empilha fix em cima de fix.
- Rastrear o fluxo do dado até onde ele nasce errado, não onde ele
  explode. Primeiro erro do stack costuma ser efeito, não causa.
- Bisect quando a regressão tem janela conhecida: metade do caminho
  por vez, com o loop decidindo.
- Três fixes falhados = parar e questionar a arquitetura, não tentar
  o quarto patch.
- Correção fecha com teste de regressão na costura certa, que falha
  no código velho e passa no novo. Sem costura testável, isso é o
  achado e se registra.
- Declarar a causa em uma frase: arquivo, função, motivo. Sem isso,
  não entendeu ainda.

## Modo completo
Além do leve: instrumentação temporária com log estruturado nos
limites entre componentes, comparação com caminho que funciona,
minimização do caso, post-mortem curto sem culpa quando houve impacto.

## Referências de técnica
Depuração sistemática: loop de retorno, causa raiz, bisect,
regressão. Texto reescrito.
