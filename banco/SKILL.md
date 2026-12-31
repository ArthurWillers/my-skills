---
name: banco
description: "Modelagem de banco relacional: normalização, chave, relacionamento, constraint, tipo, histórico, antipadrões. Usar ao desenhar tabela nova, revisar schema ou decidir como um fato é guardado. Uso na aplicação fica na skill persistencia."
---

# Banco — modelagem

## Modo leve (padrão)
Checklist desta página. Completo: schema inteiro, domínio novo ou
revisão de modelagem existente.

## Regras
- Cada fato num lugar só. Projetar em 3NF: coluna depende da chave,
  da chave inteira, só da chave. Desnormalizar depois, de propósito,
  pra caminho quente de leitura, com dono da cópia definido.
- Modelar o domínio, não a tela. Tela muda; fato guardado errado
  cobra em toda query futura.
- Antipadrões, recusar: lista separada por vírgula em coluna; tabela
  genérica chave-valor pra fugir de modelar; associação polimórfica
  sem chave estrangeira; coluna de estado derivado sem dono da
  atualização; árvore sem pensar como consulta.
- Relacionamento com cardinalidade explícita e chave estrangeira de
  verdade. Junção muitos-pra-muitos ganha tabela própria, e atributo
  da relação mora nela.
- Constraint é modelagem: unicidade do que é único no mundo, CHECK do
  que nunca pode ser verdade, NOT NULL do que sempre existe.
  Aplicação valida pra mensagem boa; banco garante.
- Tipo certo pra cada fato: dinheiro em centavos inteiros ou decimal
  exato, nunca ponto flutuante; instante com fuso guardado em UTC;
  data civil separada de instante; texto com limite quando o domínio
  tem limite; enum quando o conjunto é fechado e pequeno.
- Chave primária estável e sem significado de negócio. Chave natural
  vira unicidade, não identidade. Identificador público opaco quando
  expor sequência vaza informação; se aleatório, ordenável no tempo
  pra não fragmentar índice.
- Nulo significa desconhecido, não zero, não vazio, não falso.
  Coluna anulável é decisão, não padrão preguiçoso.
- Histórico que importa é append-only: lançamento novo corrige, não
  edita o passado. Estado atual pode ser projeção do histórico.
- Soft delete só com motivo declarado: contamina query, unicidade e
  relacionamento. Alternativas: estado explícito, tabela de arquivo,
  exclusão de verdade com registro de auditoria.
- Auditoria por desenho: quem criou, quando, quem alterou, quando —
  onde o domínio pede, não em toda tabela por reflexo.
- Nome diz o fato: tabela no singular ou plural, um padrão só;
  coluna sem abreviação críptica; chave estrangeira nomeia o alvo.

## Modo completo
Além do leve: mapa do domínio com entidades e invariantes, revisão do
schema contra antipadrões, decisões de desnormalização com custo,
plano de evolução do modelo sem quebrar quem lê.

## Referências de técnica
SQL Antipatterns (Karwin); Designing Data-Intensive Applications
(Kleppmann), cap. 2; formas normais de Codd. Texto reescrito.
