> **Contexto adicional necessário**: cores de marca existentes.

Introduza cor como hierarquia, significado e atmosfera. Preserve convenções confirmadas de marca e semântica; não substitua um mundo visual sob o pretexto de colori-lo.

---

## Modo de visita

- **Persuade + Experience:** a cor pode carregar a voz e ocupar regiões grandes quando o mundo escolhido pedir isso.
- **Operate + Read:** a cor codifica principalmente ação, seleção, status, orientação e hierarquia de leitura. Raridade dá força a um acento.

## Audite antes de escolher

Leia o DESIGN.md, tokens, assets, temas atuais e estados representativos. Identifique:

- quais cores são compromissos confirmados da marca;
- papéis atuais de superfície, texto, ação e semântica;
- lugares onde a escala de cinza obscurece hierarquia ou estado;
- falhas de contraste e comunicação apenas por cor;
- requisitos de claro/escuro ou visualização de dados;
- se a tarefa pede mais cor ou uma nova identidade.

Se uma nova identidade for necessária, use [new-work.md](new-work.md). Pergunte apenas quando uma decisão vinculante de marca não puder ser inferida.

## Escolha uma estratégia

Nomeie a temperatura emocional pretendida, a relação dominante, a faixa de contraste e a dosagem de cor antes de editar. A estratégia pode ser contida ou imersiva; ela deve seguir o brief e o mundo escolhido em vez de uma regra fixa de porcentagem.

Construa papéis, não um saco de amostras:

- canvas e superfícies elevadas;
- texto primário e secundário;
- ação, foco e seleção;
- bordas e separadores;
- sucesso, aviso, erro e informação;
- categorias ou escalas de dados quando necessário.

Use o espaço de cor já existente no projeto. Para uma paleta web nova, prefira OKLCH porque luminosidade e croma podem ser ajustados de forma previsível. Escolha matiz a partir do significado do produto e da direção visual, nunca de uma associação padrão de categoria.

## Aplique em escala de sistema

- Deixe a cor mais forte dominar uma região ou papel deliberado em vez de espalhar pequenos acentos.
- Mantenha a ação principal fácil de achar; não gaste a cor dela em decoração.
- Tinja neutros apenas quando o matiz da marca realmente criar coesão. Cinza neutro é válido quando serve ao mundo visual.
- Em superfícies coloridas, derive o texto secundário do matiz do primeiro plano ou da superfície em vez de usar cinza genérico lavado.
- Mantenha significados semânticos consistentes, mas respeite convenções de plataforma e domínio em vez de assumir matizes fixos.
- Para dados, use luminosidade, croma, forma, rótulo ou padrão distintos para que a cor não seja o único código.
- No modo escuro, projete elevação de superfície e contraste explicitamente; não inverta o tema claro mecanicamente.
- Defina valores primitivos e tokens semânticos quando o projeto tiver sistema de tokens. Mudanças de tema normalmente devem remapear papéis semânticos.

Decoração sem relação com hierarquia, estado, conteúdo ou mundo visual não é estratégia de cor.

## Contraste e percepção

Verifique pares calculados de primeiro plano/fundo:

| Conteúdo | Mínimo WCAG AA |
|---|---|
| texto de corpo | 4.5:1 |
| texto grande | 3:1 |
| controles, ícones, indicadores de foco | 3:1 |

Não confie apenas no olho. Verifique estados interativos, overlays, texto sobre imagens, conteúdo desabilitado e ambos os temas. Simule deficiências visuais comuns. Informação transmitida por cor também precisa de texto, forma, iconografia ou posição.

Ao derivar rampas OKLCH, varie a luminosidade e reduza o croma perto do branco e do preto. Não mantenha croma alto em luminosidade extrema apenas para deixar a matemática uniforme. Prefira cores explícitas a cadeias de overlays translúcidos quando alpha tornar o contraste dependente do contexto.

## Verifique

- Toda cor tem um papel estável ou um propósito atmosférico específico do mundo visual.
- A atenção pousa na ação, no conteúdo ou no estado pretendido.
- A paleta funciona em estados calmos, densos, interativos, de erro e vazios.
- Os temas claro e escuro são compostos individualmente, não invertidos mecanicamente.
- Contraste e pistas não baseadas em cor passam em todos os estados relevantes.
- O resultado é reconhecivelmente deste produto, não um tratamento "colorido" genérico.

Quando a paleta conquistar seu lugar, passe para `/design-craft polish` para a passada final.

## Parâmetros de assinatura do modo live

Quando invocado a partir do modo live, toda variante declara um parâmetro `color-amount`. Escreva o CSS contra `var(--p-color-amount, 0.5)` para que o usuário possa mover do neutro até a estratégia completa de cor da variante sem regeneração.

```json
{"id":"color-amount","kind":"range","min":0,"max":1,"step":0.05,"default":0.5,"label":"Color amount"}
```

Adicione no máximo dois parâmetros específicos da variante, como paleta, temperatura ou comportamento de tingimento. Siga o contrato de parâmetros de [live.md](live.md).
