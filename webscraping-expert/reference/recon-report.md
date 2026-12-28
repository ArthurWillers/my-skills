# Relatório de recon — entregável final

Ao final de cada scrape, gere um **único relatório HTML autocontido** com identidade visual limpa e neutra e entregue-o ao usuário junto com o(s) arquivo(s) de dados bronze. Este é o entregável de fechamento — o que o usuário realmente mostra para colegas ou arquiva para o projeto.

O relatório é gerado **do zero a cada scrape, em código, não a partir de um arquivo de template.** Use a especificação de estilo e o esqueleto boilerplate abaixo como contrato de renderização; preencha as seções com o conteúdo real da execução.

## Quando gerar

Depois que a autocrítica estiver concluída (veja `self-critique.md`) e bronze tiver sido validado de ponta a ponta. O relatório HTML é o último artefato que você produz em uma execução. Padrão de nome de arquivo: `recon-report-<sanitized-domain>-<YYYY-MM-DD>.html`, salvo no diretório de trabalho do usuário. Compartilhe o caminho absoluto do arquivo com o usuário junto com o(s) caminho(s) dos dados bronze.

## O que o relatório deve conter

Oito seções, nesta ordem:

1. **Arquitetura do Site (Site Architecture)** — qual stack, qual modelo de renderização, onde os dados vivem
2. **Pontos de Dados Solicitados (Requested Data Points)** — tabela com cada campo pedido pelo usuário, se foi capturado, com qual método e status de validação
3. **Endpoints Descobertos (Discovered Endpoints)** — cada URL/API que o scraper acessou, com autenticação, formato, paginação e status de validação
4. **Avaliação de Proteções (Protection Assessment)** — quais proteções anti-bot / rate-limit / autenticação foram observadas, qual contorno funcionou, o que esperar em escala
5. **Estratégia de Extração (Extraction Strategy)** — a abordagem escolhida ranqueada em relação às alternativas, com colunas de custo/velocidade/validação
6. **Saída Bronze (Bronze Output)** — caminhos de arquivos, schema, contagem de linhas, hashes de conteúdo; esta seção é o que o usuário usa para verificar que os dados existem
7. **Recomendações (Recommendations)** — lista objetiva de próximos passos específicos que fecham lacunas / validam premissas / destravam execuções maiores
8. **Autocrítica (Self-Critique)** — as cinco categorias de `self-critique.md` (Lacunas / Não validado / Premissas / Obsolescência / Recomendações)

Não omita seções. Se uma seção não tiver nada a reportar, escreva uma única linha declarando isso explicitamente ("Nenhuma proteção detectada" / "Todos os campos solicitados foram capturados").

## Regras de identidade visual

Identidade visual limpa, neutra e monocromática — sem logotipo, sem marcas visuais, sem cor decorativa:

- **Fundo:** branco puro `#FFFFFF`
- **Títulos:** sans-serif grande em negrito, quase preto `#0A0A0A`, letter-spacing ajustado
- **Corpo:** 16px regular, cinza escuro `#2A2A2A`
- **Detalhes:** apenas linhas finas `#EEEEEE`; sem blocos coloridos na estrutura da página
- **Indicadores de status:** apenas texto em cor sóbria:
  - Validado → `#1F7A1F` (verde floresta)
  - Parcial → `#B8860B` (âmbar)
  - Não validado / Falhou → `#B91C1C` (vermelho escuro)
- **Espaço em branco:** generoso; largura máxima de conteúdo 880px, espaçamento de 48–64px entre seções
- **Wordmark:** canto superior esquerdo, texto simples `Recon Report` na fonte de título — sem imagem de logotipo, sem asset externo.
- **Pilha de fontes:** `'Inter', -apple-system, 'Helvetica Neue', Helvetica, Arial, sans-serif`
- **Sem cores vibrantes em nenhum lugar da interface.** Sem botões azuis, sem badges verdes, sem gradientes decorativos.

## Regras de geração

- **Arquivo `.html` único e autocontido.** Todo o CSS inline em um único bloco `<style>`.
- **Sem JavaScript.** Sem lógica no cliente, sem biblioteca de gráficos, sem analytics.
- **Sem CSS ou fontes externas carregadas.** Apenas pilha de fontes do sistema — o relatório precisa renderizar de forma idêntica offline.
- **Sem imagem de logotipo.** O cabeçalho é um wordmark em texto simples; o relatório deve renderizar de forma idêntica offline com zero assets externos.
- **Responsivo via max-width + padding.** Use a media query do esqueleto.
- **Sem dados sensíveis no relatório.** Não inclua cookies brutos, headers `Authorization`, tokens de sessão, credenciais nem conteúdo completo de HAR. Referencie-os como "capturado" / "armazenado em bronze" — nunca inline.
- **Sem dump de dados.** Não cole o conteúdo do CSV/JSON bronze dentro do relatório; referencie o caminho do arquivo e a contagem de linhas.

## Esqueleto boilerplate

Use exatamente este CSS. Substitua o conteúdo dos placeholders (`{{ ... }}`) pelos dados reais da execução.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Recon Report — {{ domain }}</title>
<style>
  body {
    margin: 0;
    background: #FFFFFF;
    color: #1A1A1A;
    font-family: 'Inter', -apple-system, 'Helvetica Neue', Helvetica, Arial, sans-serif;
    font-size: 16px;
    line-height: 1.55;
    -webkit-font-smoothing: antialiased;
  }
  .header {
    padding: 32px 48px;
    border-bottom: 1px solid #EEE;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
  .header .wordmark { font-weight: 700; font-size: 15px; letter-spacing: -0.01em; color: #0A0A0A; }
  .header .nav-stub { font-size: 13px; color: #888; }
  main {
    max-width: 880px;
    margin: 0 auto;
    padding: 80px 48px 96px;
  }
  h1 {
    font-size: 56px;
    font-weight: 700;
    letter-spacing: -0.02em;
    line-height: 1.05;
    color: #0A0A0A;
    margin: 0 0 16px;
  }
  h2 {
    font-size: 28px;
    font-weight: 700;
    letter-spacing: -0.01em;
    color: #0A0A0A;
    margin: 72px 0 24px;
  }
  h3 {
    font-size: 18px;
    font-weight: 600;
    margin: 32px 0 12px;
    color: #1A1A1A;
  }
  .lede {
    font-size: 18px;
    color: #4A4A4A;
    max-width: 640px;
    margin: 0 0 32px;
  }
  .meta {
    color: #888;
    font-size: 13px;
    margin-top: 0;
  }
  .meta strong { color: #1A1A1A; font-weight: 600; }
  table {
    width: 100%;
    border-collapse: collapse;
    margin: 16px 0 32px;
    font-size: 14px;
  }
  th, td {
    text-align: left;
    padding: 12px 16px;
    border-bottom: 1px solid #EEE;
    vertical-align: top;
  }
  th {
    font-weight: 600;
    color: #1A1A1A;
    background: #FAFAFA;
    font-size: 13px;
    text-transform: uppercase;
    letter-spacing: 0.02em;
  }
  code {
    font-family: 'JetBrains Mono', 'SF Mono', Menlo, Consolas, monospace;
    font-size: 13px;
    background: #F5F5F5;
    padding: 2px 6px;
    border-radius: 3px;
    color: #1A1A1A;
  }
  pre {
    background: #FAFAFA;
    border: 1px solid #EEE;
    padding: 20px;
    border-radius: 6px;
    overflow-x: auto;
    font-family: 'JetBrains Mono', 'SF Mono', Menlo, Consolas, monospace;
    font-size: 13px;
    line-height: 1.6;
    color: #1A1A1A;
  }
  .status-ok { color: #1F7A1F; font-weight: 600; }
  .status-partial { color: #B8860B; font-weight: 600; }
  .status-fail { color: #B91C1C; font-weight: 600; }
  ul { padding-left: 24px; margin: 12px 0 24px; }
  li { margin: 6px 0; }
  .punch-list li { margin: 12px 0; }
  .punch-list .scope { color: #888; font-size: 13px; margin-left: 8px; }
  .selfcrit h3 { margin-top: 24px; }
  hr { border: 0; border-top: 1px solid #EEE; margin: 64px 0; }
  footer {
    padding: 32px 48px;
    border-top: 1px solid #EEE;
    color: #888;
    font-size: 13px;
    text-align: center;
  }
  @media (max-width: 640px) {
    .header { padding: 24px; }
    main { padding: 48px 24px 72px; }
    h1 { font-size: 40px; }
    h2 { font-size: 24px; margin-top: 56px; }
    table { font-size: 13px; }
    th, td { padding: 10px 12px; }
  }
</style>
</head>
<body>

<div class="header">
  <span class="wordmark">Recon Report</span>
  <span class="nav-stub">{{ YYYY-MM-DD }}</span>
</div>

<main>
  <h1>{{ domain }}</h1>
  <p class="lede">{{ One-to-two sentence summary: what was scraped, how, and the headline outcome. }}</p>
  <p class="meta">Generated <strong>{{ YYYY-MM-DD }}</strong> · <code>{{ N }} records</code> · {{ M }} endpoints discovered · bronze at <code>{{ path/to/bronze.csv }}</code></p>

  <h2>1. Site Architecture</h2>
  <table>
    <tr><th>Field</th><th>Value</th></tr>
    <tr><td>Framework</td><td>{{ Next.js / Custom SSR / ASP.NET WebForms / GraphQL / ... }}</td></tr>
    <tr><td>Rendering</td><td>{{ SSR / CSR / hybrid / static }}</td></tr>
    <tr><td>Detection method</td><td>{{ how identified — header, HTML signature, known-site lookup }}</td></tr>
  </table>

  <h2>2. Requested Data Points</h2>
  <table>
    <tr><th>Field</th><th>Source</th><th>Method</th><th>Status</th></tr>
    <tr>
      <td>{{ field_name }}</td>
      <td>{{ raw HTML / rendered DOM / API / etc. }}</td>
      <td><code>{{ selector / JSON path / endpoint }}</code></td>
      <td class="status-ok">Validated</td>
    </tr>
    {{ ... rows per field ... }}
  </table>

  <h2>3. Discovered Endpoints</h2>
  <table>
    <tr><th>Endpoint</th><th>Method</th><th>Auth</th><th>Format</th><th>Pagination</th><th>Status</th></tr>
    <tr>
      <td><code>{{ /api/v1/foo }}</code></td>
      <td>{{ GET }}</td>
      <td>{{ none / cookie / Bearer }}</td>
      <td>{{ JSON / HTML / GeoJSON }}</td>
      <td>{{ cursor / offset / none }}</td>
      <td class="status-ok">Validated</td>
    </tr>
    {{ ... }}
  </table>

  <h2>4. Protection Assessment</h2>
  <table>
    <tr><th>Mechanism</th><th>Status</th><th>Evidence</th><th>Impact at scale</th></tr>
    <tr><td>{{ Cloudflare }}</td><td>{{ Active / Not detected }}</td><td>{{ cf-ray header, challenge HTML }}</td><td>{{ requires curl_cffi impersonate or stealth browser }}</td></tr>
    {{ ... }}
  </table>

  <h2>5. Extraction Strategy</h2>
  <table>
    <tr><th>Rank</th><th>Approach</th><th>Coverage</th><th>Cost</th><th>Validation</th></tr>
    <tr><td>1</td><td>{{ direct JSON API replay }}</td><td>{{ all fields }}</td><td>Low</td><td class="status-ok">Validated</td></tr>
    {{ ... }}
  </table>

  <h2>6. Bronze Output</h2>
  <table>
    <tr><th>File</th><th>Records</th><th>Schema</th><th>Content hash (first 12)</th></tr>
    <tr>
      <td><code>{{ listings-bronze.csv }}</code></td>
      <td>{{ 1,247 }}</td>
      <td>{{ source, source_record_id, fetched_at, content_hash, payload }}</td>
      <td><code>{{ a1b2c3d4e5f6 }}</code></td>
    </tr>
  </table>

  <h2>7. Recommendations</h2>
  <ul class="punch-list">
    <li>{{ specific follow-up }} <span class="scope">{{ closes which gap; estimated cost }}</span></li>
    {{ ... }}
  </ul>

  <h2>8. Self-Critique</h2>
  <div class="selfcrit">
    <h3>Gaps</h3>
    <p>{{ specifics, or "None — all requested fields captured." }}</p>

    <h3>Unvalidated claims</h3>
    <p>{{ anything reported as working but not tested end-to-end }}</p>

    <h3>Assumptions</h3>
    <p>{{ load-bearing assumptions not verified }}</p>

    <h3>Staleness risk</h3>
    <p>{{ time- or context-dependent factors that may invalidate the scraper later }}</p>

    <h3>Recommendations (drill-down)</h3>
    <p>{{ punch list specifics, with effort estimates }}</p>
  </div>
</main>

<footer>
  webscraping-expert
</footer>

</body>
</html>
```

## Uso dos indicadores de status

Em tabelas e texto corrido:

- `<span class="status-ok">Validated</span>` — método de extração testado de ponta a ponta e confirmado funcionando
- `<span class="status-partial">Partial</span>` — método identificado, mas não totalmente verificado (ex.: testou apenas a página 1, não a paginação completa)
- `<span class="status-fail">Unvalidated</span>` — teórico / presumido, nunca testado

Combine o status com o **Porquê** na célula ao lado quando houver espaço. Não use essas cores em nenhum outro lugar — elas sustentam a leitura sobre o nível de validação.

## Antipadrões

- **Colar payloads brutos no relatório** — dados bronze vão no arquivo bronze, não no HTML. O HTML referencia o caminho do arquivo; não duplica o conteúdo.
- **Incluir cookies / tokens / credenciais** — mesmo que "necessários para reprodutibilidade", nunca embuta. Referencie como `[redacted]` ou descreva o formato da autenticação ("cookie de sessão via fluxo de login") sem imprimir valores.
- **Adicionar gráficos / visualizações em JavaScript** — o relatório é estático e imprimível. Se um gráfico for realmente útil, gere-o como SVG inline; caso contrário, pule.
- **Cores decorativas** — as únicas cores no relatório são preto, tons de cinza e os três indicadores de status. Sem links azuis, sem banners verdes de sucesso, sem callouts laranja. Mantenha o relatório estritamente monocromático.
- **Encher a autocrítica com clichês** — se não houver lacunas, escreva "Nenhuma — todos os campos solicitados foram capturados." Não invente riscos só para preencher a seção.

## Relacionados

- `self-critique.md` — alimenta a Seção 8 do relatório; execute a autocrítica antes de gerar o HTML
- `medallion-architecture.md` — os caminhos/schemas bronze reportados na Seção 6 seguem o contrato medallion
- `anti-patterns.md` — as recomendações da Seção 7 frequentemente apontam para um destes itens
