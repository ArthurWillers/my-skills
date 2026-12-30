#!/usr/bin/env python3
# Build próprio da skill icones, sobre iconlib.py (sergiobanhos/generate-icons, MIT).
"""Gera as saídas a partir de icons.json + icon-style.json.

  python3 build.py icons.json --out ./icones [--only casa,carteira] [--catalog-only]

Saídas: svg/ (cores resolvidas), sprite.svg (symbol por ícone, tons via
variáveis CSS), blade/ (componente Blade por ícone + icon.blade.php
despachante), icons.css (tons por estado/tema), manifest.json e
catalog.html (revisão claro/escuro, tamanhos reais, ao lado de texto).
Nunca edite a saída na mão: edite icons.json e rode de novo.
Python 3.8+, só biblioteca padrão.
"""
import argparse
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hover import hover_svg  # noqa: E402
from iconlib import SourceError, esc, flat_icons, load_source, svg_document, svg_inner  # noqa: E402


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def css_vars(style, theme, state):
    p = style["prefix"]
    out = []
    for tone, spec in (style["palette"][theme][state] or {}).items():
        if isinstance(spec, dict):
            out.append("--%s-%s:%s" % (p, tone, spec.get("hex", "currentColor")))
            if "opacity" in spec:
                out.append("--%s-%s-opacity:%s" % (p, tone, spec["opacity"]))
        else:
            out.append("--%s-%s:%s" % (p, tone, spec))
    return ";".join(out)


def build_css(style):
    p = style["prefix"]
    lines = ["/* Tons dos ícones: estado e tema por variável CSS. */"]
    lines.append(".%s-icon{%s}" % (p, css_vars(style, "light", "default")))
    for state in ("hover", "active", "disabled"):
        if state in style["palette"].get("light", {}):
            sel = {"hover": ":hover", "active": '[aria-current="page"],[aria-selected="true"],.is-active',
                   "disabled": '[aria-disabled="true"],.is-disabled'}[state]
            lines.append(".%s-icon%s{%s}" % (p, sel, css_vars(style, "light", state)))
    if "dark" in style["palette"]:
        for state in ("default", "hover", "active", "disabled"):
            if state not in style["palette"]["dark"]:
                continue
            sel = {"default": "", "hover": ":hover",
                   "active": '[aria-current="page"],[aria-selected="true"],.is-active',
                   "disabled": '[aria-disabled="true"],.is-disabled'}[state]
            for dark_sel in style.get("darkSelector", [".dark"]):
                lines.append("%s .%s-icon%s{%s}" % (dark_sel, p, sel, css_vars(style, "dark", state)))
    return "\n".join(lines) + "\n"


def blade_component(icon, style):
    g = style["grid"]
    inner = svg_inner(icon, style, "vars", id_prefix=icon["name"])
    return (
        "@props(['title' => null])\n"
        '<svg {{ $attributes->merge([\'class\' => \'%s-icon\']) }} '
        'viewBox="0 0 %s %s" fill="none" '
        '@if($title) role="img" @else aria-hidden="true" @endif>\n'
        "@if($title)<title>{{ $title }}</title>@endif\n%s\n</svg>\n"
        % (style["prefix"], g, g, inner)
    )


def blade_dispatcher(icons):
    cases = "\n".join(
        '        @case(\'%s\')<x-icons.%s {{ $attributes }} :title="$title" />@break' % (i["name"], i["name"])
        for i in icons)
    return ("@props(['name', 'title' => null])\n"
            "@switch($name)\n%s\n@endswitch\n" % cases)


def catalog(icons, style):
    p = style["prefix"]
    sizes = style.get("sizes", [16, 20, 24])
    rows = []
    for icon in icons:
        cells = []
        for size in sizes + [48]:
            svg = svg_document(icon, style, mode="vars", size=size)
            cells.append('<td><span class="ic">%s</span><small>%spx</small></td>' % (svg, size))
        label_svg = svg_document(icon, style, mode="vars", size=20)
        rows.append(
            '<tr><td class="nome">%s<br><small>%s</small></td>%s'
            '<td class="rotulo"><span class="ic">%s</span> %s</td></tr>'
            % (esc(icon["name"]), esc(icon.get("label", "")), "".join(cells),
               label_svg, esc(icon.get("label", icon["name"]))))
    css = build_css(style)
    return """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>Catálogo de ícones</title>
<style>
body{font-family:system-ui,sans-serif;margin:2rem;background:#f6f6f4;color:#1b1f27}
.dark body,.painel.escuro{background:#14171d;color:#e6e8ee}
.painel{background:#fff;border-radius:12px;padding:1rem 1.25rem;margin-bottom:1.5rem}
table{border-collapse:collapse}td{padding:.45rem .8rem;vertical-align:middle}
small{opacity:.55;display:block;text-align:center}.nome small{text-align:left}
.rotulo{font-size:15px}.ic{display:inline-flex;vertical-align:-4px}
.squint td .ic{filter:blur(2px)}
%s
</style></head><body>
<h1>Catálogo de ícones — %s</h1>
<p>Confira em tamanho real, claro e escuro, ao lado de texto. O borrão (squint)
mostra se o peso ótico está parelho no conjunto.</p>
<label><input type="checkbox" onchange="document.body.classList.toggle('squint',this.checked)"> squint (borrar)</label>
<div class="painel"><h2>Claro</h2><table>%s</table></div>
<div class="painel escuro dark"><h2>Escuro</h2><table>%s</table></div>
</body></html>
""" % (css, esc(style.get("name", "ícones")), "".join(rows), "".join(rows))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source")
    ap.add_argument("--out", required=True)
    ap.add_argument("--only", help="nomes separados por vírgula; agregados sempre regeneram")
    ap.add_argument("--catalog-only", action="store_true")
    ap.add_argument("--hover", action="store_true",
                    help="também gera svg/<nome>-hover.svg dos ícones com hover declarado")
    args = ap.parse_args()
    try:
        src, style = load_source(args.source)
    except (SourceError, OSError, ValueError) as e:
        print("erro: %s" % e, file=sys.stderr)
        return 1
    icons = flat_icons(src)
    only = set(args.only.split(",")) if args.only else None
    targets = [i for i in icons if not only or i["name"] in only]
    out = args.out
    if not args.catalog_only:
        for icon in targets:
            write(os.path.join(out, "svg", icon["name"] + ".svg"),
                  svg_document(icon, style, mode="hex"))
            write(os.path.join(out, "blade", "icons", icon["name"] + ".blade.php"),
                  blade_component(icon, style))
            if args.hover and (icon.get("hover") or {}).get("parts"):
                write(os.path.join(out, "svg", icon["name"] + "-hover.svg"),
                      hover_svg(icon, style))
        write(os.path.join(out, "blade", "icon.blade.php"), blade_dispatcher(icons))
        symbols = "".join(
            '<symbol id="%s-%s" viewBox="0 0 %s %s">%s</symbol>'
            % (style["prefix"], i["name"], style["grid"], style["grid"],
               svg_inner(i, style, "vars", id_prefix=i["name"]))
            for i in icons)
        write(os.path.join(out, "sprite.svg"),
              '<svg xmlns="http://www.w3.org/2000/svg" style="display:none">%s</svg>\n' % symbols)
        write(os.path.join(out, "icons.css"), build_css(style))
        manifest = {
            "name": (src.get("package") or {}).get("name", "icones"),
            "version": (src.get("package") or {}).get("version", "0.1.0"),
            "style": style.get("name"), "grid": style["grid"],
            "icons": [{"name": i["name"], "label": i.get("label", i["name"]),
                       "group": i.get("group"), "tags": i.get("tags", [])} for i in icons],
        }
        write(os.path.join(out, "manifest.json"),
              json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    write(os.path.join(out, "catalog.html"), catalog(icons, style))
    print("gerados %d ícone(s) em %s" % (len(targets), out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
