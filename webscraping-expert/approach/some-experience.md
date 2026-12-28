# Fluxo de intake — Alguma experiência

Execute este fluxo quando o usuário escolher **"Alguma experiência"** na Q1.

## Como conduzir este fluxo

Este nível tem dois modos aceitáveis, em ordem de preferência:

**Modo A — Misto `AskUserQuestion` + texto** *(preferido quando o cliente oferece suporte)*: envie as perguntas de escolha discreta (Q1 ponto de partida, Q4 tipo de entrada, Q5 auth, Q6 formato de saída) como caixas `AskUserQuestion`; envie as de texto livre (Q2 dados necessários, Q3 volume) em uma única mensagem curta de texto. Ordem: pergunte Q1 sozinha (a resposta define se roda descoberta primeiro), depois envie Q2+Q3 em uma única mensagem de texto, depois Q4, Q5 e Q6 como caixas `AskUserQuestion` separadas (ou agrupe 2–3 delas via formato multi-pergunta de `AskUserQuestion`).

**Modo B — Mensagem única agrupada em texto** *(fallback quando `AskUserQuestion` não está disponível)*: envie todas as seis perguntas em uma lista numerada com linhas curtas de contexto.

Em ambos os modos:
- **Defina termos de nicho inline, em uma frase cada**, na primeira vez em que aparecerem: `curl`, `HAR`, qualquer coisa relacionada a proxy/TLS, qualquer coisa relacionada a cookie/auth, "persisted query", "viewstate". Não assuma que o usuário os conhece.
- Tom: colega técnico. Explicações curtas para termos de nicho, sem explicações para vocabulário básico de HTTP.
- Se o usuário responder apenas parcialmente, peça com leveza o que faltou — não reinicie o intake.

---

## Modo A — caixas `AskUserQuestion`

### Q1 — Ponto de partida

```
question: "Que tipo de ponto de partida você tem?"
header:   "Ponto de partida"
options:
  - label: "URL exata da página de dados"
    description: "Você abre o link e os dados já estão lá."
  - label: "Raiz do site / URL de entrada, dados em algum lugar lá dentro"
    description: "Eu percorro o site (sitemap → busca → BFS no link-graph) para achar a página de dados."
  - label: "Sem URL — apenas um tema"
    description: "Eu rodo uma varredura com operadores do Google (≥300 queries) para achar candidatos primeiro."
```

Dê sequência com uma mensagem de texto pedindo o valor real da URL / do tema.

### Q2 + Q3 — Dados + volume (uma mensagem de texto)

```
Enquanto penso na Q1, duas perguntas rápidas abertas:

- **O que extrair** — concretamente (ex.: "tabela X com colunas A, B, C", "todos os cards de produto na página de listagem").
- **Volume aproximado** — estimativa de registros. Me ajuda a planejar a estratégia de paginação.
```

### Q4 — Tipo de entrada

```
question: "Preciso ver como seu navegador conversa com o site. O que você pode me enviar?"
header:   "Entrada"
options:
  - label: "Vou colar um comando curl"
    description: "curl = um request específico copiado do DevTools → botão direito → Copy as cURL. Bom para scrapes de endpoint único."
  - label: "Vou enviar um arquivo HAR"
    description: "HAR = gravação de todos os requests da página (cookies, headers, tudo). Melhor para fluxos em várias etapas. DevTools F12 → Network → ☑ Preserve log → recarregar + interagir → ↓ Export HAR (sanitized)."
  - label: "Tente descoberta primeiro — sem entrada minha"
    description: "Tento achar a API por conta própria. ~60% de sucesso; se travar, volto pedindo o HAR."
```

Dê sequência conforme a escolha:
- "Colar curl" → "Cole aqui quando estiver pronto."
- "Enviar HAR" → "Arraste o arquivo .har para o chat quando estiver pronto. Dica: se `Export HAR (sanitized)` remover headers de Cookie/Authorization de que eu precisar, clique com o botão direito na lista de requests → 'Save all as HAR with content' para a versão completa."
- "Descoberta primeiro" → prossiga sem aguardar.

### Q5 — Auth

```
question: "A página fica atrás de um login?"
header:   "Auth"
options:
  - label: "Não — pública"
    description: "Qualquer pessoa pode ver os dados sem fazer login."
  - label: "Sim — login obrigatório"
    description: "Capture o HAR *depois* de logar (o token de sessão vai dentro) ou compartilhe as credenciais."
  - label: "Não tenho certeza"
    description: "Abra a URL em janela privada/anônima; se os dados aparecerem, é pública."
```

### Q6 — Formato de saída

```
question: "Para onde os dados extraídos devem ir?"
header:   "Saída"
options:
  - label: "CSV (Recomendado)"
    description: "Arquivo de planilha, abre no Excel / Google Sheets. Padrão mais seguro."
  - label: "JSON"
    description: "Texto estruturado. Útil se outro programa for ler."
  - label: "Excel (.xlsx)"
    description: "Formato nativo do Excel."
  - label: "Banco de dados"
    description: "Apenas se você já tiver um configurado — Postgres, SQLite etc."
```

---

## Modo B — Mensagem única agrupada em texto (fallback)

```
Intake rápido — responda o que se aplicar:

1. **Ponto de partida** — escolha um e compartilhe:
   - **(a) URL exata** da página de dados → cole aqui.
   - **(b) Raiz do site / URL de entrada, dados em algum lugar lá dentro** → cole a URL de entrada e diga por alto o que procurar. Eu percorro o site (sitemap → busca do site → BFS pontuada no link-graph) para achar a página de dados.
   - **(c) Sem URL — apenas um tema** → descreva os dados e o domínio alvo. Eu rodo uma varredura com operadores do Google (≥300 queries) para achar candidatos primeiro.

2. **Dados necessários** — o que extrair, concretamente (ex.: "tabela X com colunas A, B, C", "todos os cards de produto na página de listagem").

3. **Volume** — contagem aproximada de registros. Me ajuda a planejar a estratégia de paginação.

4. **curl ou HAR** — a entrada de ouro. Com qualquer um dos dois, consigo replicar o request exato que seu navegador fez em vez de chutar seletores ou fazer engenharia reversa do JS.

   Definições rápidas caso sejam novidade:
   - **curl** = um único request copiado como comando de linha do DevTools (botão direito em qualquer request no painel Network → Copy → "Copy as cURL"). Bom para scrapes de endpoint único.
   - **arquivo HAR** = uma gravação de *todos* os requests, responses, cookies e headers de uma sessão (um arquivo `.har` exportado do DevTools). Melhor para fluxos em várias etapas (login → busca → detalhe) ou quando você não sabe qual request traz os dados.

   Se você tiver qualquer um dos dois, cole/arraste aqui. Se não, capture um HAR:
   DevTools (F12) → aba **Network** → ☑ Preserve log → recarregue a página + faça as ações que carregam seus dados → **ícone de download (↓)** na barra de ferramentas → **"Export HAR (sanitized)..."** → arraste o arquivo `.har` para este chat.

   Se a sanitização remover headers `Cookie` / `Authorization` de que eu precisar, clique com o botão direito na lista de requests → **"Save all as HAR with content"** para a versão sem sanitização.

   Ou diga **"discover"** e eu tento achar a API por conta própria primeiro (funciona ~60% das vezes; se não der, volto pedindo o HAR).

5. **Autenticação** — a página fica atrás de um login? Se sim, compartilhe credenciais ou (preferível) um HAR capturado *depois* de fazer login — o token de sessão viaja dentro dele.

6. **Formato de saída** — CSV / JSON / Excel / banco de dados?
```

Quando o usuário responder, resuma de volta o que você entendeu em 2–3 linhas antes de começar o código — confirmação curta, não uma recapitulação de cada resposta.

Se ele escolheu **(b)** na Q1, trabalhe a partir de `../discovery/link-graph-traversal.md` para achar a página de dados dentro do site.
Se ele escolheu **(c)**, trabalhe a partir de `../discovery/google-deep-research.md` para levantar sites candidatos antes de continuar o restante do intake.

---

## Entrega final — bronze primeiro, ofereça silver uma vez

Entregue os dados brutos extraídos (bronze) no formato escolhido na Q6 e confirme que funciona de ponta a ponta. **Depois, em uma mensagem curta**, ofereça a camada silver como opção:

```
Bronze pronta — [N] registros extraídos em [formato escolhido]. Quer que eu faça limpeza e tipagem? Posso parsear datas, deduplicar registros, descartar linhas vazias e normalizar os nomes das colunas.
```

Se ele disser não ou não engajar, pare — não insista. Se disser sim, proponha um schema silver antes de construí-lo e confirme antes de escrever código.

Não proponha gold (agregações / analytics) a menos que ele peça. O usuário neste nível tem vocabulário suficiente para você usar o termo "bronze" naturalmente se quiser — mas não dê aula; uma menção basta.

Veja `../reference/medallion-architecture.md` para os detalhes do contrato.
