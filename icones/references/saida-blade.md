# Saída Blade, sprite e pacote futuro

Stack do Arthur: Laravel + Livewire + Blade + Alpine. O build gera
tudo a partir de `icons.json` + `icon-style.json`; saída nunca se
edita na mão.

## O que o build gera

```bash
python3 <skill>/scripts/build.py icones/icons.json --out icones
```

- `blade/icons/<nome>.blade.php` — componente por ícone, tons por
  variável CSS com fallback `currentColor`, `$attributes` mesclado,
  `title` opcional.
- `blade/icon.blade.php` — despachante: `<x-icon name="casa"/>`.
- `sprite.svg` — `<symbol id="ic-casa">` por ícone, pra uso com
  `<use href="#ic-casa"/>` onde componente não cabe.
- `svg/<nome>.svg` — cor resolvida, pra `<img>`, e-mail e
  ferramenta de design.
- `icons.css` — variáveis de tom por estado e tema.
- `manifest.json` — nome, rótulo, grupo e tags de cada ícone.
- `catalog.html` — revisão claro/escuro em tamanho real.

## Instalação no projeto

Copiar `blade/` pra `resources/views/components/` (o despachante
vira `<x-icon>`, os individuais `<x-icons.casa>`) e importar
`icons.css` no CSS do app. Uso:

```blade
<x-icon name="casa" class="size-5" />
<x-icon name="carteira" class="size-6 text-orange-500" title="Carteira" />
```

- Tamanho por classe utilitária (`size-*`); o SVG não fixa largura.
- Cor: o tom principal segue `currentColor`, então `text-*` pinta o
  detalhe e o corpo acompanha a 40%. Estado ativo pode trocar as
  variáveis via `icons.css` (`.is-active`, `aria-current`).
- Em Livewire, o componente é Blade comum: sem estado, sem wire.
  Hover animado é CSS/Alpine por cima, conforme desenho.md.

## Sprite

Quando a página repete muito o mesmo ícone, incluir `sprite.svg`
uma vez no layout e usar `<svg class="ic-icon size-5"><use
href="#ic-casa"/></svg>`. As variáveis de tom continuam valendo
porque o símbolo usa `var()` com fallback.

## Pacote MIT futuro via Composer

Plano do Arthur: quando houver ~30–40 ícones reais desenhados,
virar pacote próprio instalável via Composer, reusável entre James,
SGE e Confeita. A skill já desenha pensando nisso:

- Nome kebab-case estável desde o primeiro dia; renomear quebra
  quem usa. Rótulo pt-BR e tags no manifesto pra busca.
- Fonte (`icons.json` + folha) versionada junto; build reproduzível
  com um comando, só stdlib.
- Nada de path copiado de biblioteca (paga ou gratuita) e nada de
  marca de terceiro redesenhada — o pacote é MIT, então a origem de
  cada desenho tem que ser limpa.
- Sem dependência de token de um projeto só: cor por variável CSS
  com fallback, tema por seletor configurável na folha.
- Ao empacotar: service provider registrando os componentes Blade,
  `composer.json` com autoload, README pt-BR com catálogo, licença
  MIT, versão semver (ícone novo = minor, renomear/remover = major).
