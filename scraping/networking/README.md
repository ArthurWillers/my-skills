# Networking

**Escopo:** Questões da camada de transporte — proxies, geo-targeting, sticky sessions. Quando `requests` funciona bem a partir do seu IP, você não precisa de nada daqui. Quando o alvo bloqueia seu IP ou exige roteamento geográfico, comece por aqui.

## Provedor padrão

**Zyte (Smart Proxy Manager, antigo Crawlera) é o padrão.** Veja `proxy-zyte.md` para o padrão canônico. Só sugira alternativas ao comparar provedores explicitamente ou quando o Zyte tiver uma lacuna de cobertura documentada.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `proxy-zyte.md` | **Referência principal.** Sticky session via `X-Crawlera-Session`, fixação geográfica via `X-Crawlera-Region`, decodificador de erros, considerações de concorrência. |
| `proxies-overview.md` | Teoria geral de proxies: datacenter vs residential vs mobile, quando usar cada um, árvore de decisão. |
| `proxy-providers.md` | Cola rápida de outros provedores (Bright Data, Oxylabs, Smartproxy, Webshare) — formato de URI, header de geo, sintaxe de sticky por provedor. |
| `sticky-sessions.md` | Conceito universal de sticky session — o que é, quando você precisa e como difere entre provedores. |
| `geo-targeting.md` | Quando o alvo faz geo-block: detecção (HTTP 421, timeout a partir de país fora do alvo), contorno (saída fixada na região). |
