# Anti-bot

**Escopo:** Contornar proteções na camada HTTP / TLS. CAPTCHAs, fingerprinting, rate limits, diagnóstico de ban.

Quando `requests` funcionar normalmente, pule esta pasta. Quando retornar 403, Cloudflare challenge ou qualquer coisa com cara de detecção, comece por aqui.

## Ordem de escalonamento

1. Headers realistas (Referer, sec-ch-ua, User-Agent) — veja `error-decoders.md`
2. Impersonação de fingerprint TLS/HTTP (`curl_cffi`, ou os mais rápidos `primp`/`rnet`) — veja `browser-impersonation.md`, `tls-http-clients.md`
3. **Identifique o vendor e se é um bloqueio de WAF/IP ou um JS challenge** — veja `anti-bot-vendors.md`, `ban-detection.md`
4. Navegador stealth real para JS challenges (`patchright` / `camoufox` / `nodriver`) — veja `modern-stealth-browsers.md`
5. Solver de CAPTCHA/token se for um CAPTCHA (Turnstile/DataDome/reCAPTCHA) — veja `captcha-solvers.md`
6. Sonde brechas de proteção antes de escalonar para soluções pagas (variantes de sufixo/formato, rotas irmãs, outros hosts, feeds, exports) — veja `protection-gaps.md`
7. Managed unblocker para as barreiras mais difíceis (Zyte API / Web Unlocker) — veja `../networking/proxy-providers.md`

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `tls-http-clients.md` | O panorama de clientes de impersonação em 2026: `curl_cffi` (perfis + aliases genéricos), `primp`, `rnet`, `tls-client`, nota sobre HTTP/3. Quando usar cada um. |
| `browser-impersonation.md` | Aprofundamento em `curl_cffi`: TLS fingerprinting (JA3/JA4), perfis `impersonate` (use os aliases `chrome`/`safari`/`firefox`, não versões antigas fixadas), alternativas. |
| `modern-stealth-browsers.md` | `nodriver` vs `patchright` vs `camoufox` vs `botasaurus`; o vazamento `Runtime.enable` do CDP; validação com CreepJS; sinais comportamentais. |
| `anti-bot-vendors.md` | Matriz de detecção por vendor (Cloudflare/DataDome/Akamai/Kasada/PerimeterX/F5) + bypass por vendor; o diagnóstico de bloqueio WAF vs JS challenge. |
| `ban-detection.md` | Diagnostique POR QUE você foi bloqueado antes de tentar contornar. Árvore de decisão para 403/429/Cloudflare/CAPTCHA/IP-ban. |
| `error-decoders.md` | Tabela sintoma → causa → correção para respostas não óbvias: HTTP 421 Misdirected, `200 OK + página de erro`, headers de erro específicos de provedores. |
| `protection-gaps.md` | Superfícies não cobertas pelas regras de anti-bot: variantes de sufixo/formato (`.js` primeiro; `.rss`/`.json` onde o site publica), XHRs irmãos, outros hosts e versões de API, feeds, exports. Um probe executável (evidência em JSONL, detecção de challenge por vendor, checagem de robots.txt) para rodar antes do escalonamento pago, mais a regra de aprovação: rotas intencionalmente públicas estão liberadas, não intencionais exigem aprovação, e origin bypass é limite rígido. |
| `captcha-solvers.md` | Identificação do tipo de CAPTCHA, tabelas de compatibilidade para CapSolver / 2Captcha (incl. Turnstile / DataDome / AWS-WAF), código de integração, preços de 2026. |
