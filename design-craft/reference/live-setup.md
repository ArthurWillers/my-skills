Configuração única do projeto para o modo live. Carregado a partir de [live.md](live.md) apenas quando o boot reporta `config_missing` ou `config_invalid`, quando `configDrift` precisa ser tratado ou quando a config não tem `cspChecked`.

## Escrever a config

Crie `.impeccable/live/config.json` (ou o `path` reportado pelo boot):

```json
{
  "files": ["<path-or-glob>", "<path-or-glob>", ...],
  "exclude": ["<optional-glob>", ...],
  "insertBefore": "</body>",
  "commentSyntax": "html",
  "cspChecked": true
}
```

`files` lista caminhos literais ou globs dos arquivos HTML que o navegador realmente carrega (versionados ou gerados; `live-wrap` protege arquivos gerados separadamente). `exclude` (opcional) omite correspondências como templates de e-mail ou fixtures. `cspChecked` registra que a detecção de CSP já rodou. Caminhos excluídos de forma fixa (`**/node_modules/**`, `**/.git/**`) não podem ser sobrescritos. A sintaxe de glob usa barras normais relativas à raiz do projeto (`**` qualquer segmento, `*` dentro de um segmento, `?` um caractere).

| Framework | `files` | `insertBefore` | `commentSyntax` |
|-----------|---------|----------------|-----------------|
| SPA com shell único (Vite / React / HTML simples) | `["index.html"]` | `</body>` | `html` |
| Next.js (App Router) | `["app/layout.tsx"]` | `</body>` | `jsx` |
| Next.js (Pages) | `["pages/_document.tsx"]` | `</body>` | `jsx` |
| Nuxt | `["app.vue"]` | `</body>` | `html` |
| Svelte / SvelteKit | `["src/app.html"]` | `</body>` | `html` |
| TanStack Router (SPA, Vite) | `["index.html"]` | `</body>` | `html` |
| TanStack Start (SSR) | `["src/routes/__root.tsx"]` | `<Scripts` | `jsx` |
| Astro | `[" <root layout .astro>"]` | `</body>` | `html` |
| Multipágina (HTML separado por rota) | `["public/**/*.html"]` glob sobre o diretório servido | `</body>` | `html` |

Escolha uma âncora presente em todos os arquivos correspondidos (`</body>` ou `insertAfter`). Prefira globs para sites multipágina. Para páginas geradas, rode `/design-craft live` novamente após rebuilds (o accept persiste na fonte real via fallback).

**Adaptadores de framework (autodetectados).** Toda injeção é registrada em `.impeccable/live/inject-journal.json` para que chamadas seguintes de inject ou remove limpem artefatos obsoletos. Para shells SSR (SvelteKit, Nuxt, TanStack Start), `impeccable live-inject` roteia automaticamente para um adaptador exclusivo de dev (componente raiz `+layout.svelte`, plugin `.client.ts` ou `ImpeccableLiveRoot` em `__root`); `files` permanece como dica de detecção e CSP. SPAs simples com TanStack Router usam o caminho padrão do Vite.

## Deriva de config (config drift)

Todo boot varre raízes comuns de páginas (`public/`, `src/`, `app/`, `pages/`) em busca de arquivos HTML descobertos e os reporta em `configDrift.orphans` (`null` quando limpo). Avise o usuário uma vez por sessão e ofereça adicioná-los ou trocar `files` para um glob; nunca edite a config automaticamente.

## Detecção de CSP (apenas na primeira vez)

Mantenha toda permissão de CSP restrita a desenvolvimento; nunca altere um CSP de produção em deploy para localhost (veja [live.md](live.md) para inspeção em produção). Pule esta seção quando `config.cspChecked === true`.

```bash
scripts/design-craft detect-csp
```

A saída `{ shape, signals }` nomeia o mecanismo de patch:
- `null`: sem CSP; escreva a config com `cspChecked: true` e pare.
- `append-arrays`: arrays estruturados de diretivas (`additionalScriptSrc`/`additionalConnectSrc` em monorepo, SvelteKit `kit.csp.directives`, Nuxt `nuxt-security`).
- `append-string`: string literal de CSP (`headers()` inline em `next.config.*`, Nuxt `routeRules`).
- `middleware` / `meta-tag`: não recebe patch automático; mostre os arquivos detectados, peça ao usuário para liberar `http://localhost:8400` em `script-src` e `connect-src` manualmente e então defina `cspChecked: true`.

### Prompt de consentimento (use esta redação)

> **Patch de CSP necessário.** Detectei uma Content Security Policy no seu projeto que bloqueia `http://localhost:8400`: o seletor do modo live não vai carregar sem uma permissão. Esta é a alteração que eu faria:
>
> ```diff
> [file: <patchTarget>]
> [exact diff, 2-5 lines]
> ```
>
> Ela fica protegida por `NODE_ENV === "development"`, então a entrada extra só aparece em dev e nunca vai para produção. Você pode removê-la quando quiser revertendo este arquivo. Aplicar? [y/n]

Em "não": pule o patch, avise que o live precisa de permissão manual e ainda assim escreva `cspChecked: true`. Em "sim": aplique o patch correspondente abaixo e depois escreva `cspChecked: true`. Se o primeiro boot depois subir em uma `serverPort` diferente de 8400, adicione essa porta à mesma permissão de dev antes de selecionar elementos.

### append-arrays

Declare perto do topo do arquivo de config de CSP e faça spread de `...__impeccableLiveDev` em `script-src` e `connect-src` (se `__impeccableLiveDev` já existir, apenas defina `cspChecked: true`):

```ts
// Dev-only allowance so impeccable live mode can load. Guarded by NODE_ENV.
const __impeccableLiveDev =
  process.env.NODE_ENV === "development" ? ["http://localhost:8400"] : [];
```

Alvos: `next.config.*` do app em monorepo Next.js (`additionalScriptSrc` / `additionalConnectSrc`, nunca o helper compartilhado), SvelteKit `svelte.config.js` (`kit.csp.directives['script-src']` / `['connect-src']`) e Nuxt `nuxt.config.*` (`security.headers.contentSecurityPolicy['script-src']` / `['connect-src']`).

### append-string

Declare a string exclusiva de dev e interpole nas duas diretivas (converta literais para template strings):

```ts
// Dev-only allowance so impeccable live mode can load.
const __impeccableLiveDev =
  process.env.NODE_ENV === "development" ? " http://localhost:8400" : "";
```

- `script-src 'self' 'unsafe-inline'` vira `` `script-src 'self' 'unsafe-inline'${__impeccableLiveDev}` ``
- `connect-src 'self'` vira `` `connect-src 'self'${__impeccableLiveDev}` ``

Alvos: `headers()` inline do Next.js em `next.config.*` e `routeRules['/**'].headers['Content-Security-Policy']` do Nuxt em `nuxt.config.*`.

## Solução de problemas

Se o usuário recusou o patch de CSP e depois reportar que o live falha, apague `cspChecked` de `.impeccable/live/config.json` e rode `impeccable live` novamente para perguntar de novo.

Após a configuração, rode `/design-craft live` novamente.
