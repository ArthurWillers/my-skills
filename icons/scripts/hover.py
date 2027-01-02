#!/usr/bin/env python3
# Hover/animated SVG variant generator for the `icons` skill. Python 3.8+, stdlib only.
"""Generate an interruptible hover-animated SVG variant from icons.json.

  python3 hover.py icons.json bell --out bell-hover.svg
  python3 hover.py icons.json --all --out-dir ./animated

Icons declare named parts on shapes ("part": "body") and part actions in "hover":

  "hover": {
    "duration": 440,
    "easing": "cubic-bezier(0.22, 1, 0.36, 1)",
    "parts": {
      "body":    {"action": "swing", "angle": 12, "origin": "12 3"},
      "clapper": {"action": "slide", "x": 1.6, "origin": "12 18"}
    }
  }

Supported actions:
- open: interruptible CSS transition holding target angle while hovered/focused
- swing / wiggle: damped sine oscillation returning smoothly to rest
- bounce: damped vertical spring impulse returning to rest
- shake: damped horizontal spring impulse returning to rest
- slide: vector nudge along x/y returning to rest
- draw: stroke self-draw using pathLength="1"
- pulse: subtle scale pulse
- spin: 360-degree turn
- accent: synchronized burst in final ~20% of timeline (optional delay ms)

Build-time gating: emits @media (hover: hover) and (pointer: fine) for hover rules
and @media (prefers-reduced-motion: reduce) disabling motion cleanly.
"""
import argparse
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from iconlib import SourceError, css_str, esc, flat_icons, fmt, gradient_defs, icon_nodes, load_source, paint_props  # noqa: E402

VALID_ACTIONS = {"open", "swing", "wiggle", "bounce", "shake", "slide", "draw", "pulse", "spin", "accent"}
DEFAULT_EASE = "cubic-bezier(0.22, 1, 0.36, 1)"


def _damped_impulse_samples(steps=8, hz=1.8, z=0.42):
    w = 2 * math.pi * hz
    wd = w * math.sqrt(max(0.01, 1 - z * z))
    vals = [0.0 if i == steps else math.exp(-z * w * (i / steps)) * math.sin(wd * (i / steps)) for i in range(steps + 1)]
    peak = max((abs(v) for v in vals), default=1.0) or 1.0
    return [v / peak for v in vals]


def _keyframes(name, part, spec):
    action = spec.get("action")
    if action not in VALID_ACTIONS:
        raise SourceError("hover part %r: unknown action %r (use %s)" % (part, action, ", ".join(sorted(VALID_ACTIONS))))
    angle = float(spec.get("angle", 12))
    if action == "spin":
        frames = "from{transform:rotate(0)}to{transform:rotate(360deg)}"
    elif action in ("swing", "wiggle"):
        cycles = float(spec.get("cycles", 3.0 if action == "wiggle" else 2.5))
        stops = []
        for i in range(9):
            p = i / 8.0
            a = 0.0 if i == 8 else angle * (1.0 - p) * math.sin(cycles * math.pi * p)
            stops.append("%d%%{transform:rotate(%sdeg)}" % (round(p * 100), fmt(round(a, 2))))
        frames = "".join(stops)
    elif action == "bounce":
        dy = float(spec.get("y", -2.0))
        vals = _damped_impulse_samples(8, 1.8, 0.42)
        frames = "".join("%d%%{transform:translate(0,%spx)}" % (round(i * 100 / 8), fmt(round(v * dy, 2))) for i, v in enumerate(vals))
    elif action == "shake":
        dx = float(spec.get("x", 1.8))
        vals = _damped_impulse_samples(8, 2.4, 0.35)
        frames = "".join("%d%%{transform:translate(%spx,0)}" % (round(i * 100 / 8), fmt(round(v * dx, 2))) for i, v in enumerate(vals))
    elif action == "slide":
        x, y = float(spec.get("x", 0)), float(spec.get("y", 0))
        frames = ("0%%{transform:translate(0,0)}45%%{transform:translate(%spx,%spx)}"
                  "100%%{transform:translate(0,0)}" % (fmt(x), fmt(y)))
    elif action == "draw":
        frames = "from{stroke-dashoffset:1}to{stroke-dashoffset:0}"
    elif action == "pulse":
        s = float(spec.get("scale", 1.12))
        frames = ("0%%{transform:scale(1)}42%%{transform:scale(%s)}"
                  "100%%{transform:scale(1)}" % fmt(s))
    elif action == "accent":
        frames = ("0%%,68%%{opacity:.35;transform:scale(.85)}"
                  "86%%{opacity:1;transform:scale(1.12)}100%%{opacity:1;transform:scale(1)}")
    else:
        return None  # `open` uses an interruptible CSS transition
    return "@keyframes %s{%s}" % (name, frames)


def hover_svg(icon, style, mode="vars"):
    """Self-contained SVG with build-time hover & reduced-motion gating."""
    spec = icon.get("hover") or {}
    parts_spec = spec.get("parts") or {}
    if not parts_spec:
        raise SourceError("icon %r does not declare hover.parts" % icon["name"])
    sheet = style.get("hover") or {}
    duration = int(spec.get("duration", sheet.get("duration", 440)))
    easing = spec.get("easing", sheet.get("easing", DEFAULT_EASE))
    cls = "%s-icon--%s" % (style["prefix"], icon["name"])

    nodes = icon_nodes(icon, style)
    gid = lambda tone: "%s-%s" % (icon["name"], tone)  # noqa: E731
    defs = gradient_defs(style, nodes, mode, gid=gid)
    draw_parts = {p for p, ps in parts_spec.items() if ps.get("action") == "draw"}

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
                body.append('<g class="ic-part ic-part--%s" data-part="%s">' % (esc(part), esc(part)))
            open_part = part
        attrs, css = paint_props(n, style, mode, gid=gid)
        bits = ['%s="%s"' % (k, esc(v)) for k, v in n["geom"].items()]
        bits += ['%s="%s"' % (k, esc(v)) for k, v in attrs.items()]
        if part in draw_parts:
            bits.append('pathLength="1"')
            css["stroke-dasharray"] = "1"
        if css:
            bits.append('style="%s"' % esc(css_str(css)))
        body.append("<%s %s/>" % (n["tag"], " ".join(bits)))
    if open_part is not None:
        body.append("</g>")

    base_rules, hover_rules, focus_rules = [], [], []
    for part, pspec in parts_spec.items():
        action = pspec.get("action")
        if action not in VALID_ACTIONS:
            raise SourceError("hover part %r: unknown action %r" % (part, action))
        origin = pspec.get("origin", "%s %s" % (fmt(style["grid"] / 2), fmt(style["grid"] / 2)))
        ox, oy = origin.split()[0], origin.split()[1]
        pdur = int(pspec.get("duration", duration))
        delay = int(pspec.get("delay", 0))
        hover_sel = ".%s:hover .ic-part--%s,:hover>.%s .ic-part--%s" % (cls, part, cls, part)
        focus_sel = ".%s:focus-visible .ic-part--%s,:focus-visible>.%s .ic-part--%s" % (cls, part, cls, part)

        if action == "open":
            angle = float(pspec.get("angle", 14))
            base_rules.append(
                ".%s .ic-part--%s{transform-box:view-box;transform-origin:%spx %spx;"
                "transition:transform %dms %s}" % (cls, part, ox, oy, pdur, easing)
            )
            decl = "{transform:rotate(%sdeg)}" % fmt(angle)
            hover_rules.append(hover_sel + decl)
            focus_rules.append(focus_sel + decl)
        else:
            kf = "%s-%s" % (cls, part)
            base_rules.append(_keyframes(kf, part, pspec))
            base_rules.append(
                ".%s .ic-part--%s{transform-box:view-box;transform-origin:%spx %spx}"
                % (cls, part, ox, oy)
            )
            delay_str = " %dms" % delay if delay else ""
            anim_ease = "linear" if action in ("swing", "wiggle", "bounce", "shake") else easing
            decl = "{animation:%s %dms %s%s}" % (kf, pdur, anim_ease, delay_str)
            hover_rules.append(hover_sel + decl)
            focus_rules.append(focus_sel + decl)

    rules = base_rules
    if hover_rules:
        rules.append("@media (hover:hover) and (pointer:fine){%s}" % "".join(hover_rules))
    rules.extend(focus_rules)
    rules.append(
        "@media (prefers-reduced-motion:reduce){.%s .ic-part{animation:none!important;transition:none!important}}"
        % cls
    )
    style_block = "<style>%s</style>" % "".join(rules)

    g = style["grid"]
    return ('<svg xmlns="http://www.w3.org/2000/svg" class="%s-icon %s" '
            'viewBox="0 0 %s %s" fill="none" aria-hidden="true">%s%s</svg>\n'
            % (style["prefix"], cls, fmt(g), fmt(g), style_block, "".join(body)))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source")
    ap.add_argument("name", nargs="?", help="icon name (omit with --all)")
    ap.add_argument("--all", dest="all_icons", action="store_true",
                    help="generate all icons that declare hover.parts")
    ap.add_argument("--out", help="output SVG path (single icon)")
    ap.add_argument("--out-dir", help="output directory (with --all)")
    args = ap.parse_args()
    try:
        src, style = load_source(args.source)
        icons = flat_icons(src)
        if args.all_icons:
            targets = [i for i in icons if (i.get("hover") or {}).get("parts")]
            if not args.out_dir:
                ap.error("--all requires --out-dir")
            os.makedirs(args.out_dir, exist_ok=True)
            for icon in targets:
                path = os.path.join(args.out_dir, icon["name"] + "-hover.svg")
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(hover_svg(icon, style))
                print(path)
            if not targets:
                print("no icon declares hover.parts", file=sys.stderr)
                return 1
            return 0
        match = [i for i in icons if i["name"] == args.name]
        if not match:
            print("error: icon %r not found" % args.name, file=sys.stderr)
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
        print("error: %s" % e, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
