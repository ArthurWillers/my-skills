# Decodificadores de erros

Tabela sintoma → causa → correção para respostas não óbvias. Quando uma coleta falhar de um jeito que não bate com o clássico 403/429/500, procure o sintoma aqui antes de chutar.

## HTTP 421 Misdirected Request

**Sintoma:** O alvo retorna `HTTP 421 Misdirected Request` sem uma mensagem de erro clara.

**Causa:** Incompatibilidade de TLS / SNI / certificado. A CDN do alvo recebeu uma requisição para um hostname que ela não serve na conexão usada. Dois cenários típicos:

1. **HTTP/2 connection coalescing** — seu cliente HTTP reutilizou uma conexão que a CDN considera obsoleta ou pertencente a outro hostname.
2. **O proxy rotacionou IPs no meio da sessão** — sua requisição anterior passou por Tóquio, esta por Frankfurt, e a CDN do alvo não serve conteúdo entre regiões diferentes por motivos de segurança ou contratuais.

**Correção:**
- Se estiver usando proxy: fixe uma sessão sticky ANTES do primeiro handshake TLS. Veja `../networking/proxy-zyte.md`.
- Se estiver usando HTTP/2: force HTTP/1.1 para o host afetado (no `curl_cffi`, defina `default_headers={"Connection": "close"}`).
- Se acontecer de forma consistente: garanta que a região do seu proxy corresponda à geolocalização esperada pelo alvo.

## HTTP 200 + página de "Error" em HTML

**Sintoma:** Status `200 OK`, mas o corpo da resposta é uma página de erro (frequentemente intitulada "Error" ou "Application Error").

**Causa:** Rejeição no servidor sem o status HTTP adequado. O handler capturou uma exceção (sessão inválida, token CSRF expirado, `Referer` ausente, navegação com estado pulada) e retornou um template genérico de erro em vez de um 4xx/5xx.

**Detecção:**
```python
from bs4 import BeautifulSoup

def is_silent_error(html: str) -> bool:
    soup = BeautifulSoup(html, "html.parser")
    title = (soup.title.string if soup.title else "").strip().lower()
    if title in ("error", "application error", "exception"):
        return True
    if soup.find("div", id=lambda x: x and "ErrorPanel" in (x or "")):
        return True
    return "aspxerrorpath" in html.lower()[:5000]
```

**Correção:** Reinicie a sequência completa de navegação. Causas raiz comuns:
- Cookie de sessão expirado
- VIEWSTATE / EVENTVALIDATION obsoleto
- Header `Referer` ausente
- Tentativa de buscar uma página de detalhes com estado (ID numérico) sem passar pelo fluxo de busca
- O ID interno com estado pertence a uma sessão anterior — refaça a busca e colete novamente

Veja `../site-patterns/legacy-cms.md` e `../site-patterns/aspnet-webforms.md` para contexto específico de cada stack.

## HTTP 503 com `x-crawlera-error: internal_server_error`

**Sintoma:** Através do proxy Zyte, o alvo responde 503 com o header `x-crawlera-error: internal_server_error`. O corpo da resposta vem vazio.

**Causa:** A Zyte não conseguiu alocar um IP de saída na região solicitada. Ou o pool está esgotado momentaneamente, seu plano não cobre aquela geolocalização, ou `X-Crawlera-Region` tem um valor inválido.

**Correção:**
- Verifique se `X-Crawlera-Region` é um código de país ISO 3166 alpha-2 válido em maiúsculas (ex.: `AU`, `US`, `DE`).
- Confirme no painel se seu plano da Zyte cobre essa geolocalização.
- Tente novamente — o pool pode ser reabastecido em segundos.

Veja `../networking/proxy-zyte.md` para o decodificador completo.

## HTTP 503 com `x-crawlera-error: bad_session_id`

**Sintoma:** 503 vindo da Zyte, header `x-crawlera-error: bad_session_id`.

**Causa:** Seu ID de sessão sticky expirou ou nunca existiu (sessões têm limite de TTL, padrão de ~30 min).

**Correção:** Descarte o SID obsoleto, envie `X-Crawlera-Session: create` novamente para obter um novo e reinicie a navegação. Cookies antigos de sessão no alvo também podem estar inválidos — limpe-os.

## HTTP 407 Proxy Authentication Required

**Sintoma:** O proxy retorna 407.

**Causa:** Credenciais incorretas na URL do proxy.

**Correção:** Verifique o formato de usuário/senha do seu provedor. Armadilhas comuns:
- O usuário pode precisar de um sufixo (`user-session-12345`, `user-country-AU`, etc.) dependendo do provedor
- A senha pode conter caracteres especiais de URL (`/`, `@`, `:`) e precisar de codificação (URL encoding)
- Verifique se a variável de ambiente literal `PROXY_URL` está carregada corretamente (não vazia e não apontando para o endpoint errado)

## HTTP 429 com `Retry-After` vazio

**Sintoma:** 429 Too Many Requests, sem header `Retry-After`.

**Causa:** O rate-limit do alvo foi acionado, mas ele não expõe o tempo de espera.

**Correção:** Trate como retentativa com backoff exponencial: 5s, 15s, 30s, 60s e depois desista. Se você bater nisso repetidamente:
- Reduza a concorrência
- Adicione `random.uniform(0.3, 0.8)` de pausa entre requisições sequenciais
- Rotacione a sessão sticky para forçar um IP de saída diferente

## Timeout de conexão (nenhuma resposta)

**Sintoma:** `curl: (28) Operation timed out` ou `requests.Timeout` em Python.

**Causas (em ordem de probabilidade):**
1. **Geo-block:** Seu IP não está em um país aceito pelo alvo. Costuma coincidir com "o site funciona normal no navegador quando você está no país X, mas falha em qualquer outro lugar".
2. **Banimento de IP:** Seu IP foi bloqueado pelo WAF do alvo. Diferente de rate-limit — normalmente retorna conexão recusada ou timeout silencioso em vez de 403.
3. **Problema de rede:** Sua saída de rede (egress) está quebrada (raro em infraestrutura normal).

**Como diferenciar:**
```bash
# Test 1: can you reach the host at all?
curl -v --max-time 10 https://target.example.com/  # if "Connecting to ..." stalls, network issue

# Test 2: does it work from a different IP?
curl -v --max-time 10 https://target.example.com/ --proxy <known-good-proxy>
```

Se funcionar com o proxy e falhar direto: geo-block ou banimento de IP. Use um proxy.
Se com o proxy TAMBÉM der timeout: o alvo está fora do ar, ou o egress do seu proxy também está ruim.

## HTTP 403 com corpo HTML da Cloudflare

**Sintoma:** 403, o corpo da resposta contém "Cloudflare" / "checking your browser" / header `cf-ray:`.

**Causa:** A detecção de bots da Cloudflare rejeitou seu cliente. Mais comum na camada de fingerprint TLS (JA3/JA4).

**Correção:**
1. Troque `requests` por `curl_cffi` com `impersonate="chrome"` (veja `browser-impersonation.md`)
2. Se continuar 403: tente o perfil de personificação `safari17_0` ou `firefox121`
3. Se continuar 403: proxy residencial necessário
4. Se continuar 403: a Cloudflare tem um challenge JS → precisa de um navegador headful (veja `../browser-automation/`)

## HTTP 403 com corpo da resposta mencionando "your IP"

**Sintoma:** 403, o texto do corpo faz referência ao IP do usuário ou a "your network".

**Causa:** Banimento no nível de IP — faixa de IP de datacenter bloqueada, ou IP específico queimado por rajadas anteriores.

**Correção:** Mude para proxy residencial. Proxies de datacenter costumam ter o mesmo destino. Veja `../networking/proxy-zyte.md`.

## Aura `aura:fwuidNotFound` / `ClientOutOfSync`

**Sintoma:** O endpoint Salesforce Aura retorna `{"actions": [{"state": "INCOMPLETE", "error": [{"exceptionType": "aura:ClientOutOfSync"}]}]}`.

**Causa:** O `fwuid` fixado no código não corresponde mais à versão do framework Salesforce implantada (a Salesforce atualiza orgs automaticamente a cada poucas semanas).

**Correção:** Busque novamente o `fwuid` em uma página ativa. Veja `../site-patterns/salesforce-experience-cloud.md`.

## Corpo da resposta é HTML quando JSON era esperado

**Sintoma:** Você enviou um POST para um endpoint JSON e recebeu HTML de volta.

**Causa:** Uma das opções:
- Sessão expirada — o servidor redirecionou para o login (muitas vezes com um 302 seguido silenciosamente pelo seu cliente)
- URL de endpoint errada (erro de digitação)
- Header de autenticação ausente
- O alvo colocou no ar uma página de manutenção

**Correção:** Inspecione os primeiros 1000 caracteres do corpo:
- `<html...><head><title>Login...` → reautentique
- `<html...><head><title>Maintenance...` → aguarde
- HTML com a mesma estrutura da página inicial → endpoint errado
- Corpo vazio ou lixo → verifique headers/codificação

## A resposta contém dados, mas `len(records) == 0`

**Sintoma:** A API retornou 200 com JSON válido, mas `records` está vazio. A mesma requisição no navegador retorna dados.

**Causas:**
- Header obrigatório ausente (muito frequentemente `Referer` ou `Origin`)
- Cookie obrigatório ausente, definido por um carregamento de página anterior
- Padrões de filtro diferentes aplicados — sua requisição filtra implicitamente para "apenas hoje" em vez da visualização do usuário
- Bug no servidor em que um resultado vazio é retornado para requisições não autenticadas sem erro

**Correção:** Compare (diff) os headers/cookies da sua requisição com a requisição real do navegador (arquivo HAR). A menor peça faltante costuma ser a causa.

## Relacionados

- `ban-detection.md` — fluxograma mais amplo de diagnóstico
- `../networking/proxy-zyte.md` — semântica de erros específica da Zyte
- `../site-patterns/legacy-cms.md` — aprofundamento em "200 + Error"
- `../site-patterns/aspnet-webforms.md` — rejeições de VIEWSTATE / EVENTVALIDATION
