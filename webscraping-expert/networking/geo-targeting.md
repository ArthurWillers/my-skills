# Geo-targeting

Alguns alvos só entregam conteúdo para países específicos. Seu IP doméstico recebe timeouts, 403s ou uma página de erro de CDN. A correção é usar um proxy com um IP de saída no país certo.

## Como reconhecer um geo-block

| Sintoma | Provavelmente geo-block |
|---|---|
| Navegador funciona a partir do país X, todos os clientes dão timeout a partir do país Y | ✅ Muito provável |
| `curl --max-time 10 https://target.com` trava indefinidamente (sem conexão TCP) | ✅ Provável (também pode ser banimento rígido de IP) |
| HTTP 451 Unavailable For Legal Reasons | ✅ Confirmado |
| HTTP 421 Misdirected Request passando por um proxy fora do país-alvo | ✅ Provável — o roteamento TLS rejeita tráfego não doméstico |
| O corpo da resposta diz "this content is not available in your region" | ✅ Confirmado |
| 503 do seu proxy com `x-crawlera-error: internal_server_error` | ❓ Seu proxy não consegue alocar IP de saída na região-alvo |

Como confirmar: tente a mesma requisição por um proxy localizado no país-alvo. Se funcionar, geo-block confirmado.

## Definir o país de saída

O mecanismo varia conforme o provedor:

| Provedor | Como fazer |
|---|---|
| **Zyte** | Header `X-Crawlera-Region: <ISO_alpha-2_uppercase>` (ex.: `AU`, `DE`, `US`) |
| Bright Data | Sufixo no username `-country-<code>` (minúsculas, ex.: `-country-au`) |
| Oxylabs | Sufixo no username `_country-<code>` (maiúsculas) |
| Smartproxy | Sufixo no username `-country-<code>` (minúsculas) |
| Webshare | Hostname do endpoint por país (`us.p.webshare.io`, `de.p.webshare.io`, …) |

Para o Zyte especificamente (o padrão), veja `proxy-zyte.md`.

## Combinar com sticky session

Fixação geográfica e sticky session costumam ser combinadas. Sem uma sticky session, seu proxy pode rotacionar para um país diferente no meio da sessão, mesmo que você tenha definido o país no início da sessão.

```python
# Zyte: both at once
sticky = {
    "X-Crawlera-Session": "create",
    "X-Crawlera-Region": "AU",
}
```

Após a primeira requisição, capture o ID da sessão e continue enviando **ambos** os headers nas requisições seguintes.

## Múltiplos países

Se você precisar coletar dados restritos a diferentes países (ex.: páginas de preços regionais), abra uma sticky session separada por país:

```python
sessions = {}
for country in ["AU", "NZ", "GB"]:
    s = curl_cffi.Session()
    r = s.get(BASE, headers={"X-Crawlera-Session": "create", "X-Crawlera-Region": country}, ...)
    sid = r.headers.get("X-Crawlera-Session", "")
    sessions[country] = {"session": s, "headers": {"X-Crawlera-Session": sid, "X-Crawlera-Region": country}}
```

Cada sessão tem seu próprio IP de saída em seu respectivo país. Use a sessão certa para cada requisição.

## Nota sobre custo

Proxies residential em regiões menos comuns (alguns países da África ou do Pacífico) custam mais do que pools de US/EU/AU/UK. Verifique a tabela de preços por região do seu provedor antes de se comprometer com scraping específico por país em volume.

## Relacionados

- `proxy-zyte.md` — playbook completo do Zyte (provedor padrão)
- `sticky-sessions.md` — combine geo-pin com sticky para roteamento estável
- `../anti-bot/error-decoders.md` — distinguir geo-block de IP-ban e de rate limit
