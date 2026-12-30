#!/usr/bin/env python3
# Escrito do zero para a skill icones. Python 3.8+, só biblioteca padrão.
"""Gera variante animada no hover de um ícone do icons.json.

  python3 hover.py icons.json sino --out sino-hover.svg
  python3 hover.py icons.json --todos --out-dir ./animados

O ícone declara partes nomeadas nas shapes ("part": "corpo") e a ação
de cada parte em "hover":

  "hover": {
    "duration": 450,                 // ms, opcional (padrão da folha: style.hover.duration)
    "easing": "ease-in-out",         // opcional
    "parts": {
      "corpo":   {"action": "balancar", "angle": 12, "origin": "12 3"},
      "badalo":  {"action": "deslizar", "x": 1.6, "origin": "12 18"}
    }
  }

Ações: girar (volta completa), balancar (vai e volta em torno da
origem), deslizar (x/y em unidades da grade), pulsar (escala),
abrir (rotate de 0 ao ângulo, segurado até sair o hover — tampa).
Animação só em :hover/:focus-visible do próprio SVG ou de um ancestral
com a classe do ícone; parado, o desenho é idêntico ao estático.
prefers-reduced-motion desliga tudo.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from iconlib import SourceError, css_str, esc, flat_icons, fmt, gradient_defs, icon_nodes, load_source, paint_props  # noqa: E402

ACTIONS = ("girar", "balancar", "deslizar", "pulsar", "abrir")


def _keyframes(name, part, spec):
    action = spec.get("action")
    if action not in ACTIONS:
        raise SourceError("hover part %r: ação desconhecida %r (use %s)"
                          % (part, action, ", ".join(ACTIONS)))
    angle = float(spec.get("angle", 12))
    if action == "girar":
        frames = "from{transform:rotate(0)}to{transform:rotate(360deg)}"
    elif action == "balancar":
        frames = ("0%%{transform:rotate(0)}25%%{transform:rotate(%sdeg)}"
                  "55%%{transform:rotate(%sdeg)}80%%{transform:rotate(%sdeg)}"
                  "100%%{transform:rotate(0)}"
                  % (fmt(angle), fmt(-angle * 0.7), fmt(angle * 0.35)))
    elif action == "deslizar":
        x, y = float(spec.get("x", 0)), float(spec.get("y", 0))
        frames = ("0%%{transform:translate(0,0)}45%%{transform:translate(%spx,%spx)}"
                  "100%%{transform:translate(0,0)}" % (fmt(x), fmt(y)))
    elif action == "pulsar":
        s = float(spec.get("scale", 1.12))
        frames = ("0%%{transform:scale(1)}45%%{transform:scale(%s)}"
                  "100%%{transform:scale(1)}" % fmt(s))
    else:  # abrir: vai ao ângulo e segura (fill forwards na regra)
        frames = "from{transform:rotate(0)}to{transform:rotate(%sdeg)}" % fmt(angle)
    return "@keyframes %s{%s}" % (name, frames)


def hover_svg(icon, style, mode="vars"):
    """SVG completo com CSS de hover embutido. Sem spec de hover: erro."""
    spec = icon.get("hover") or {}
    parts_spec = spec.get("parts") or {}
    if not parts_spec:
        raise SourceError("ícone %r não declara hover.parts" % icon["name"])
    sheet = style.get("hover") or {}
    duration = int(spec.get("duration", sheet.get("duration", 450)))
    easing = spec.get("easing", sheet.get("easing", "ease-in-out"))
    cls = "%s-icon--%s" % (style["prefix"], icon["name"])

    nodes = icon_nodes(icon, style)
    gid = lambda tone: "%s-%s" % (icon["name"], tone)  # noqa: E731
    defs = gradient_defs(style, nodes, mode, gid=gid)

    # Agrupa shapes por parte, preservando a ordem de desenho: parte
    # consecutiva vira um <g>; shape sem parte fica solta (não anima).
    body, open_part = [], None
    if defs:
        body.append("<defs>")
        for d_id, x1, y1, x2, y2, stops in defs:
            body.append('<linearGradient id="%s" x1="%s" y1="%s" x2="%s" y2="%s">'
                        % (d_id, x1, y1, x2, y2))
            for off, color, op in stops:
                body.append('<stop offset="%s" style="stop-color:%s;stop-opacity:%s"/>'
                            % (off, color, op))
            body.append("</linearGradient>")
        body.append("</defs>")
    for n in nodes:
        part = n.get("part")
        if part != open_part:
            if open_part is not None:
                body.append("</g>")
            if part is not None:
                body.append('<g class="parte parte--%s">' % esc(part))
            open_part = part
        attrs, css = paint_props(n, style, mode, gid=gid)
        bits = ['%s="%s"' % (k, esc(v)) for k, v in n["geom"].items()]
        bits += ['%s="%s"' % (k, esc(v)) for k, v in attrs.items()]
        if css:
            bits.append('style="%s"' % esc(css_str(css)))
        body.append("<%s %s/>" % (n["tag"], " ".join(bits)))
    if open_part is not None:
        body.append("</g>")

    rules = []
    for part, pspec in parts_spec.items():
        kf = "%s-%s" % (cls, part)
        rules.append(_keyframes(kf, part, pspec))
        origin = pspec.get("origin", "%s %s" % (fmt(style["grid"] / 2), fmt(style["grid"] / 2)))
        fill = " forwards" if pspec.get("action") == "abrir" else ""
        rules.append(
            ".%s:hover .parte--%s,.%s:focus-visible .parte--%s,"
            ":hover>.%s .parte--%s,:focus-visible>.%s .parte--%s"
            "{animation:%s %dms %s%s;transform-box:view-box;transform-origin:%spx %spx}"
            % (cls, part, cls, part, cls, part, cls, part,
               kf, duration, easing, fill,
               origin.split()[0], origin.split()[1]))
    rules.append("@media (prefers-reduced-motion:reduce){.%s .parte{animation:none!important}}" % cls)
    style_block = "<style>%s</style>" % "".join(rules)

    g = style["grid"]
    return ('<svg xmlns="http://www.w3.org/2000/svg" class="%s-icon %s" '
            'viewBox="0 0 %s %s" fill="none" aria-hidden="true">%s%s</svg>\n'
            % (style["prefix"], cls, fmt(g), fmt(g), style_block, "".join(body)))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source")
    ap.add_argument("name", nargs="?", help="nome do ícone (omitir com --todos)")
    ap.add_argument("--todos", action="store_true", help="todos os ícones com hover declarado")
    ap.add_argument("--out", help="arquivo SVG de saída (ícone único)")
    ap.add_argument("--out-dir", help="pasta de saída (com --todos)")
    args = ap.parse_args()
    try:
        src, style = load_source(args.source)
        icons = flat_icons(src)
        if args.todos:
            targets = [i for i in icons if (i.get("hover") or {}).get("parts")]
            if not args.out_dir:
                ap.error("--todos pede --out-dir")
            os.makedirs(args.out_dir, exist_ok=True)
            for icon in targets:
                path = os.path.join(args.out_dir, icon["name"] + "-hover.svg")
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(hover_svg(icon, style))
                print(path)
            if not targets:
                print("nenhum ícone com hover declarado", file=sys.stderr)
                return 1
            return 0
        match = [i for i in icons if i["name"] == args.name]
        if not match:
            print("erro: ícone %r não existe" % args.name, file=sys.stderr)
            return 1
        svg = hover_svg(match[0], style)
        if args.out:
            with open(args.out, "w", encoding="utf-8") as fh:
                fh.write(svg)
            print(args.out)
        else:
            sys.stdout.write(svg)
        return 0
    except (SourceError, OSError, ValueError) as e:
        print("erro: %s" % e, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
