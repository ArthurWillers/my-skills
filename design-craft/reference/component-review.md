# Revisão de plano e assets

Use este checkpoint em builds guiados por comp assim que cada região raster tiver seu plate e o gate de plates tiver pontuado todos eles, antes de existir qualquer código da página. O comp aprovado é a referência. O usuário revisa duas coisas: os plates que vão para produção e o plano de produção do restante, isto é, quais regiões o código desenha. Uma região pintada planejada como código é o erro mais caro que um build guiado por comp comete, e é aqui que o usuário pega isso. Texto, controles e chrome são julgados depois, no primeiro viewport montado.

## Planejar, capturar, servir

Rode `scripts/design-craft component-review plan`. Ele gera `.impeccable/review/components.json` a partir do spec medido, do comp e dos arquivos de plate, e recusa — listando cada um — enquanto qualquer região raster estiver sem seu plate. Nunca escreva nem edite esse arquivo nessa etapa: o pacote é derivado do spec, então toda mudança pertence ao arquivo de regiões.

Se o harness expuser `component_review`, chame-o com `manifest_path` definido como `.impeccable/review/components.json`. O host captura, apresenta a revisão e retorna as decisões do usuário. Uma requisição suspensa está aguardando o usuário; não é um build falho nem uma aprovação.

Caso contrário, rode `scripts/design-craft component-review capture --manifest .impeccable/review/components.json` e depois inicie `scripts/design-craft component-review serve --session <returned session>` em background. Abra a URL impressa no navegador disponível e aguarde o usuário; `serve` sai com 0 assim que ele enviar. Leia as decisões com `scripts/design-craft component-review status --session <id>`; `scripts/design-craft component-review verify --manifest .impeccable/review/components.json` confirma a aprovação e recusa entradas pendentes, com `needs-work` ou desatualizadas. Nunca envie a página nem escreva um recibo no lugar do usuário.

`serve` sai com 2 quando esta sessão não tem navegador (o mesmo sinal da página de decisão) e com 4 quando fecha após 30 minutos ocioso sem decisão. Em ambos os casos ninguém está revisando: pare de esperar, não aprove nada por conta própria e não avance o build além deste checkpoint. Encerre a execução e reporte a revisão de plano e assets como pendente com seu session ID, para que o usuário possa retomá-la. Uma revisão em espera é trabalho pendente, não um build concluído.

## Agir sobre o recibo

Aplique as decisões do usuário como foram dadas, nunca o seu próprio veredito favorável no lugar delas.

- **approve**: assim que todos os itens estiverem aprovados e o inventário confirmado, avance para o hero.
- **revise** (um plate): regenere esse plate no mesmo caminho com o feedback do usuário.
- **revise with split** (um asset): substitua essa região no arquivo de regiões pelas suas camadas: um plate de moldura com abertura transparente (`kind` `plate`, mesma box), o conteúdo como sua própria região `image` na box da abertura e cada parte móvel (uma veneziana, uma porta) como seu próprio plate. Nomeie cada camada a partir da região original, como `<id>-frame`, `<id>-view` ou `<id>-shutter-left`, para que a próxima rodada mostre isso como parte do pedido do usuário. Rode novamente `scripts/design-craft comp-spec --comp <comp.png> --regions <regions.json>` e produza os plates.
- **revise** (um item do plano): altere o arquivo de regiões conforme o feedback (redimensione ou estenda uma região raster, separe material em sua própria região de plate ou ajuste a região de código), rode novamente `scripts/design-craft comp-spec --comp <comp.png> --regions <regions.json>` e produza quaisquer novos plates.
- **reclassify** (uma região de código): no arquivo de regiões, mude o `kind` dessa região para o que o usuário escolheu e reescreva seu `note` descrevendo o material. Rode novamente `scripts/design-craft comp-spec --comp <comp.png> --regions <regions.json>` e produza os novos plates, com o produtor de assets quando houver subagents disponíveis.
- **missing**: adicione a região ao arquivo de regiões, rode novamente `scripts/design-craft comp-spec --comp <comp.png> --regions <regions.json>` e produza seu plate se for raster.

Depois rode `plan`, `capture` e `serve` novamente. Decisões inalteradas são mantidas, então o usuário vê apenas o que mudou. Qualquer mudança de spec, ou um plate substituído após o aceite, exige uma nova rodada; o gate da fase de build permanece fechado até a revisão do spec atual ser aceita.

## Montar e revisar

Construa o primeiro viewport a partir dos plates e do plano aprovados, e rode o gate do hero. A revisão humana não dispensa as checagens de integridade dele. Após três tentativas falhas de hero, ou três tentativas falhas de responsivo antes de qualquer primeiro viewport ser aceito, pare de iterar e apresente a revisão do primeiro viewport com o build atual; o olho do usuário resolve o que as medições não conseguiram.

Apresente um segundo manifesto em `.impeccable/review/hero.json`. Este é você quem escreve, e o formato dele é fixo:

```json
{
  "schemaVersion": 2,
  "stage": "hero",
  "id": "hero",
  "title": "First viewport",
  "comp": {"path": ".impeccable/mocks/comp.png", "width": 1536, "height": 1024},
  "components": [{
    "id": "first-viewport",
    "name": "First viewport",
    "medium": "HTML / CSS",
    "note": "Assembled first viewport",
    "box": {"x": 0, "y": 0, "w": 1, "h": 1},
    "preview": {"kind": "page", "path": "index.html"},
    "dependencies": ["styles.css", "assets/plates/sky.png", "fonts/display.woff2"]
  }]
}
```

- `schemaVersion` é 2. A versão 3 é o pacote de revisão de plano e exige `stage` `components`. `codeRegions` e `specSha256` existem apenas na versão 3 e são recusados aqui. `reviewGroup` também é recusado: a versão 3 rejeita, e qualquer outra versão só aceita em um preview de página dentro de um manifesto de stage `components`, nunca em um manifesto de hero.
- `comp.path` é o valor de `comp` em `.impeccable/build/spec.json`, e `width` e `height` são o tamanho em pixels desse PNG.
- Exatamente um componente, com `box` exatamente `{"x": 0, "y": 0, "w": 1, "h": 1}` e `name`, `medium` e `note` como strings.
- `preview.path` é a entrada da página que o build valida (`artifact` em `.impeccable/build/state.json`).
- `dependencies` lista todo outro arquivo que a página carrega (stylesheets, scripts, plates, imagens, fontes) como strings puras. Todo caminho, aqui e acima, é relativo ao projeto e simples: sem `./` ou `/` inicial, sem `..`, sem URL, sem `?`, `#`, `%`, `:` ou barra invertida. Uma requisição a um arquivo ausente dessa lista, ou a outro host, faz a captura falhar.

A referência continua sendo o comp aprovado. Chame a mesma ferramenta de revisão do host, ou rode `capture`, `serve` e `verify` com esse manifesto. Feedback de `needs-work` inicia outra rodada de montagem.

O aceite encerra a revisão humana para este build: nunca peça aprovação de plano, assets ou montagem novamente. Enquanto a página renderizar o que o usuário aceitou, o score do hero, a checagem de paleta e toda leitura numérica passam a ser consultivos; vetos materiais continuam valendo (plate ausente ou não referenciado, ilustração em SVG, recorte orgânico, plate recortado, tinta inventada, falha de presença renderizada). Uma região de texto, controle ou chrome que o screenshot aceito também não tem fica resolvida pelo aceite; um plate que falta nele é uma pergunta para o usuário que o motivo do gate deixa explícito: não saia do que ele aceitou por conta própria, mas execute a resposta dele, inclusive posicionar o plate. Quando a captura não corresponder mais ao screenshot aceito, restaure o que o usuário aceitou; até lá, as medições voltam a valer. Complete o resto da página, o comportamento responsivo, as checagens de acabamento e a documentação usando o primeiro viewport aceito como direção visual. Isso é calibração do primeiro viewport, não afirmação de que o usuário revisou o resto da página. Edições em stylesheet compartilhado não reabrem a aprovação. Preserve a direção aceita; uma mudança explícita posterior do usuário é uma nova tarefa.

A captura da página montada executa scripts inline e scripts locais declarados a partir das entradas fixadas. APIs de rede, frames e workers não ficam disponíveis; o viewport inicial precisa assentar antes da captura. Mantenha a página real e declare seus scripts em vez de remover comportamento para passar na revisão.
