# Templates de Prompt para DevTools

Templates prontos para copiar e colar ao pedir ao usuário que inspecione o DevTools. Preencha o texto âncora.

## Template: valor único na página

```
Consigo ver `<ANCHOR>` na página.

Por favor:
1. Abra o DevTools (F12) → Network tab → ☑ Preserve log
2. Recarregue a página (Cmd+R / Ctrl+R)
3. Clique no ícone de 🔍 Search (canto superior esquerdo do painel Network, NÃO na caixa de filtro)
4. Cole `<ANCHOR>` e pressione Enter
5. O DevTools vai mostrar qual resposta contém esse valor
6. Clique com o botão direito nessa requisição → Copy → Copy as cURL
7. Cole aqui

Se múltiplas requisições corresponderem, prefira a que retorna JSON (não HTML).
```

## Template: mapa / gráfico / visualização

```
Os dados são renderizados em um gráfico/mapa. Para descobrir de onde eles vêm:

1. Abra o DevTools → Network → ☑ Preserve log + filtre por Fetch/XHR
2. Recarregue a página
3. Espere o gráfico carregar completamente
4. Interaja com ele: passe o mouse sobre o ponto de dado específico de que preciso, ex.: `<point>`
5. Se uma nova requisição de rede disparar ao passar o mouse, copie essa
6. Caso contrário, busque (🔍) por um valor visível no gráfico, como `<value>`
7. Copie a requisição correspondente como cURL e me envie

Bônus: clique com o botão direito no gráfico → Inspect → olhe o DOM. Às vezes os valores estão em atributos `data-*` que podemos extrair direto do HTML.
```

## Template: botão de download

```
Isso dispara um download de arquivo. Para replicar:

1. Abra o DevTools → Network → ☑ Preserve log
2. Clique no botão de Download
3. Uma nova requisição aparece no final do Network — normalmente com Content-Type `application/octet-stream`, `application/pdf` ou `text/csv`
4. Clique com o botão direito → Copy → Copy as cURL
5. Cole aqui

A URL frequentemente contém um token ou uma URL assinada — se for o caso, ela expira e vamos precisar do fluxo de login em vez disso.
```

## Template: GraphQL

```
O site usa GraphQL. Para encontrar a query certa:

1. DevTools → Network → filtre por `graphql` (normalmente um único endpoint em /graphql)
2. Recarregue ou dispare a ação que carrega os dados
3. Clique em cada POST para /graphql → olhe a aba Request Payload
4. Encontre a que tem o campo `query` correspondente aos dados que você quer
5. Clique com o botão direito → Copy → Copy as cURL

Me envie o curl completo — preciso tanto da string da query quanto de quaisquer headers `x-api-key`.
```

## Template: login obrigatório

```
Esta página precisa de autenticação. Para capturar os headers certos:

1. Faça login normalmente no navegador
2. Abra o DevTools → Network → ☑ Preserve log
3. Navegue até a página de dados estando logado
4. Busque (🔍) por `<ANCHOR>`
5. Copie a requisição correspondente como cURL

IMPORTANTE: o curl vai conter seu cookie de sessão — não o compartilhe publicamente. Ele vai funcionar para esta execução de scraping, mas vai expirar em algum momento.
```

## Template: paginação

```
Consegui a primeira página, mas preciso paginar. Por favor:

1. Navegue até a página 2 na interface
2. DevTools → Network → encontre a nova requisição que carregou (filtre por XHR)
3. Olhe a URL / payload — compare com o curl da página 1
4. Me diga o que mudou: query param (`?page=2`, `?offset=50`), campo do body (`{"cursor": "xyz"}`) ou header

Isso me informa o padrão de paginação para eu poder fazer o loop.
```

## Template: envio de formulário / filtro interativo

```
Preciso dos dados depois de aplicar um filtro. Por favor:

1. DevTools → Network → ☑ Preserve log + filtro Fetch/XHR
2. Limpe o log (🚫)
3. Aplique o filtro na interface (clique no botão, selecione a opção)
4. Uma nova requisição dispara — é essa
5. Copy as cURL → me envie

Se for um POST, também preciso do request body (visível na aba Payload).
```
