# Peculiaridades de CMS legado

Um apanhado de peculiaridades compartilhadas por plataformas web corporativas legadas (ASP.NET WebForms, ASP clássico, ColdFusion, JSP/Struts, CMSes corporativos antigos em PHP). Quando você encontrar qualquer uma delas, reconheça rápido — elas compartilham padrões que confundem ferramentas projetadas para APIs modernas.

Para ASP.NET WebForms especificamente, consulte `aspnet-webforms.md` — este arquivo cobre comportamentos transversais entre plataformas.

## "HTTP 200 + Error" — falhas silenciosas

CMSes legados frequentemente retornam `HTTP 200 OK` com uma página de erro no body em vez de usar um código de status adequado. Sintomas:

- `<title>Error</title>` ou `<title>Application Error</title>`
- Um `<div id="ErrorPanel">`, `<div class="error-page">` ou similar
- URL mudou para `/Error.aspx`, `/error.cfm`, `/exception.jsp`
- Body contém stack traces, "An error occurred" ou "Object reference not set"

**Helper de detecção (funciona na maioria das stacks legadas):**

```python
from bs4 import BeautifulSoup

def is_silent_error(response_text: str) -> bool:
    soup = BeautifulSoup(response_text, "html.parser")
    title = (soup.title.string if soup.title else "").strip().lower()
    if title in ("error", "application error", "exception"):
        return True
    for selector in ["#ErrorPanel", ".error-page", ".exception-page", "#cf_error"]:
        if soup.select_one(selector):
            return True
    body = response_text[:5000].lower()
    return any(s in body for s in ["aspxerrorpath", "cfdiagnostics", "applicationexception"])
```

Chame isso depois de cada etapa de navegação. Nunca confie apenas no 200.

## IDs numéricos vinculados à sessão

Quando uma página de detalhe é acessada via `?Id=12345` ou `?recordKey=98765`, esses IDs numéricos frequentemente têm **escopo restrito à sessão que os gerou**. Sintomas quando um ID é reutilizado a frio:

- 200 OK + página de erro (o mais comum)
- Redirect 302 para a página inicial
- 404, mas com o mesmo template genérico de erro

**Implicação para scraping:** não persista esses IDs entre execuções. Sempre refaça a busca a partir do ponto de entrada e colete IDs novos.

Plataformas afetadas incluem:
- Salesforce (`Id` como `a0FMp000003MGFhMAO` — globalmente único, mas validado por ACL)
- Apps ASP.NET WebForms com estado vinculado ao VIEWSTATE
- Apps Java/Struts usando `formToken`
- Apps ColdFusion com fixação de sessão por CFID/CFTOKEN

## Tokens CSRF / anti-forgery

Stacks legadas espalham tokens CSRF sob nomes diferentes. Alguns que você vai encontrar:

- ASP.NET: `__EVENTVALIDATION`, `__VIEWSTATEGENERATOR`, às vezes `ctl00$CSRFToken`
- Spring MVC: cookie `_csrf` ou `CSRF-TOKEN` + header `X-CSRF-TOKEN`
- ColdFusion: campo oculto `csrfToken`, às vezes parâmetro na URL
- Struts: campo oculto `struts.token`, com nome fixo por constante
- Customizado simples: `__RequestVerificationToken`, `authenticity_token`

Sempre reenvie **todos** os inputs ocultos da resposta anterior — não filtre apenas pelos campos que você acha que entende. A validação de token frequentemente combina múltiplos campos.

## Endpoints que verificam Referer

Muitas páginas de detalhe legadas exigem que o header `Referer` corresponda a uma página esperada. GETs de detalhe retornam a página de erro se `Referer` estiver ausente, mesmo quando os cookies são válidos.

```python
headers = {
    "Referer": "https://app.example.com/Results.aspx",
    ...
}
```

Isso é independente de tokens CSRF — é uma verificação adicional.

## Navegação stateful: não dá para pular etapas

Algumas páginas só são acessíveis por uma sequência específica:

```
Login → Choose Tenant → Pick Module → Search → Results → Detail
```

Pular direto para "Detail" com uma URL conhecida falha silenciosamente porque a etapa 2 define estado de sessão no servidor que a etapa 5 espera. Sempre reproduza a sequência completa.

**Receita orientada a HAR:**
1. Capture um HAR completo do usuário navegando do login até a página alvo
2. Identifique todas as requisições que não são assets (`.aspx`, `.cfm`, `.jsp`, endpoints JSON)
3. Reproduza-as em ordem, levando cookies + campos ocultos de formulário adiante
4. Compare suas respostas com as respostas do HAR em cada etapa

## IP de saída vinculado ao cookie

Quando o app emite um cookie de sessão vinculado ao endereço IP do cliente, trocar de IP no meio da sessão invalida o cookie. O app responde com a página de erro ou redireciona para o login.

**Implicação para proxies:** você PRECISA usar uma sessão de proxy sticky (veja `../networking/proxy-zyte.md`). Rotacionar IPs por requisição quebra apps legados.

## Payloads encodados em todo lugar

Stacks legadas tendem a fazer URL-encode agressivamente, às vezes em dobro. Quando você vê `%2520` (que é `%20` re-encodado), tem um valor duplamente encodado. Ao montar formulários:

```python
from urllib.parse import quote

# Safe single-encoding
form_data = {"field": "value with spaces"}  # requests will encode once
```

Se você estiver montando a URL manualmente, faça o encode de cada componente uma vez e deixe a biblioteca HTTP cuidar do resto. Evite `quote(quote(value))`.

## IDs de controle dinâmicos

Plataformas renderizadas no servidor geram IDs como `ctl04`, `ctl09`, `dnn_ctr1234_Main`, `_ngcontent_c0` (Angular SSR imitando esse padrão). Eles podem mudar entre implantações do mesmo template e, às vezes, entre carregamentos de página.

**Regra:** encontre inputs por correspondência parcial do nome, nunca exata:

```python
# Bad: brittle to template changes
session.post(url, data={"ctl00$ctl04$DateBox": "01/01/2024"})

# Good: discover the actual name from the DOM
from_field = next(
    inp["name"] for inp in soup.find_all("input")
    if "DateBox" in (inp.get("name") or "")
)
session.post(url, data={from_field: "01/01/2024"})
```

## Formatos de data invertidos

Muitos sistemas legados usam `dd/mm/yyyy` (estilo UK/AU/NZ) independentemente das configurações de locale. Quando você envia `2024-01-15` (ISO) no POST e recebe a página de erro, tente `15/01/2024`. O formato de transporte quase nunca corresponde ao que APIs JSON usariam.

## Relacionados

- `aspnet-webforms.md` — especificidades do sabor ASP.NET (VIEWSTATE, `__doPostBack`)
- `../networking/proxy-zyte.md` — sessão sticky é obrigatória para esses sites
- `../anti-bot/error-decoders.md` — tabela decodificadora de sintomas de resposta
