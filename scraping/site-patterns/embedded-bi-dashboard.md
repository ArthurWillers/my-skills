# Dashboard de BI embarcado

Um padrão que se repete sempre que alguém publica um "dashboard público" sem API documentada — painéis corporativos de KPI, dashboards governamentais de dados abertos, resultados eleitorais, rastreadores estilo COVID, analytics imobiliário. A página é um iframe (ou embed first-party) de um produto de BI hospedado: relatórios públicos do Microsoft Power BI, Tableau Public, Looker Studio (antigo Google Data Studio), dashboards públicos do Metabase, embeds do Apache Superset, relatórios públicos do Mode.

Esses produtos compartilham um formato arquitetural: um shell SPA fino que carrega um runtime binário de visualização, conversa com um endpoint de query do fornecedor via HTTP/WebSocket e renderiza o resultado em canvases e listas de DOM virtualizadas. **Não existe API oficial de scraping**. Duas técnicas viáveis funcionam entre fornecedores.

## Quando você vir isso

- URL como `app.<vendor>.com/view?r=<token>`, `public.<vendor>.com/views/<workbook>/<sheet>`, `<host>/public/dashboard/<uuid>`, `lookerstudio.google.com/embed/reporting/<id>`, ou a página pai contém um `<iframe>` apontando para uma URL desse tipo
- Código-fonte quase vazio + um único ponto de montagem `<div>` + um bundle JS grande vindo de uma CDN pertencente ao fornecedor de BI
- O DOM tem contêineres visuais identificáveis por ARIA: `role="group"` com `aria-label="<report-or-visual-name>"`, classes como `*-slicer`, `*-card`, `*-visual`, `.slicerText`, `.visual-container`
- Após a hidratação, a página faz POST para `/querydata`, `/render-tooltip-server`, `/api/v1/query`, `/dataset/query` ou um endpoint nomeado pelo fornecedor, e a resposta é um blob binário ou JSON compacto (não linhas legíveis por humanos)
- Frequentemente um elemento `<canvas>` desenha o gráfico em vez de elementos HTML

## Como funciona

O runtime de BI baixa uma **definição de relatório** (visuais, layout, queries) uma vez e depois dispara requisições de query para cada visual. O frontend nunca serializa os dados em HTML — ele desenha em canvases e virtualiza listas. Duas consequências:

1. O conjunto completo de dados **nunca está presente no DOM de uma só vez**. Apenas a fatia atualmente visível na rolagem é renderizada.
2. As respostas de query usam **formatos compactos e tipados** para minimizar bytes — valores repetidos são codificados em dicionário, datas são números epoch, números podem vir marcados com discriminadores de tipo.

## Duas técnicas

### (a) Interceptar a resposta estruturada da query (preferida quando viável)

Muito mais barata e precisa do que fazer scraping do DOM. Conduza um navegador real até o dashboard, registre um listener de rede no endpoint de query da visualização e faça parse da resposta estruturada.

```python
from playwright.sync_api import sync_playwright
import json

QUERY_PATH_HINT = "querydata"  # adjust per vendor: "querydata", "render-tooltip-server", "/api/v1/query"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    captured: list[dict] = []
    def on_response(resp):
        if QUERY_PATH_HINT in resp.url and resp.request.method == "POST":
            try:
                captured.append({"url": resp.url, "body": resp.json()})
            except Exception:
                captured.append({"url": resp.url, "text": resp.text()[:50000]})
    page.on("response", on_response)

    page.goto(DASHBOARD_URL, wait_until="networkidle")
    # Optionally interact: click slicers, change filters — each triggers a new query
    page.wait_for_timeout(3000)
    browser.close()
```

O payload capturado é a fonte da verdade. Decodifique-o de acordo com o formato de transporte do fornecedor — veja "Formatos de transporte (wire formats)" abaixo.

### (b) Scrape do DOM com tratamento de virtual-scroll (quando não existir resposta de query utilizável)

Quando a visualização é renderizada em canvas (sem dado algum no DOM), o caminho de interceptação é sua única opção. Quando a visualização é uma **lista** virtualizada (o DOM existe, mas só para linhas visíveis), você pode rolar a lista para carregar cada linha e lê-las.

A parte menos óbvia: a rolagem acontece dentro de um **elemento interno específico** sobre o qual o runtime faz virtualização, e não na página nem no contêiner visual. Procure classes como `.scrollbar-inner`, `.scroll-content`, `.virtual-scroll`, `[data-virtuoso-scroller="true"]`.

```python
SCROLL_TARGET = ".scrollbar-inner .scroll-content"  # vendor-dependent
rows: list[str] = []
seen = set()
while True:
    page.evaluate(f"document.querySelector('{SCROLL_TARGET}').scrollTop += 600")
    page.wait_for_timeout(150)
    visible = page.eval_on_selector_all(".slicerText", "els => els.map(e => e.textContent)")
    new = [v for v in visible if v not in seen]
    if not new:
        break
    for v in new:
        seen.add(v)
        rows.append(v)
```

Pare quando rolar por várias iterações não trouxer nenhuma linha nova. Essa abordagem é frágil diante de atualizações do fornecedor — o caminho de interceptação (a) é preferido quando disponível.

## Formatos de transporte (wire formats)

Cada fornecedor codifica a resposta de um jeito diferente. Prepare-se para escrever um pequeno decodificador.

**Microsoft Power BI (DSR — Data Set Result):**
- O body da resposta tem arrays aninhados `results[*].result.data.dsr.DS[*].PH[*].DM0[]`
- Cada `DM0[i]` é uma linha codificada com `C` (valores das colunas), `R` (máscara de repetição), `Ø` (máscara de nulo)
- Os tipos das colunas são declarados em `descriptor.Select` — `1`=string, `2`=currency, `3`=float, `7`=datetime (epoch ms), `13`=decimal com sufixo literal `D`
- Codificação de repetição: quando `C` está ausente ou `R` indica "reutilizar anterior", volte para a linha anterior para obter o valor

**Tableau:** renderização server-side com híbrido HTML/JSON; respostas de query incluem árvores `secondaryInfo.presModelMap`. A API pública de visualização do Tableau é documentada o suficiente para existirem bibliotecas dedicadas (`tableauscraper`, `TableauScraper`), que geralmente valem mais a pena do que implementar tudo do zero. **Playbook completo do Tableau (bootstrapSession + repasse de sessão para tableauscraper + enumeração de filtros): `tableau-public.md`.**

**Looker Studio / Metabase / Superset:** o formato de dashboard público tende a ser JSON mais direto (`{"rows": [{"col0": ..., "col1": ...}, ...], "cols": [...]}`). A decodificação costuma ser trivial depois que você encontra o endpoint certo.

Se você se pegar fazendo engenharia reversa do DSR do Power BI do zero, procure primeiro por `python-powerbiclient`, `pbi-tools` ou parsers da comunidade; o formato é chato o bastante para a maioria dos scrapers já ter publicado seu decodificador.

## Embeds sem autenticação

Dashboards públicos/compartilhados geralmente não exigem autenticação — o token de embed na URL (`?r=`, `?token=`, `?share=`) é a credencial, assinada no momento da publicação. Trate-o como uma chave de API de longa duração:

- Ele não rotaciona a menos que o dono do dashboard gere novamente o link de compartilhamento
- Funciona de qualquer IP; sem restrição de Referer / Origin na maioria dos casos
- Alguns fornecedores restringem por domínio quando o dashboard é "embarcado em" em vez de "compartilhado por link" — verifique chamando a URL do embed diretamente com curl e vendo se você recebe um shell HTML de volta

## Pegadinhas

- **Visuais somente em canvas não têm DOM raspável algum.** Se `document.querySelectorAll(".some-row")` retorna zero no devtools enquanto o gráfico mostra visivelmente centenas de pontos, os dados estão em um canvas. O único caminho é interceptar a resposta da query.
- **Dropdowns de slicer / filtro carregam sob demanda via virtual scroll.** Um dropdown mostrando "2 of 142" itens terá apenas 2 no DOM. Abra o dropdown, role seu alvo interno de virtualização e acumule.
- **Endpoints de query aceitam tokens de continuação stateful.** Se você reproduzir literalmente um body de POST capturado, pode receber 400 ou um snapshot obsoleto — o body frequentemente contém um ID de query vinculado à sessão. Capture novamente em cada execução, não fixe payloads entre dias.
- **Os bodies de resposta podem ter de 10 a 100 MB** para os dados completos de um dashboard. Decodifique de forma incremental; não carregue o JSON inteiro em um único dict Python se a memória estiver apertada.
- **Colunas de data: milissegundos epoch, mas às vezes deslocados para um epoch do fornecedor.** Alguns produtos de BI emitem datas como "dias desde 1899-12-30" (epoch do Excel) ou similar. Valide contra uma data conhecida na interface visível antes de confiar na decodificação em massa.
- **O mesmo dashboard pode renderizar diferente em tamanhos de viewport diferentes** (layout responsivo). Ao usar a técnica (b), defina um `viewport={"width": 1920, "height": 1080}` fixo para tornar as rolagens previsíveis.
- **Rate limits são reais, mas não documentados.** Bombardeios no endpoint de query tipicamente disparam 429s depois de algumas centenas de requisições/minuto. Limite para ~1 query/seg por padrão.

## Relacionados

- `spa-frameworks.md` — a página externa do dashboard é uma SPA; encontrar o endpoint de query segue o mesmo fluxo
- `../browser-automation/browser-techniques.md` — quando você precisa de um navegador real para inicializar o embed e capturar respostas
- `../discovery/har-driven-workflow.md` — capturar o endpoint de query e o formato de resposta de uma sessão real
- `graphql.md` — alguns fornecedores de BI usam GraphQL como transporte de query; o playbook de lá se aplica
