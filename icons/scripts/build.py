#!/usr/bin/env python3
# Clean-room build script for the `icons` skill, over iconlib.py (sergiobanhos/generate-icons, MIT).
"""Build SVG, Blade, sprite, CSS, shared motion runtime, manifest, and catalog from icons.json.

  python3 build.py icons.json --out ./dist [--only bell,folder] [--used-in ./resources/views] [--hover] [--catalog-only]

Tree-shaking (`--used-in <dir>`): scans Blade/PHP/HTML/JS views for `<x-icon name="...">`,
`<x-icons.*>`, or `#<prefix>-<name>` references and emits ONLY the icons actually used.
Never edit generated outputs by hand — edit icons.json and re-run.
Python 3.8+, standard library only.
"""
import argparse
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hover import hover_svg  # noqa: E402
from iconlib import SourceError, css_str, esc, flat_icons, gradient_defs, icon_nodes, load_source, paint_props, svg_document, svg_inner  # noqa: E402

SCAN_EXTS = {".php", ".html", ".htm", ".js", ".ts", ".vue", ".jsx", ".tsx"}


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def scan_used_icons(views_dir, prefix, valid_names):
    """Find icon names referenced in Blade/HTML/JS files for tree-shaken builds."""
    used = set()
    p_esc = re.escape(prefix)
    rx_name = re.compile(r"""<x-icon\b[^>]*\bname\s*=\s*["']([a-z0-9-]+)["']""", re.I)
    rx_comp = re.compile(r"""<x-icons\.([a-z0-9-]+)\b""", re.I)
    rx_use = re.compile(r"""#%s-([a-z0-9-]+)\b""" % p_esc)
    for root, dirs, fnames in os.walk(views_dir):
        dirs[:] = [d for d in dirs if d not in {"node_modules", "vendor", ".git", "storage"}]
        for fn in fnames:
            if os.path.splitext(fn)[1].lower() not in SCAN_EXTS:
                continue
            try:
                text = open(os.path.join(root, fn), encoding="utf-8", errors="ignore").read()
            except OSError:
                continue
            for rx in (rx_name, rx_comp, rx_use):
                for m in rx.finditer(text):
                    if m.group(1) in valid_names:
                        used.add(m.group(1))
    return used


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
    lines = ["/* Icon tones: state and theme via CSS custom properties (currentColor default). */"]
    lines.append(".%s-icon{%s}" % (p, css_vars(style, "light", "default")))
    for state in ("hover", "active", "disabled"):
        if state in style["palette"].get("light", {}):
            sel = {"hover": ":hover", "active": '[aria-current="page"],[aria-selected="true"],.is-active',
                   "disabled": '[aria-disabled="true"],.is-disabled'}[state]
            if state == "hover":
                lines.append("@media (hover:hover) and (pointer:fine){.%s-icon%s{%s}}"
                             % (p, sel, css_vars(style, "light", state)))
            else:
                lines.append(".%s-icon%s{%s}" % (p, sel, css_vars(style, "light", state)))
    if "dark" in style["palette"]:
        for state in ("default", "hover", "active", "disabled"):
            if state not in style["palette"]["dark"]:
                continue
            sel = {"default": "", "hover": ":hover",
                   "active": '[aria-current="page"],[aria-selected="true"],.is-active',
                   "disabled": '[aria-disabled="true"],.is-disabled'}[state]
            for dark_sel in style.get("darkSelector", [".dark"]):
                rule = "%s .%s-icon%s{%s}" % (dark_sel, p, sel, css_vars(style, "dark", state))
                if state == "hover":
                    lines.append("@media (hover:hover) and (pointer:fine){%s}" % rule)
                else:
                    lines.append(rule)
    return "\n".join(lines) + "\n"


def _grouped_inner(icon, style, mode="vars"):
    """Emit inner SVG grouped by data-part so the shared JS runtime can animate parts without altering rest geometry."""
    nodes = icon_nodes(icon, style)
    gid = lambda tone: "%s-%s" % (icon["name"], tone)  # noqa: E731
    defs = gradient_defs(style, nodes, mode, gid=gid)
    out, open_part = [], None
    if defs:
        out.append("<defs>")
        for d_id, x1, y1, x2, y2, stops in defs:
            out.append('<linearGradient id="%s" x1="%s" y1="%s" x2="%s" y2="%s">' % (d_id, x1, y1, x2, y2))
            for off, color, op in stops:
                out.append('<stop offset="%s" style="stop-color:%s;stop-opacity:%s"/>' % (off, color, op))
            out.append("</linearGradient>")
        out.append("</defs>")
    for n in nodes:
        part = n.get("part")
        if part != open_part:
            if open_part is not None:
                out.append("</g>")
            if part is not None:
                out.append('<g data-part="%s">' % esc(part))
            open_part = part
        attrs, css = paint_props(n, style, mode, gid=gid)
        bits = ['%s="%s"' % (k, esc(v)) for k, v in n["geom"].items()]
        bits += ['%s="%s"' % (k, esc(v)) for k, v in attrs.items()]
        if css:
            bits.append('style="%s"' % esc(css_str(css)))
        out.append("<%s %s/>" % (n["tag"], " ".join(bits)))
    if open_part is not None:
        out.append("</g>")
    return "\n".join(out)


def blade_component(icon, style, with_hover=False):
    g = style["grid"]
    has_motion = with_hover and bool((icon.get("hover") or {}).get("parts"))
    inner = _grouped_inner(icon, style, "vars") if has_motion else svg_inner(icon, style, "vars", id_prefix=icon["name"])
    if has_motion:
        motion_json = json.dumps(icon["hover"], separators=(",", ":"), ensure_ascii=False)
        return (
            "@props(['title' => null, 'trigger' => 'auto', 'attention' => false])\n"
            '<svg {{ $attributes->merge([\'class\' => \'%s-icon\']) }} '
            'viewBox="0 0 %s %s" fill="none" '
            '@if($trigger !== \'none\') data-icon-trigger="{{ $trigger }}" data-icon-motion=\'%s\' @endif '
            '@if($attention) data-icon-attention @endif '
            '@if($title) role="img" @else aria-hidden="true" @endif>\n'
            "@if($title)<title>{{ $title }}</title>@endif\n%s\n</svg>\n"
            % (style["prefix"], g, g, motion_json.replace("'", "&#39;"), inner)
        )
    return (
        "@props(['title' => null, 'trigger' => 'none'])\n"
        '<svg {{ $attributes->merge([\'class\' => \'%s-icon\']) }} '
        'viewBox="0 0 %s %s" fill="none" '
        '@if($title) role="img" @else aria-hidden="true" @endif>\n'
        "@if($title)<title>{{ $title }}</title>@endif\n%s\n</svg>\n"
        % (style["prefix"], g, g, inner)
    )


def blade_dispatcher(icons):
    cases = "\n".join(
        '        @case(\'%s\')<x-icons.%s {{ $attributes }} :title="$title" :trigger="$trigger" />@break'
        % (i["name"], i["name"])
        for i in icons)
    return ("@props(['name', 'title' => null, 'trigger' => 'auto'])\n"
            "@switch($name)\n%s\n@endswitch\n" % cases)


def catalog(icons, style):
    sizes = sorted(set(style.get("sizes", [16, 20, 24])) | {16, 20, 24})
    rows = []
    for icon in icons:
        cells = []
        for size in sizes + [48]:
            svg = svg_document(icon, style, mode="vars", size=size)
            cells.append('<td><span class="ic">%s</span><small>%spx</small></td>' % (svg, size))
        label_svg = svg_document(icon, style, mode="vars", size=16)
        rows.append(
            '<tr><td class="name">%s<br><small>%s</small></td>%s'
            '<td class="label"><span class="ic">%s</span> %s (16px)</td></tr>'
            % (esc(icon["name"]), esc(icon.get("label", "")), "".join(cells),
               label_svg, esc(icon.get("label", icon["name"]))))
    css = build_css(style)
    return """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Icon Catalog — 16/20/24px Review</title>
<style>
body{font-family:system-ui,sans-serif;margin:2rem;background:#f6f6f4;color:#1b1f27}
.panel{background:#fff;border-radius:12px;padding:1rem 1.25rem;margin-bottom:1.5rem}
.panel.dark{background:#14171d;color:#e6e8ee}
table{border-collapse:collapse}td{padding:.45rem .8rem;vertical-align:middle}
small{opacity:.55;display:block;text-align:center}.name small{text-align:left}
.label{font-size:14px}.ic{display:inline-flex;vertical-align:-3px}
.squint td .ic{filter:blur(2px)}
%s
</style></head><body>
<h1>Icon Catalog — %s</h1>
<p>Inspect at 16px, 20px, and 24px beside real UI text in light and dark themes. Use squint blur to verify balanced optical weight.</p>
<label><input type="checkbox" onchange="document.body.classList.toggle('squint',this.checked)"> squint blur</label>
<div class="panel"><h2>Light</h2><table>%s</table></div>
<div class="panel dark"><h2>Dark</h2><table>%s</table></div>
</body></html>
""" % (css, esc(style.get("name", "icons")), "".join(rows), "".join(rows))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source")
    ap.add_argument("--out", required=True)
    ap.add_argument("--only", help="comma-separated icon names to emit")
    ap.add_argument("--used-in", help="scan directory of Blade/HTML/JS views and tree-shake to used icons only")
    ap.add_argument("--catalog-only", action="store_true")
    ap.add_argument("--hover", action="store_true",
                    help="emit animated SVG variants, runtime-enabled Blade components, and icon-motion-runtime.js")
    args = ap.parse_args()
    try:
        src, style = load_source(args.source)
    except (SourceError, OSError, ValueError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 1
    icons = flat_icons(src)
    valid_names = {i["name"] for i in icons}
    selected = list(icons)
    if args.used_in:
        used = scan_used_icons(args.used_in, style["prefix"], valid_names)
        selected = [i for i in selected if i["name"] in used]
    only = set(args.only.split(",")) if args.only else None
    targets = [i for i in selected if not only or i["name"] in only]
    out = args.out
    if not args.catalog_only:
        for icon in targets:
            write(os.path.join(out, "svg", icon["name"] + ".svg"),
                  svg_document(icon, style, mode="hex"))
            write(os.path.join(out, "blade", "icons", icon["name"] + ".blade.php"),
                  blade_component(icon, style, with_hover=args.hover))
            if args.hover and (icon.get("hover") or {}).get("parts"):
                write(os.path.join(out, "svg", icon["name"] + "-hover.svg"),
                      hover_svg(icon, style))
        write(os.path.join(out, "blade", "icon.blade.php"), blade_dispatcher(selected))
        symbols = "".join(
            '<symbol id="%s-%s" viewBox="0 0 %s %s">%s</symbol>'
            % (style["prefix"], i["name"], style["grid"], style["grid"],
               svg_inner(i, style, "vars", id_prefix=i["name"]))
            for i in selected)
        write(os.path.join(out, "sprite.svg"),
              '<svg xmlns="http://www.w3.org/2000/svg" style="display:none">%s</svg>\n' % symbols)
        write(os.path.join(out, "icons.css"), build_css(style))
        if args.hover:
            rt_src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icon-motion-runtime.js")
            if os.path.exists(rt_src):
                os.makedirs(out, exist_ok=True)
                shutil.copyfile(rt_src, os.path.join(out, "icon-motion-runtime.js"))
        manifest = {
            "name": (src.get("package") or {}).get("name", "icons"),
            "version": (src.get("package") or {}).get("version", "0.1.0"),
            "style": style.get("name"), "grid": style["grid"],
            "treeShaken": bool(args.used_in),
            "icons": [{"name": i["name"], "label": i.get("label", i["name"]),
                       "group": i.get("group"), "tags": i.get("tags", []),
                       "animated": bool((i.get("hover") or {}).get("parts"))} for i in selected],
        }
        write(os.path.join(out, "manifest.json"),
              json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    write(os.path.join(out, "catalog.html"), catalog(selected, style))
    print("built %d icon(s) into %s%s" % (len(targets), out, " (tree-shaken)" if args.used_in else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
