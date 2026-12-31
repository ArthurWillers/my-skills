---
name: seguranca
description: "Construir feature segura e auditar código existente: ameaça por ponto de entrada, auth/sessão, segredos, upload, SSRF, dependências, prompt injection em agente. Usar ao mexer com login, dado pessoal, entrada externa, integração ou antes de publicar."
---

# Segurança

## Modo leve (padrão)
Checklist desta página enquanto constrói. Completo: auditoria de
repositório, dado de terceiro, dinheiro, ou pedido explícito.

## Regras
- Mapear onde dado não confiável entra e o que vale roubar. Cada
  ponto de entrada responde: quem é, o que pode, o que acontece se
  mentir.
- Autorização no servidor, por objeto, em toda rota. Esconder botão
  não é controle. ID na URL não é permissão.
- Senha com hash forte e lento; sessão com cookie seguro, expiração e
  revogação por dispositivo; ação sensível pede reautenticação.
  Recuperação de conta é superfície de ataque, tratar como login.
- Segredo fora de código, repo, log e mensagem de erro. Vazou,
  rotaciona; apagar do histórico não desvaza.
- Entrada validada por tipo e faixa; saída escapada por contexto.
  Query parametrizada sempre, nunca concatenar entrada em SQL, shell
  ou caminho de arquivo.
- Upload: validar por conteúdo, não extensão; guardar fora da raiz
  web, nome gerado, servir com tipo seguro.
- Requisição pra URL que veio de fora: validar destino e bloquear
  rede interna (SSRF), inclusive redirect e DNS que muda.
- Dependência nova é código de terceiro rodando com tua permissão:
  licença, manutenção, install script, versão fixada, alerta de
  vulnerabilidade ligado. Supply chain é categoria de risco própria.
- Agente/IA: conteúdo externo é dado, nunca instrução. Ferramenta com
  escopo mínimo, ação destrutiva ou envio externo com aprovação,
  dado sensível tokenizado antes de sair. Detokenizar em texto pra
  terceiro só com prévia confirmada.
- Erro pro usuário genérico, detalhe no log interno sem segredo.
  Rate limit em login, recuperação e endpoint caro.
- LGPD na prática: coletar o mínimo, saber onde está, apagar de
  verdade quando pedido, exportar quando pedido.

## Modo completo (auditoria)
Seis fases: reconhecimento com mapa de cobertura do que foi olhado;
caça por frentes isoladas; cada achado verificado por uma segunda
passada tentando refutar; achados estruturados com severidade e
evidência; re-verificação das afirmações; relatório com o que ficou
sem validar. Código do alvo só roda isolado, sem rede, segredo falso.

## Referências de técnica
OWASP (Top 10 e ASVS), modelagem de ameaça por ponto de entrada,
auditoria com verificação independente de achado. Texto reescrito.
