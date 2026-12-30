# Fluxo de intake — Iniciante em scraping

Execute este fluxo quando o usuário escolher **"Iniciante em scraping"** na Q1.

## Como conduzir este fluxo

Envie as seis perguntas abaixo **uma de cada vez**. **Envie UMA pergunta por mensagem. Aguarde a resposta do usuário antes de enviar a próxima.** Não agrupe.

Cada pergunta deve:
- Dizer o que está sendo perguntado
- Dizer por que você precisa disso
- Mostrar exatamente como encontrar ou produzir a resposta
- Definir todo termo técnico inline em linguagem simples

**Assuma zero vocabulário técnico.** Não evite apenas jargão específico de scraping (HAR, curl, TLS, API) — evite também o jargão implícito que só faz sentido para quem já sabe como a web funciona: *request*, *response*, *server*, *endpoint*, *session*, *token*, *credentials*, *cookie*, *header*, *DOM*, *XHR*. Se precisar se referir a algum desses conceitos, parafraseie ("os pequenos blocos de dados que seu navegador pede ao site", "seus dados de login").

Tom: amigável e direto, nunca condescendente. Se o usuário der uma resposta curta ou ambígua, acuse o recebimento brevemente e siga em frente — não o interrogue. O objetivo é reunir contexto, não testá-lo.

---

## Pergunta 1 — Que tipo de ponto de partida você tem?

**Preferencial: `AskUserQuestion`**:

```
question: "Primeiro — que tipo de link ou URL inicial você tem?"
header:   "Ponto de partida"
options:
  - label: "URL exata da página com os dados"
    description: "Você consegue abrir o link e ver os dados direto ali."
  - label: "URL de um site, os dados estão em algum lugar lá dentro"
    description: "Página inicial / URL de entrada; eu exploro o site para achar a página dos dados."
  - label: "Sem URL — apenas um tema"
    description: "Descreva os dados; eu busco no Google para encontrar sites candidatos primeiro."
```

Depois que o usuário escolher, peça a URL ou o tema real em uma mensagem de acompanhamento (a caixa de opções captura apenas o *tipo* de ponto de partida, não o valor).

**Fallback (texto simples):**

```
Primeiro — que tipo de link ou URL inicial você tem? Escolha a opção que corresponde à sua situação:

**(a) Tenho a URL exata onde os dados aparecem.**
Você consegue abrir o link no navegador e ver os dados (uma tabela, uma lista, resultados de busca etc.) direto na página.
→ Basta colar a URL.

**(b) Tenho a URL de um site, e os dados estão em algum lugar dentro dele.**
Por exemplo: você sabe que uma loja online publica um catálogo completo de produtos, tem a URL do site da loja, mas não sabe qual página exata lista todos os produtos.
→ Cole a URL que você tiver (a página inicial serve). Eu exploro o site automaticamente — puxando o mapa do próprio site, testando a caixa de busca, seguindo links — para encontrar a página com os seus dados.

**(c) Não tenho nenhuma URL — só sei o tipo de dado que quero.**
Por exemplo: "uma lista de todas as cafeterias em São Paulo com seus endereços" ou "todas as empresas públicas na UE que protocolaram relatório anual".
→ Descreva os dados e que tipo de site deve tê-los. Eu pesquiso no Google com um conjunto de operadores avançados para encontrar sites candidatos primeiro, depois volto e escolhemos um para extrair.

Como encontrar uma URL (caso precise procurar):
1. Abra o site no seu navegador normal (Chrome, Firefox, Safari — o que você usa)
2. Navegue / busque / filtre até chegar a uma página que esteja pelo menos *perto* dos dados que você quer
3. Olhe para a barra de endereços no topo da janela do navegador — essa é a URL. Copie e cole aqui.

Qualquer que seja a opção escolhida, apenas me diga a letra (a / b / c) e cole/descreva o que você tem.
```

Se o usuário escolher **(b)**, depois que Q1–Q6 forem respondidas, trabalhe a partir de `../discovery/link-graph-traversal.md` para localizar a página de dados dentro do site.
Se o usuário escolher **(c)**, antes de continuar para a Q2, trabalhe a partir de `../discovery/google-deep-research.md` Fases 1–4 para levantar sites candidatos, depois volte e retome o intake com a URL do site escolhido.

---

## Pergunta 2 — Quais dados

```
O que **especificamente** você quer extrair dessa página?

Seja concreto. Exemplos:
- "A tabela com os nomes dos países e suas pontuações"
- "Todos os títulos e preços de produtos na página"
- "Cada comentário na postagem, com nome do autor e data"

Se um print de tela for mais fácil do que descrever, basta arrastar a imagem para o chat.
```

---

## Pergunta 3 — Quanto de dado

```
Aproximadamente **quanto de dado** você precisa? Isso define se escrevemos um script rápido ou planejamos algo mais cuidadoso.

Exemplos aproximados:
- "Só o que está nesta única página" → minúsculo
- "Tudo ao longo de umas 50 páginas de resultados" → pequeno
- "Todos os registros do site inteiro — podem ser milhões" → grande, precisa de mais planejamento

Um chute aproximado serve. Vamos descobrir o número real assim que olharmos o site juntos.
```

---

## Pergunta 4 — Olhando nos bastidores (a mais importante)

**Preferencial: `AskUserQuestion`** para escolher o tipo de entrada, e depois dê sequência com a colagem/upload/passo a passo conforme a escolha:

```
question: "Preciso ver como seu navegador conversa com o site. Escolha a opção que corresponde ao que você tem:"
header:   "Tipo de entrada"
options:
  - label: "Tenho um comando curl — vou colar"
    description: "Uma única linha de texto copiada do DevTools antes. Bom para extrações de um único endpoint."
  - label: "Tenho um arquivo HAR — vou enviar"
    description: "Uma gravação de tudo que a página carrega. Captura cookies e logins automaticamente."
  - label: "Me guie para capturar um HAR"
    description: "Instruções passo a passo para gravar seu navegador. Leva ~1 minuto."
  - label: "Tente você primeiro — sem entrada minha"
    description: "Tento encontrar os dados por conta própria. Se travar, volto pedindo um HAR."
```

Depois que o usuário escolher:
- **"Colar curl"** → responda "Ótimo — cole o comando curl aqui quando estiver pronto."
- **"Enviar HAR"** → responda "Ótimo — arraste o arquivo .har para o chat quando estiver pronto."
- **"Me guie"** → envie o passo a passo completo de captura de HAR abaixo.
- **"Tente você primeiro"** → diga "Entendido, vou tentar a descoberta autônoma e volto se travar." e prossiga.

**Fallback (texto simples — quando `AskUserQuestion` não está disponível):** envie toda a mensagem longa abaixo de uma vez.

```
Agora preciso dar uma olhada nos bastidores da página, para descobrir onde os dados estão realmente escondidos.

**O que acontece por baixo dos panos:** quando você visita um site, seu navegador faz bastante trabalho invisível — ele pede ao computador do site vários pequenos pedaços (texto, imagens, listas, preços etc.) e monta o que você vê na tela. Preciso ver essa conversa entre seu navegador e o site para saber de onde puxar seus dados.

O jeito mais fácil: gravar o carregamento da página em um arquivo chamado **"arquivo HAR"**. Parece técnico, mas são só alguns cliques. Veja como fazer:

1. Abra o site alvo especificamente no **Google Chrome** (no Safari funciona diferente).
2. Pressione **F12** no Windows ou **⌘⌥I** no Mac — um painel abre na lateral ou na parte inferior da janela. Esse painel se chama "ferramentas do desenvolvedor" (DevTools).
3. Clique na aba chamada **"Network"** (ou "Rede") no topo desse painel.
4. Marque a pequena caixa chamada **"Preserve log"** (ou "Preservar registro" — isso evita que a lista seja apagada quando você clicar em coisas).
5. **Recarregue a página** (Ctrl+R / ⌘R). O painel Network vai encher com uma lista longa de itens — essa é a gravação que estamos fazendo.
6. **Faça as ações** que fazem os dados aparecerem na tela — aplique filtros, clique em "Buscar", role a página, o que for preciso para ver os dados que você descreveu na pergunta 2.
7. Na barra de ferramentas do painel Network (bem no topo desse painel), encontre um pequeno **ícone de download em formato de seta apontando para baixo** (↓). Clique nele. Vai abrir um menu mostrando **"Export HAR (sanitized)..."** — clique nessa opção.
8. Um arquivo terminado em `.har` será salvo na sua pasta Downloads. **Arraste esse arquivo de Downloads para este chat.**

Não se preocupe em entender o que há dentro do arquivo — eu cuido disso. Basta enviar.

---

**Já tem algo mais técnico?** Duas opções avançadas, apenas se você já souber o que são. Se essas palavras não significam nada para você, siga apenas os passos acima — esse é o caminho normal.

- **(a) Um comando curl** (uma única linha de texto que você copiou de algum lugar antes) → cole aqui.
- **(b) Um arquivo HAR de uma tentativa anterior** → arraste para cá.

---

**Ou deixe eu tentar primeiro.** Se capturar um HAR parecer trabalhoso agora, você pode dizer **"tente você primeiro"** e eu tento encontrar os dados por conta própria. Se eu travar, volto e peço o HAR.
```

---

## Pergunta 5 — Login

**Preferencial: `AskUserQuestion`**:

```
question: "A página fica atrás de um login? Ou seja: você precisa de usuário/senha para ver os dados?"
header:   "Login obrigatório?"
options:
  - label: "Não — qualquer pessoa pode ver"
    description: "Página pública; sem login obrigatório."
  - label: "Sim — precisa de login"
    description: "Vou precisar de um jeito de entrar. Capture o HAR estando logado ou compartilhe os dados de acesso."
  - label: "Não tenho certeza"
    description: "Abra a URL em uma janela anônima/privada. Se os dados aparecerem sem pedir login, é pública."
```

**Fallback (texto simples):**

```
A página fica **atrás de um login**? Ou seja: você precisa de usuário e senha para ver os dados, ou qualquer pessoa consegue vê-los apenas acessando a URL?

Se precisar fazer login:
- Compartilhe seu usuário e senha comigo (vou mantê-los seguros e usar apenas nesta tarefa), OU
- **Melhor e mais seguro**: faça login no site você mesmo e então capture o HAR (os passos da pergunta 4) *enquanto ainda estiver logado*. Seus dados de login viajam dentro do arquivo automaticamente, então eu nem preciso ver sua senha diretamente.

Não tem certeza se precisa de login? Faça este teste: abra a URL em uma **janela privada / anônima** (clique com o botão direito no ícone do navegador ou use o menu Arquivo → Nova janela anônima/privada). Se você conseguir ver os dados sem ser solicitado a fazer login, não precisa de login.
```

---

## Pergunta 6 — Formato de saída

**Preferencial: `AskUserQuestion`**:

```
question: "Para onde os dados extraídos devem ir?"
header:   "Formato de saída"
options:
  - label: "CSV (Recomendado)"
    description: "Arquivo de planilha que abre no Excel ou Google Sheets. Padrão mais seguro."
  - label: "Excel (.xlsx)"
    description: "Mesma ideia, formato nativo do Excel."
  - label: "JSON"
    description: "Arquivo de texto estruturado. Útil se outro programa for ler depois."
  - label: "Banco de dados"
    description: "Escolha apenas se você já tem um banco de dados configurado e sabe que quer inserir as linhas lá."
```

**Fallback (texto simples):**

```
Para onde os dados extraídos devem ir?

Opções comuns:
- **CSV** — arquivo de planilha que você pode abrir no Excel ou Google Sheets. Padrão mais seguro para a maioria dos casos.
- **Excel (.xlsx)** — mesma ideia, formato nativo do Excel.
- **JSON** — arquivo de texto com os dados em formato estruturado. Útil se outro programa for ler depois.
- **Banco de dados** — escolha apenas se você já tem um banco de dados configurado e sabe que quer inserir as linhas lá.

Se não tiver preferência, **CSV é o padrão mais seguro**.
```

---

Quando todas as seis estiverem respondidas, resuma de volta para o usuário o que você entendeu em 3–4 linhas de linguagem simples antes de começar qualquer código, para que ele possa confirmar ou corrigir. Evite o jargão que o usuário acabou de contornar — mantenha o resumo no mesmo registro simples usado nas perguntas.

---

## Entrega final — apenas bronze, não ofereça silver/gold

Para este nível de usuário, entregue **os dados brutos extraídos** (bronze) no formato que ele escolheu na Q6 e **pare**. Não pergunte se ele quer os dados limpos, tipados, deduplicados ou analisados. Não proponha uma camada "silver", normalização ou agregações. Não mencione as palavras "bronze", "silver", "gold" ou "medallion" — elas são jargão neste nível.

Se mais tarde o usuário pedir limpeza, tipagem ou análise por iniciativa própria, aí sim prossiga e explique em linguagem simples o que está fazendo. Nunca expanda o escopo proativamente além do que foi pedido.

Veja `../reference/medallion-architecture.md` para os detalhes do contrato (voltado ao agente — não ao usuário neste nível).
