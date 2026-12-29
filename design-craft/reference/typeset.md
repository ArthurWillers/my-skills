A tipografia carrega informação, hierarquia e voz. Melhore-a dentro do mundo visual estabelecido; não substitua a identidade a menos que o usuário tenha pedido.

---

## Modo do visitante

- **Persuade + Experience:** a tipografia display pode carregar a voz. Use contraste decisivo e escala responsiva quando a composição se beneficiar.
- **Operate + Read:** estabilidade, escaneabilidade e largura de linha vêm primeiro. Uma única família bem ajustada e uma escala fixa de papéis costumam ser a escolha certa.
- **Nativo:** siga [ios.md](ios.md) ou [android.md](android.md), incluindo escala da plataforma e comportamento de acessibilidade.

Se a troca de tipografia criar uma identidade nova, passe por [new-work.md](new-work.md) e atualize o `DESIGN.md`. Caso contrário, preserve as famílias confirmadas e melhore o uso delas.

## Duas avaliações isoladas

Quando houver ferramenta de subagente disponível e permitida, rode estas duas de forma independente; caso contrário, rode você mesmo nesta ordem. Não deixe achados do detector ancorarem a avaliação de design.

1. **Avaliação tipográfica:** inspecione páginas e estilos representativos. Responda cada pergunta abaixo com arquivo, seletor ou valor computado:
   - **Autoridade e encaixe:** Quais famílias, pesos e papéis estão estabelecidos? Eles servem ao produto e ao mundo escolhido, ou são padrões não examinados? Toda família presente é necessária?
   - **Hierarquia:** Dá para distinguir de relance título, corpo, rótulo, metadado e dado? Tamanhos ou pesos vizinhos estão próximos demais para cumprir funções diferentes?
   - **Escala e consistência:** Existe uma escala deliberada de papéis, ou uma coleção de valores arbitrários? Papéis repetidos permanecem idênticos entre telas e estados?
   - **Leitura:** O texto corrido fica dentro de uma medida confortável de 45–75 caracteres? Entrelinha, ritmo de parágrafo, contraste e tracking estão ajustados para a fonte, largura, idioma e superfície reais?
   - **Estresse:** O que acontece com títulos longos, expansão de localização, zoom, containers estreitos, pesos ausentes e fallback de fonte?
   - **Entrega:** Só os assets realmente usados estão sendo carregados? As métricas de fallback, estratégia de carregamento e configurações de variable font evitam texto invisível e reflow disruptivo?
2. **Varredura mecânica:** rode:

```bash
scripts/design-craft detect --json --scope type [target files or dirs, each single-quoted]
```

Inspecione também valores dinâmicos ou arbitrários de fonte que o detector não consegue interpretar. Sintetize as duas avaliações antes de editar, registrando o que cada uma pegou sozinha. Uma varredura limpa é piso, não prova de boa tipografia.

## Defina o sistema

Antes de editar, declare:

- os papéis de que a interface precisa;
- o contraste pretendido entre esses papéis;
- a medida de leitura e a densidade;
- quais famílias e pesos existentes têm autoridade;
- quaisquer restrições de performance, localização ou acessibilidade.

Use o menor número de papéis e famílias que torne a hierarquia inconfundível. Combine tamanho, peso, espaço e tom de forma deliberada em vez de jogar todo o trabalho só no tamanho. Nomes de papéis e tokens devem descrever propósito, não valores.

## Aplique

- Mantenha o texto corrido confortavelmente legível e com suporte a zoom. Use 1rem / 16px como piso comum de corpo na web, salvo quando um papel denso, convenção da plataforma ou preferência do usuário justificar diferente.
- Mantenha prosa na faixa de 45–75ch. Ajuste a entrelinha de modo inverso à medida: linhas mais largas geralmente pedem mais leading.
- Compense texto claro em fundos escuros nos três eixos perceptuais: um pouco mais de entrelinha, um toque a mais de tracking e um degrau a mais de peso quando a fonte pedir.
- Ajuste a entrelinha à fonte, largura, idioma e contraste, não a uma proporção universal.
- Mantenha papéis repetidos consistentes entre telas e estados.
- Use recursos numéricos, tabulares, de código e de rótulo quando o conteúdo se beneficiar.
- Carregue apenas os assets e pesos de fonte usados. Forneça fallbacks compatíveis em métrica e evite bloquear o texto.
- Deixe a tipografia display de marketing responder ao espaço disponível quando útil; mantenha superfícies densas de produto e leitura espacialmente previsíveis.
- Preserve o zoom do navegador, ajustes de fonte do usuário, Dynamic Type e escala de texto da plataforma.
- Use espaçamento entre parágrafos ou recuo de primeira linha como ritmo principal de parágrafo; combinar os dois costuma marcar a fronteira em dobro.

Não torne a tipografia decorativa às custas da compreensão, nem introduza uma segunda família sem um papel claro que só ela consiga cumprir.

## Inter

Projetos que usam **Inter** ativam por padrão o conjunto completo de legibilidade:

```css
font-feature-settings: "cv01", "cv02", "cv03", "cv04", "cv05", "cv08", "cv09", "zero";
```

- **Motivo:** na Inter padrão, `"AI"` e `"Al"` são idênticos, `6`/`9`/`3` pequenos confundem com `8` e `0` confunde com `O`.
- **O que cada um resolve:** `cv08` (`I` com serifas), `cv05` (`l` com cauda), `zero` (`0` cortado), `cv01` (`1` com base), `cv02` (`4` aberto), `cv03` (`6` aberto), `cv04` (`9` aberto), `cv09` (`3` de topo reto).
- **Não ativar por padrão:** `cv06`, `cv10`, `cv11`, `cv12`, `cv13`, `ss03`, `ss07` (preferência estética que altera o caráter da fonte).
- **Entrega:** prefira a fonte **completa self-hosted** (OFL), não o subset do Google Fonts (que vem sem os glifos `cv*`).
- **Combinação:** some em usos existentes de `font-feature-settings` (não sobrescreva) e mantenha `font-variant-numeric: tabular-nums` separado.

## Quebras de linha

Adaptado de *Practical Typography*, de Matthew Butterick; onde os números dele diferirem destes, valem estes.

- Defina `text-wrap: balance` em títulos e blocos curtos centralizados, e `text-wrap: pretty` no corpo de texto. Ambos são progressivos: um navegador que os ignore mantém a quebra padrão.
- `pretty` puxa uma palavra para baixo ao lado de uma última palavra solitária. Ele não preenche a última linha, e um final de duas palavras está ótimo.
- Em uma coluna estreita demais para qualquer um dos dois ajudar, edite o texto ou alargue a coluna.
- Quebre um título manualmente apenas entre sintagmas/frases, e cheque a quebra em todas as larguras em que o título renderiza. Uma quebra forçada que cai no meio da linha no celular é pior do que a quebra padrão.
- Uma quebra irregular pode carregar sentido: uma manchete que aterrissa em uma palavra para ganhar peso, uma linha de pôster, uma citação destacada. Torne-a deliberada com quebra manual ou regra de wrap naquele elemento, e use raramente. Os achados `straggler` e `unbalanced-heading` do detector são consultivos por esse motivo; diga quais quebras são intencionais.

## Alinhamento óptico

- Coloque `text-box: trim-both cap alphabetic` no elemento do rótulo, não no container flex. Em um botão `inline-flex`, o texto é um item flex anônimo, e o trim no botão nunca chega até ele. Envolva o rótulo em um `<span>` com `display: block` e aplique o trim nele.
- Para a fonte fallback de um rótulo com trim, defina `size-adjust` no `@font-face` de fallback como a altura de maiúsculas (cap height) da web font dividida pela da fallback, ambas por em. `ascent-override`, `descent-override` e `line-gap-override` alteram apenas o que o trim remove.
- Julgue o componente renderizado: maiúsculas centralizadas não equivalem a uma palavra centralizada. A maior parte de um rótulo em caixa mista fica na altura de x (x-height), cujo centro está abaixo do centro das maiúsculas, então um rótulo com trim ainda pode parecer baixo. Verifique rótulos reais em todos os tamanhos em que o controle vai a produção.

## Verifique

- Papéis primário, secundário, corpo e metadado são reconhecíveis sem ler o texto.
- Textos longos continuam confortáveis nas larguras e idiomas relevantes.
- A tipografia pertence ao produto e ao mundo estabelecido.
- O carregamento não cria reflow disruptivo nem texto invisível.
- Zoom, escala de texto, foco, contraste e caminhos em viewport reduzido continuam utilizáveis.
- A varredura mecânica final não tem achados sem explicação.

Responda cada item com evidência renderizada ou de código-fonte e rode a varredura de novo. Não troque verificação por um simples "sim".

Quando a hierarquia se sustentar, encaminhe para `/design-craft polish`.

## Parâmetros assinatura do modo live

Cada variante declara um parâmetro grosso `scale` e constrói sua escala tipográfica em cima de `var(--p-scale, 1)`.

```json
{"id":"scale","kind":"range","min":0.85,"max":1.3,"step":0.05,"default":1,"label":"Scale"}
```

Adicione no máximo um parâmetro de pareamento ou peso quando representar uma escolha real do sistema. Siga o contrato de parâmetros de [live.md](live.md).
