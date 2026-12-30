# Técnico

## Rastreabilidade
- `robots.txt` na raiz: existe, sintaxe válida, não bloqueia CSS/JS/
  imagem que a página precisa pra renderizar, declara `Sitemap:`.
- Bloquear área privada/admin é certo; bloquear recurso de renderização
  faz o buscador ver página quebrada.
- Página importante a no máximo 3 cliques da home.
- Conteúdo crítico não pode depender de JS pra existir no HTML.
- Orçamento de crawl só é assunto em site com dezenas de milhares de
  URL. Blog pessoal: ignore, foque qualidade e canonical.
- `Crawl-delay` o Google ignora; não apresente como controle.
- Se o site começar a responder 403/503 no meio da auditoria, pare,
  espere e tente uma vez devagar. Nunca contorne bloqueio trocando
  user-agent ou proxy. Métrica tirada de página de desafio é lixo:
  descarte e reporte parcial.

## Indexabilidade
- `noindex` só onde é intencional (busca interna, rascunho, admin).
  `noindex` acidental em página importante é o erro nº 1.
- Canonical autorreferente em toda página indexável, URL absoluta,
  consistente entre template, sitemap e links internos.
- Sitemap: só URL canônica, indexável, status 200. `lastmod` real —
  data igual em tudo ou data futura destrói a confiança no campo.
  Limite de 50 mil URL / 50 MB por arquivo; acima disso, índice.
- Redirect: cadeia curta, destino final 200, sem loop, HTTP→HTTPS em
  um salto. Página removida de verdade é 410 ou 404 honesto, não
  redirect pra home.

## URL
- Curta, minúscula, hífen, descritiva: `/projetos/confeita/`.
- Sem parâmetro pra conteúdo, sem id numérico pelado, sem underscore.
- Trailing slash consistente com o canonical.

## Segurança e HTTPS
- Tudo HTTPS, sem mixed content. HSTS quando o servidor é teu.
- Header básico: `X-Content-Type-Options: nosniff`. Isso é higiene,
  não "sinal de ranking" — não venda como tal.

## Mobile
- Viewport `width=device-width, initial-scale=1`.
- Alvo de toque confortável, fonte legível sem zoom, nada cortado
  na horizontal. Mobile é a versão que o Google indexa primeiro.

## Renderização
- Title, meta, canonical, JSON-LD e conteúdo principal no HTML
  servido, não injetados depois por script.
- HTML gigante com base64 inline empurra conteúdo pra fora do que o
  crawler lê. Imagem é arquivo, não data URI.

## On-page
- Title único, assunto no começo, marca no fim quando ajuda a
  distinguir. ~50–60 caracteres é régua de lint, não limite.
- Meta description única, fiel ao conteúdo, ~150–160 de régua. O
  Google pode trocar pelo trecho que responde a busca; isso é normal.
- Um H1 descritivo; hierarquia sem pular nível; heading genérico
  ("Bem-vindo") não descreve nada.
- Link interno com texto que diz o destino. "Clique aqui" e "leia
  mais" não dizem.
- `lang` no `<html>` igual ao idioma real da página.

## Descoberta
- RSS/Atom linkado no `<head>` com `rel="alternate"`.
- llms.txt opcional e experimental; se existir, confira se não
  contradiz o site. Nunca acima do básico.
- IndexNow só faz sentido onde o buscador suporta e há publicação
  frequente; blog pessoal pode ignorar.
