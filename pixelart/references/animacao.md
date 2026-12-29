# Animação — timing, poses, peso, contato

## Ordem de trabalho

1. **Folha de timing primeiro**: batidas e holds em ms, antes de
   qualquer pose. Timing desigual é o personagem; timing igual é metrônomo.
2. **Poses-chave**: cada uma muda a silhueta de verdade.
3. **Ordem dentro do corpo**: quem lidera, quem segue, quem assenta.
4. **Peso**: obrigatório em pulo, queda, arma pesada, travessia.
5. **Contato**: qualquer golpe ou pouso.
6. **Smear**: membro que cruza 12px+ em menos de ~83ms.
7. **Medir e auditar** antes de mostrar: folha de frames numerada,
   todo frame ampliado, contagem de frames únicos.

## Contagem de frames e timing base

| Ação | Frames | ms/frame | Nota |
|---|---|---|---|
| idle | 2–4 | 200–400 | respiração, ping-pong |
| andar | 4 (6 caprichado) | 100–150 | contato-passagem-contato-passagem |
| correr | 6–8 | 60–100 | inclinação e passada exageradas |
| ataque | 3–6 | windup 100–150 · golpe 40–60 · hold de impacto 80–120 · volta 100–150 | assimetria de velocidade É o soco |
| pulo | 4–6 | agacha 100 · lança 50 · sobe 80 · topo 150–200 · cai 80 · pousa 100 | hold longo no topo |
| dano | 2 | 60–80 | recuo + flash |
| morte | 4–6 | 100–150 | impacto, colapso, assenta |

Hold longo vai na pose que o olho deve lembrar (topo do pulo, espada
estendida). Frame extra só encostado nas chaves (slow-in, slow-out),
nunca atravessando o golpe — suavizar o golpe mata o golpe.

## Orçamentos de golpe (windup / golpe / contato / volta, ms)

| Golpe | Windup | Golpe | Contato | Volta | Total |
|---|---|---|---|---|---|
| Jab | 100 | 33–50 | 100 | 250–350 | 500–600 |
| Direto | 100–250 | 33–50 | 120–150 | 250–400 | 450–700 |
| Corte lateral de espada | 100 | 50 | 100 | 150 | ~400 |
| Overhead duas mãos | 300–500 | 50–67 | 150–200 | 600–1000 | 1100–1800 |
| Golpe telegrafado de inimigo | 150–400 | 50 | 100 | 200 | ~600 |

Volta pesada é 1,5× o windup ou mais: recuperação longa vende peso,
não golpe lento.

## Poses-chave

Cada chave declara: **linha** (uma curva do pé plantado pelo quadril e
peito até a cabeça; windup e contato curvam pra lados opostos),
**fora do corpo** (mão ou pé livre da silhueta do tronco por 4px+; mão
na frente do peito é invisível), **diferença da chave anterior** (40%+
da imagem muda numa chave que conta história; in-between muda 10–20%),
**assimetria** (mãos em alturas diferentes, pés em distâncias
diferentes; nunca a mesma pose espelhada pra subir e descer).

## Andar em 4 frames

F1 contato: perna direita na frente, braços opostos, corpo no ponto
mais BAIXO. F2 passagem: pernas juntas, corpo no mais ALTO (y-1).
F3 = espelho de F1, F4 = espelho de F2. Passada ±2px em escala 32px.
Cabeça segue o corpo 1 frame atrasada = follow-through, vivo na hora.

## Idle e quiet acting

- O que se move e o que fica parado se escreve por estado antes de
  desenhar: dormindo move só a marca de sono; membro idle não quica
  em metrônomo.
- Respiração é 1px e irregular; virada lenta assenta em etapas, não
  gira em velocidade constante.
- Hold morto de verdade: repete a mesma pose a cada ≤4 passos ou o
  motor/olho inventa respiração onde não devia.

## Peso

- Pé plantado não desliza. Quadril comanda, resto segue.
- Tempo mora depois do esforço: rápido saindo do repouso, a maior
  parte do tempo perto do extremo.
- Hold vivo: micro-ajuste de 1px, nunca congelado sem intenção.
- Pulo: agacha (antecipação), lança, hold no topo, cai acelerando,
  pousa com squash e assenta.

## Secundário (lead, follow, settle)

Parte solta (cabelo, capa, orelha, rabo) atrasa 1–2 frames atrás do
corpo, passa do ponto e assenta com uma oscilação menor. Tabela de
offset por parte antes de desenhar; tudo se movendo junto lê como
boneco de papelão.

## Smear (o desenho distorcido)

Um frame só, no meio do movimento rápido: corpo já passou do meio,
inclinado pra dentro do golpe, junta pode quebrar (cotovelo ao
contrário, tronco longo demais) — ninguém vê um frame, todo mundo
sente. Membro pintado esticado ao longo do caminho; contato seguinte
limpo e afiado, sem smear. Caminho longo (>28px): dois smears, o
segundo mais curto e fino, colapsando pra ponta.

## Impacto e contato

- Contato é desenho próprio, segurado (hit-stop 80–150ms), não o fim
  do movimento borrado.
- Pouso: squash na chegada, poeira/anel se o estilo pede, assenta.
- Segundo golpe só depois do settle do primeiro, ou lê como tremida.

## Puppeting por camada

Parte por camada (cabeça, tronco, braço, perna, prop) e frame vira
composição de offsets: animar sem redesenhar. Pivô estável por parte;
célula de ataque maior que a do corpo quando a arma é longa, pra não
cortar na borda. Pose compartilhada entre estados idêntica em
geometria; estado confusível se compara lado a lado.

## Higiene de loop

Primeiro frame ao lado do último na folha: salto de loop aparece ali.
Frame duplicado sai; hold é duração. GIF é conferência, não juiz.
