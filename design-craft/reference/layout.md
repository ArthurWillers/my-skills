Layout transforma prioridade de produto em ordem de leitura, agrupamento, ritmo e espaço útil. Diagnostique o problema estrutural antes de mover caixas.

---

## Modo do visitante

- **Persuade + Experience:** a composição pode ser assimétrica, fluida ou intencionalmente disruptiva quando o mundo escolhido sustenta isso.
- **Operate + Read:** estrutura previsível, densidade estável e linearidade navegável são affordances.
- **Nativo:** siga [ios.md](ios.md) ou [android.md](android.md) para navegação, insets, adaptação e alvos de toque.

Preserve o mundo visual estabelecido. Um comando de layout altera a estrutura dentro dele; substituição de identidade pertence a [new-work.md](new-work.md).

## Duas avaliações isoladas

Quando houver uma ferramenta de subagente disponível e permitida, rode-as de forma independente; caso contrário, rode você mesmo nesta ordem.

1. **Avaliação de layout:** inspecione estados e viewports representativos. Responda a cada pergunta abaixo com evidência renderizada ou de código-fonte:
   - **Ordem de leitura:** Aplique o teste de semicerrar os olhos (squint test). Com os detalhes borrados, você ainda identifica o elemento primário, o secundário e os grandes grupos em ordem?
   - **Agrupamento:** Itens relacionados estão próximos e grupos distintos separados, ou containers estão compensando proximidade fraca?
   - **Ritmo:** Intervalos justos e generosos criam uma cadência deliberada, ou um único valor de espaçamento se repete até tudo ter o mesmo peso?
   - **Estrutura:** A topologia corresponde ao conteúdo e à tarefa? Cards, colunas ou seções repetidas são genuinamente equivalentes, ou apenas padrão de framework?
   - **Densidade:** A quantidade de informação por região combina com a frequência de uso, a complexidade da decisão e o modo do visitante?
   - **Adaptação:** Em estados estreitos, intermediários, largos, com zoom e localizados, o que reordena, colapsa, quebra linha, rola ou fica fixo? A ordem de DOM e foco continua batendo com a ordem visual?
   - **Extremos:** Conteúdo longo, estados vazios, overlays, elementos sticky, safe areas e alvos de toque pequenos expõem falhas estruturais?
2. **Varredura mecânica:** execute:

```bash
scripts/design-craft detect --json --scope layout [target files or dirs, each single-quoted]
```

Inspecione também espaçamento arbitrário, overflow, empilhamento e comportamento de containers que o detector não consegue resolver. Mantenha a evidência mecânica fora da primeira avaliação e só então sintetize os dois passos antes de editar. Uma varredura limpa não prova hierarquia nem ritmo.

## Defina a tese espacial

Antes de editar, nomeie:

- o caminho principal de leitura ou tarefa;
- o que pertence ao mesmo grupo e o que precisa se separar;
- qual elemento lidera e qual dá suporte;
- a densidade e o ritmo de espaçamento pretendidos;
- como a estrutura muda entre containers, viewports, modos de entrada e extremos de conteúdo.

Escolha o modelo estrutural mais simples que expresse essas relações. Use primitivas de layout conforme as relações que controlam e nomeie semanticamente papéis reutilizáveis de espaçamento e container.

## Aplicar

- Agrupe por significado. Use proximidade antes de adicionar containers ou decoração.
- Crie ritmo por contraste deliberado entre intervalos justos e generosos.
- Use uma escala de espaçamento documentada em vez de valores avulsos. Uma base de 4 unidades costuma oferecer os degraus intermediários úteis que uma escala só de 8 perde.
- Deixe a hierarquia seguir a prioridade do produto, não padrões de framework.
- Mantenha conteúdo distinto visualmente distinto sem transformar cada grupo em um componente isolado.
- Torne o comportamento responsivo estrutural: reordene, colapse, redistribua ou revele com base no que continua importante.
- Prefira componentes cientes do container quando o mesmo componente aparece em contextos diferentes.
- Use `gap` para ritmo entre irmãos quando expressar a relação mais diretamente do que margens em filhos.
- Mantenha alvos de toque usáveis mesmo quando suas marcas visíveis são pequenas.
- Use profundidade apenas quando esclarecer estado ou hierarquia.
- Faça correções ópticas apenas depois de inspecionar o resultado renderizado.

Variação não é um fim em si. Repetição deve apoiar o reconhecimento; quebre-a apenas quando o conteúdo ou a prioridade mudarem.

## Verificar

- O teste de semicerrar os olhos ainda revela o primário, o secundário e os grandes grupos em ordem.
- O caminho de leitura e tarefa permanece claro em todo tamanho suportado.
- Conteúdo relacionado se agrupa naturalmente; conteúdo não relacionado não se mistura.
- Espaçamento justo e generoso criam ritmo intencional em vez de repetição monótona.
- A densidade corresponde à frequência de uso e à complexidade do conteúdo.
- Texto longo, estados vazios, localização, zoom e conteúdo dinâmico não quebram a estrutura.
- A ordem de teclado, toque e tecnologia assistiva concorda com a ordem visual.
- A varredura mecânica final não tem achados sem explicação.

Responda a cada item com evidência renderizada ou de código-fonte e depois rode a varredura de novo. Não substitua verificação por um simples "sim".

Quando a estrutura se sustentar, passe para `/design-craft polish`.

## Parâmetros de assinatura do modo live

Cada variante declara um parâmetro grosso `density` e escreve o espaçamento em função de `var(--p-density, 1)`.

```json
{"id":"density","kind":"range","min":0.6,"max":1.4,"step":0.05,"default":1,"label":"Density"}
```

Adicione um parâmetro estrutural apenas quando a topologia realmente ramificar. Siga o contrato de parâmetros de [live.md](live.md).
