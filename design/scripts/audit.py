#!/usr/bin/env python3
"""Heuristic grep for AI-generated UI tells (see references/tells.md).

Usage: python3 -I audit.py <file-or-dir> [...]
Output: file:line  [ID] description  | snippet
"""
import re
import sys
from pathlib import Path

EXTS = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte", ".astro", ".md", ".mdx"}
MARKUP_EXTS = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".php"}  # .php = Blade
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "out", "coverage", ".venv", "vendor"}

VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
MODAL_TAGS = {"dialog", "modal", "alertdialog"}
LIST_TAGS = {"ul", "ol", "tbody"}
ITEM_TAGS = {"li", "tr"}
BADGE_TAGS = {"badge", "chip", "tag", "pill"}

MODAL_ATTR_RX = re.compile(r"""\b(role\s*=\s*["'](alert)?dialog["']|aria-modal\s*=\s*["']?true["']?)""", re.I)
LIST_ROLE_RX = re.compile(r"""\brole\s*=\s*["'](list|listbox|table)["']""", re.I)
ITEM_ROLE_RX = re.compile(r"""\brole\s*=\s*["'](listitem|row)["']""", re.I)
BADGE_CLASS_RX = re.compile(
    r"""(\b(badge|pill|chip)\b|rounded-full[^"'`]*\btext-(xs|\[1[012]px\])\b|text-(xs|\[1[012]px\])[^"'`]*\brounded-full\b)""",
    re.I,
)
GRID_COLS_RX = re.compile(r"\bgrid-cols-(\d+)\b")
SKEL_ATTR_RX = re.compile(r"\b(skeleton|animate-pulse)\b", re.I)
MONOLITH_H_RX = re.compile(r"\bh-(40|48|52|56|60|64|72|80|96|\[[2-9]\d\dpx\])\b")
IMG_HAS_W_ATTR = re.compile(r"\bwidth\s*=", re.I)
IMG_HAS_H_ATTR = re.compile(r"\bheight\s*=", re.I)
IMG_HAS_ASPECT = re.compile(r"(\baspect-(?!auto\b)[a-z0-9\[\]/.-]+|aspect-?ratio\s*:)", re.I)
IMG_HAS_SIZE = re.compile(r"\bsize-(?!auto\b)[a-z0-9\[\]/.-]+")
IMG_HAS_W_CLS = re.compile(r"\bw-(?!auto\b)[a-z0-9\[\]/.-]+")
IMG_HAS_H_CLS = re.compile(r"\bh-(?!auto\b)[a-z0-9\[\]/.-]+")
IMG_HAS_STYLE_W = re.compile(r"\bwidth\s*:\s*(?!auto\b)[^;,}]+", re.I)
IMG_HAS_STYLE_H = re.compile(r"\bheight\s*:\s*(?!auto\b)[^;,}]+", re.I)

STRUCTURAL_META = [
    ("E15", "modal nested inside modal (prefer an inline picker)"),
    ("E16", "image missing reserved dimensions (width/height or aspect-ratio)"),
    ("E17", "skeleton diverges from the final layout geometry"),
    ("E19", "badge/pill on every list item (reserve for exceptions)"),
    ("E25", "button with generic label (name the action)"),
    ("E26", "too many font sizes in the same component (5+; 3 suffice)"),
    ("E27", "unusual/decorative character in UI label"),
    ("E30", "KPI card showing a zero metric without an action"),
    ("E49", "overshoot applied directly to text glyph (apply to carrier)"),
]
STRUCTURAL_DESC = dict(STRUCTURAL_META)


A11Y_META = [
    ("E50", "img missing alt (decorative images use explicit empty alt=\"\")"),
    ("E51", "field missing associated label or aria-label (placeholder is not a label)"),
    ("E52", "button/link missing accessible name (icon-only requires aria-label)"),
    ("E53", "html element missing lang attribute"),
    ("E54", "positive tabindex (hijacks natural Tab order)"),
    ("E55", "redundant role or aria-hidden on focusable element"),
    ("E58", "Never Ship: transition: all / transition-all (name exact properties)"),
    ("E59", "Never Ship: scale(0) / scale-0 entrance (use scale(0.9-0.97) + opacity: 0)"),
    ("E60", "Never Ship: ease-in on UI transition/animation (use ease-out)"),
    ("E61", "Never Ship: ungated :hover transform outside @media (hover: hover)"),
    ("E56", "outline removed without a visible focus replacement"),
    ("E57", "computed contrast below 4.5:1 (foreground and background declared together)"),
]
A11Y_DESC = dict(A11Y_META)

EXTRA_META = [
    ("E47", "linear transition on interactive UI (use ease-out / cubic-bezier from morph.md)"),
    ("E48", "transition duration outside morph.md bounds (<60 ms or >800 ms)"),
]
EXTRA_DESC = dict(EXTRA_META)

OVERSHOOT_PATTERN = (
    r"(easeOutBack|easeInBack|\belastic\b|backOut"
    r"|cubic-bezier\(\s*[^,)]+,\s*(?:-[0-9.]|(?:1\.0*[1-9]|[2-9])\d*)"
    r"|cubic-bezier\(\s*[^,)]+,\s*[^,)]+,\s*[^,)]+,\s*(?:-[0-9.]|(?:1\.0*[1-9]|[2-9])\d*))"
)
OVERSHOOT_RX = re.compile(OVERSHOOT_PATTERN)
TEXT_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6", "p", "span", "label", "strong", "em"}
CSS_TRANS_LINEAR_RX = re.compile(r"\btransition(?:-timing-function)?\s*:[^;{}\n]*\blinear\b(?!-gradient)", re.I)
TW_LINEAR_RX = re.compile(r"\bease-linear\b")
TW_SPINNER_RX = re.compile(r"\banimate-(spin|pulse)\b")
CSS_TRANS_DUR_RX = re.compile(r"\btransition(?:-duration)?\s*:([^;{}\n]+)", re.I)
CSS_TIME_RX = re.compile(r"(?<![a-zA-Z0-9-])(\d+(?:\.\d+)?)(ms|s)\b", re.I)
TW_DUR_RX = re.compile(r"(?<![a-zA-Z0-9_:-])(motion-reduce:)?duration-(?:\[(\d+(?:\.\d+)?)(ms|s)\]|(\d+)\b)")

GENERIC_BTN_RX = re.compile(
    r"^(ok|confirmar|confirm|submit|enviar|sim|yes|no|n[aã]o|continuar|continue|clique aqui|click here)$",
    re.I,
)
FONT_SIZE_CLS_RX = re.compile(r"\btext-(xs|sm|base|lg|xl|[2-9]xl|\[[0-9.]+(?:px|rem|em)\])\b")
FONT_SIZE_STYLE_RX = re.compile(r"\bfont-?[Ss]ize\s*:\s*['\"]?([0-9.]+(?:px|rem|em)?)")
CARD_STYLE_RX = re.compile(r"\brounded(?:-[a-z0-9\[\]]+)?\b[^\"'`]*\b(border|bg-|shadow)|\b(border|shadow)[^\"'`]*\brounded")
UNUSUAL_CHAR_RX = re.compile(r"[¶§†‡✦✧❖◈❧❦]")
SHORT_UI_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6", "button", "label", "span", "badge"}
ZERO_METRIC_RX = re.compile(r"^(?:(?:R\$|\$|€|£)\s*)?0(?:[.,]0+)?%?$")
METRIC_LEAF_TAGS = {"p", "span", "div", "strong", "h1", "h2", "h3", "h4", "dt", "dd", "label", "cardtitle", "cardcontent"}

EMOJI = "[\U0001F300-\U0001FAFF☀-➿⭐✨]"

RULES = [
    ("A1", "eyebrow: small uppercase text with wide tracking",
     r"(uppercase[^\"'`]*tracking-(wide|wider|widest|\[)|tracking-(wider|widest|\[[^\]]+\])[^\"'`]*uppercase|text-transform:\s*uppercase[^}]*letter-spacing|letter-spacing:\s*0?\.\d+em[^}]*text-transform:\s*uppercase|class=[\"'][^\"']*\b(eyebrow|kicker|overline|section-label)\b)"),
    ("A2", "gradient text",
     r"(bg-clip-text|background-clip:\s*text|-webkit-background-clip:\s*text|-webkit-text-fill-color:\s*transparent)"),
    ("A3", "two-tone headline (colored span inside h1/h2)",
     r"<h[12][^>]*>[^<]*(<[^>]+>[^<]*)*<span[^>]*class=[\"'][^\"']*\btext-(primary|accent|brand|blue|indigo|violet|purple|amber|yellow|orange|emerald|green|sky|cyan|pink|rose)"),
    ("A4", "trendy display serif (check if headline ends in italic)",
     r"(Playfair|Instrument\s*Serif|DM\s*Serif|Fraunces|Cormorant|Newsreader)"),
    ("A5", "colored side/top accent border",
     r"(border-left:\s*[2-8]px\s+solid|border-l-([2-8]|\[[2-8]px\])\b|border-t-[4-8]\b|border-inline-start:\s*[2-8]px|inset\s+[3-6]px\s+0\s+0)"),
    ("A7", "pulsing dot/element",
     r"(animate-ping|animate-pulse|@keyframes\s+(pulse|ping|blink)\b)"),
    ("A8", "sparkle / 'powered by AI' badge",
     r"(\bSparkles\b|lucide-sparkles|(?i:powered by ai|feito com ia|ai-powered))"),
    ("A9", "emoji used as icon/bullet", EMOJI),
    ("A10", "default Tailwind purple/indigo",
     r"(\b(violet|indigo|purple|fuchsia)-(400|500|600|700)\b|#(8b5cf6|7c3aed|6366f1|4f46e5|a855f7|9333ea|6d28d9)\b)"),
    ("A11", "number inside a circle (1-2-3 steps)",
     r"rounded-full[^\"'`]*\b(w|h|size)-(6|7|8|9|10|11|12)\b[^>]*>\s*(0?[1-9])\s*<"),
    ("A12", "glassmorphism",
     r"(backdrop-filter:\s*blur|backdrop-blur|bg-white/(5|10|15|20)\b)"),
    ("A13", "hover lift/scale (verify element is actually interactive)",
     r"(hover:-?translate-y|hover:scale-|hover:shadow-(xl|2xl)|:hover[^{]*\{[^}]*transform:\s*(translateY|scale))"),
    ("B3", "icon inside a colored square",
     r"(rounded-(lg|xl|2xl)[^\"'`]*bg-[a-z]+-(50|100)\b[^\"'`]*p-[2-3]|bg-(primary|accent)/(5|10|15)\b[^\"'`]*rounded)"),
    ("B5", "pill / oversized radius",
     r"(rounded-full|rounded-(2xl|3xl)|border-radius:\s*(9999px|999px|50px|100px))"),
    ("B6", "background gradient / glow",
     r"(bg-gradient-to-|linear-gradient\(|radial-gradient\(|conic-gradient\(|blur-3xl|box-shadow:\s*0\s+0\s+[1-9]|drop-shadow\(\s*0\s+0\s+[1-9]|shadow-\[0_0_)"),
    ("B7", "generic scroll/entrance animation",
     r"(fade-?up|fadeInUp|data-aos|animate-fade|whileInView|animate-marquee)"),
    ("B11", "template marketing copy",
     r"(?i)(comece agora|get started( for free| today)?|sem complica|solu[cç][aã]o completa|tudo em um s[oó] lugar|por que escolher|chega de |sem cart[aã]o de cr[eé]dito|seamless(ly)?|supercharge|unlock (the|your)|elevate your|all-in-one|everything you need|transform[ea]? (your|seu|sua)|revolucion|potencializ|next[- ]level|trusted by|join thousands|\+\s?\d{1,3}[.,]?\d{3}\+? (clientes|usu[aá]rios|users|customers))"),
    ("C4", "uppercase CTA with arrow",
     r"(?i)>\s*(SAIBA MAIS|CONSULTE AQUI|ACESSE AQUI|VER MAIS|LEARN MORE)\s*(→|&rarr;|<)"),
    ("E2", "scroll cue ('scroll down' / bouncing chevron)",
     r"(?i)(scroll (down|to explore)|role (pra|para) (baixo|explorar)|animate-bounce)"),
    ("E4", "version/status pill in hero (BETA, V0.x, EARLY ACCESS)",
     r"(?i)>\s*(beta|early access|invite[- ]only|v0?\.\d|coming soon)\s*<"),
    ("E6", "decorative grid/dot background pattern",
     r"(repeating-linear-gradient|mask-image:[^;]*radial-gradient|bg-\[radial-gradient|bg-grid|\[background-size:[^\]]*px_[^\]]*px\])"),
    ("E9", "spring/bounce overshoot easing", OVERSHOOT_PATTERN),
    ("E13", "gray text on colored surface",
     r"(?i)bg-(indigo|violet|purple|blue|emerald|rose|teal|sky|cyan)-(500|600|700|800)[^\"'`]*text-(gray|zinc|slate|neutral|stone)-(300|400|500)"),
    ("E14", "justified body copy",
     r"(text-align:\s*justify|text-justify|\btext-justify\b)"),
]
COMPILED = [(i, d, re.compile(p)) for i, d, p in RULES]


def _iter_tags(text):
    """Yield (start, end, is_close, name, attrs, self_closing) for HTML/JSX tags."""
    i, n = 0, len(text)
    while i < n:
        pos = text.find("<", i)
        if pos == -1:
            break
        # Ignore TS generics (e.g., Array<string>) — never skip a closing tag (</tag>)
        if pos > 0 and text[pos + 1:pos + 2] != "/" and (text[pos - 1].isalnum() or text[pos - 1] in "_$"):
            i = pos + 1
            continue
        if text.startswith("<!--", pos):
            end_c = text.find("-->", pos + 4)
            i = n if end_c == -1 else end_c + 3
            continue
        j = pos + 1
        is_close = j < n and text[j] == "/"
        if is_close:
            j += 1
        if j >= n or not text[j].isalpha():
            i = pos + 1
            continue
        name_start = j
        while j < n and (text[j].isalnum() or text[j] in "_.:-"):
            j += 1
        name = text[name_start:j]
        attr_start = j
        quote = None
        brace = 0
        while j < n:
            ch = text[j]
            if quote:
                if ch == "\\" and j + 1 < n:
                    j += 2
                    continue
                if ch == quote:
                    quote = None
            else:
                if ch in "\"'`":
                    quote = ch
                elif ch == "{":
                    brace += 1
                elif ch == "}" and brace > 0:
                    brace -= 1
                elif ch == ">" and brace == 0:
                    raw_attrs = text[attr_start:j]
                    self_closing = (not is_close) and raw_attrs.rstrip().endswith("/")
                    attrs = raw_attrs.rstrip()[:-1] if self_closing else raw_attrs
                    yield pos, j + 1, is_close, name, attrs, self_closing
                    i = j + 1
                    break
            j += 1
        else:
            break


def _img_has_reserved_space(attrs):
    if IMG_HAS_W_ATTR.search(attrs) and IMG_HAS_H_ATTR.search(attrs):
        return True
    if IMG_HAS_ASPECT.search(attrs) or IMG_HAS_SIZE.search(attrs):
        return True
    if IMG_HAS_W_CLS.search(attrs) and IMG_HAS_H_CLS.search(attrs):
        return True
    if IMG_HAS_STYLE_W.search(attrs) and IMG_HAS_STYLE_H.search(attrs):
        return True
    if re.search(r"\binset-0\b", attrs):
        return True
    return False


def _badge_is_conditional(text, tag_start):
    # Check whether the badge is immediately guarded by `cond && <Badge` or `cond ? <Badge`
    prefix = text[max(0, tag_start - 120):tag_start]
    # Strip trailing whitespace/newlines and opening parens
    tail = re.sub(r"[\s(]+$", "", prefix)
    return tail.endswith("&&") or tail.endswith("?")


def _extract_font_sizes(attrs):
    sizes = set(FONT_SIZE_CLS_RX.findall(attrs))
    sizes.update(FONT_SIZE_STYLE_RX.findall(attrs))
    return sizes


def check_structural(text, lines):
    """Structural markup checks: E15, E16, E17, E19, E25, E26, E27, E30, E49."""
    findings = []
    stack = []
    closed_els = []
    first_skel_line = None
    monolith_skel_line = None
    prev_end = 0

    for start, end, is_close, name, attrs, self_closing in _iter_tags(text):
        lname = name.lower()
        line_no = text.count("\n", 0, start) + 1

        # E27: unusual/decorative character in visible text between tags
        if stack and start > prev_end:
            parent_tag = stack[-1]["lname"]
            if parent_tag not in {"script", "style"}:
                seg = text[prev_end:start]
                m_unusual = UNUSUAL_CHAR_RX.search(seg)
                if m_unusual:
                    u_line = text.count("\n", 0, prev_end + m_unusual.start()) + 1
                    findings.append((u_line, "E27", STRUCTURAL_DESC["E27"], lines[u_line - 1].strip()[:120]))
                elif "—" in seg and parent_tag in SHORT_UI_TAGS:
                    u_line = text.count("\n", 0, prev_end + seg.index("—")) + 1
                    findings.append((u_line, "E27", STRUCTURAL_DESC["E27"], lines[u_line - 1].strip()[:120]))
        prev_end = end

        if is_close:
            for idx in range(len(stack) - 1, -1, -1):
                if stack[idx]["lname"] == lname:
                    popped = stack[idx:]
                    del stack[idx:]
                    for frame in reversed(popped):
                        frame["end"] = end
                        closed_els.append(frame)
                        inner_raw = text[frame["inner_start"]:start]
                        inner_txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", inner_raw)).strip()
                        span_lines = line_no - frame["line"] + 1

                        # E25: button with generic label
                        if frame["lname"] == "button" and GENERIC_BTN_RX.match(inner_txt):
                            findings.append((frame["line"], "E25", STRUCTURAL_DESC["E25"], lines[frame["line"] - 1].strip()[:120]))

                        # E30: leaf with zero value or label inside KPI card
                        if frame["lname"] in METRIC_LEAF_TAGS and inner_txt:
                            if ZERO_METRIC_RX.match(inner_txt):
                                frame["has_zero"] = True
                            elif any(c.isalpha() for c in inner_txt):
                                frame["has_label"] = True

                        # E26: font-size count per component/card
                        is_card_like = (
                            frame["is_card_like"]
                            or (not stack and frame["lname"] not in {"html", "body", "main"} and span_lines <= 80)
                        )
                        if is_card_like and len(frame["font_sizes"]) >= 5 and not frame["e26_emitted"]:
                            findings.append((frame["line"], "E26", STRUCTURAL_DESC["E26"], lines[frame["line"] - 1].strip()[:120]))
                            frame["e26_emitted"] = True

                        # E30: compact KPI card showing a zero metric
                        in_table = any(a["lname"] in {"table", "tr", "tbody"} for a in stack)
                        if (
                            frame["is_card_like"]
                            and span_lines <= 12
                            and not in_table
                            and not frame["has_list_or_table"]
                            and frame["has_zero"]
                            and frame["has_label"]
                            and not frame["e30_emitted"]
                        ):
                            findings.append((frame["line"], "E30", STRUCTURAL_DESC["E30"], lines[frame["line"] - 1].strip()[:120]))
                            frame["e30_emitted"] = True

                        if stack:
                            parent = stack[-1]
                            if frame["has_skel"]:
                                parent["has_skel"] = True
                            parent["font_sizes"].update(frame["font_sizes"])
                            if frame["e26_emitted"]:
                                parent["e26_emitted"] = True
                            if frame["has_zero"]:
                                parent["has_zero"] = True
                            if frame["has_label"]:
                                parent["has_label"] = True
                            if frame["e30_emitted"]:
                                parent["e30_emitted"] = True
                            if frame["has_list_or_table"] or frame["lname"] in {"table", "ul", "ol"}:
                                parent["has_list_or_table"] = True

                        if frame["is_item"]:
                            for anc in reversed(stack):
                                if anc["is_list"]:
                                    anc["items_total"] += 1
                                    if frame["has_badge"]:
                                        anc["items_with_badge"] += 1
                                    break
                        if frame["is_list"]:
                            total = frame["items_total"]
                            with_b = frame["items_with_badge"]
                            snippet = lines[frame["line"] - 1].strip()[:120]
                            if total >= 3 and with_b / total >= 0.8:
                                findings.append((frame["line"], "E19", STRUCTURAL_DESC["E19"], snippet))
                            elif total >= 1 and frame["uncond_badge_line"] and ".map(" in text[frame["start"]:end]:
                                b_line = frame["uncond_badge_line"]
                                b_snip = lines[b_line - 1].strip()[:120]
                                findings.append((b_line, "E19", STRUCTURAL_DESC["E19"], b_snip))
                    break
            continue

        is_modal = lname in MODAL_TAGS or bool(MODAL_ATTR_RX.search(attrs))
        if is_modal and any(f["is_modal"] for f in stack):
            findings.append((line_no, "E15", STRUCTURAL_DESC["E15"], lines[line_no - 1].strip()[:120]))

        if lname in TEXT_TAGS and (OVERSHOOT_RX.search(attrs) or re.search(r"\banimate-bounce\b", attrs)):
            findings.append((line_no, "E49", STRUCTURAL_DESC["E49"], lines[line_no - 1].strip()[:120]))

        if lname == "img" and not _img_has_reserved_space(attrs):
            findings.append((line_no, "E16", STRUCTURAL_DESC["E16"], lines[line_no - 1].strip()[:120]))

        is_skel = lname == "skeleton" or bool(SKEL_ATTR_RX.search(attrs))
        if is_skel:
            if first_skel_line is None:
                first_skel_line = line_no
            if monolith_skel_line is None and MONOLITH_H_RX.search(attrs):
                monolith_skel_line = line_no

        is_badge = lname in BADGE_TAGS or bool(BADGE_CLASS_RX.search(attrs))
        if is_badge:
            in_item = False
            for anc in reversed(stack):
                if anc["is_item"]:
                    anc["has_badge"] = True
                    in_item = True
                if anc["is_list"]:
                    if in_item and anc["uncond_badge_line"] is None and not _badge_is_conditional(text, start):
                        anc["uncond_badge_line"] = line_no
                    break

        is_list = lname in LIST_TAGS or bool(LIST_ROLE_RX.search(attrs))
        is_item = lname in ITEM_TAGS or bool(ITEM_ROLE_RX.search(attrs))
        grids = set(GRID_COLS_RX.findall(attrs))
        font_sizes = _extract_font_sizes(attrs)
        is_card_like = (
            lname == "article"
            or "card" in lname
            or "card" in attrs.lower()
            or bool(CARD_STYLE_RX.search(attrs))
        )

        if self_closing or lname in VOID_TAGS:
            if stack:
                if is_skel:
                    stack[-1]["has_skel"] = True
                stack[-1]["font_sizes"].update(font_sizes)
            closed_els.append({
                "lname": lname, "line": line_no, "has_skel": is_skel, "grids": grids,
            })
        else:
            stack.append({
                "lname": lname, "line": line_no, "start": start, "inner_start": end, "end": end,
                "is_modal": is_modal, "is_list": is_list, "is_item": is_item,
                "is_card_like": is_card_like, "has_skel": is_skel, "has_badge": False,
                "grids": grids, "font_sizes": font_sizes, "e26_emitted": False,
                "has_zero": False, "has_label": False, "e30_emitted": False,
                "has_list_or_table": lname in {"table", "ul", "ol"},
                "items_total": 0, "items_with_badge": 0, "uncond_badge_line": None,
            })

    # E17: compare skeleton structure against final layout in the same file
    if first_skel_line is not None:
        final_tables = [e for e in closed_els if e["lname"] == "table" and not e["has_skel"]]
        skel_tables = [e for e in closed_els if e["lname"] in {"table", "tr"} and e["has_skel"]]
        final_grids = {g for e in closed_els if not e["has_skel"] for g in e["grids"] if g != "1"}
        skel_grids = {g for e in closed_els if e["has_skel"] for g in e["grids"] if g != "1"}
        final_lists = [e for e in closed_els if e["lname"] in {"ul", "ol", "table"} and not e["has_skel"]]

        e17_line = None
        if final_tables and not skel_tables:
            e17_line = first_skel_line
        elif final_grids and not (skel_grids & final_grids):
            e17_line = first_skel_line
        elif monolith_skel_line and (final_lists or final_grids):
            e17_line = monolith_skel_line

        if e17_line is not None:
            findings.append((e17_line, "E17", STRUCTURAL_DESC["E17"], lines[e17_line - 1].strip()[:120]))

    return findings


def _to_ms(value_str, unit):
    val = float(value_str)
    return val * 1000.0 if unit.lower() == "s" else val


def check_motion_line(line, line_no):
    """Check E47 (linear transition), E48 (duration outside 60..800 ms), and Never Ship E58-E60."""
    findings = []
    # E47: linear UI transition (ignores linear-gradient and animate-spin/pulse)
    if CSS_TRANS_LINEAR_RX.search(line) or (TW_LINEAR_RX.search(line) and not TW_SPINNER_RX.search(line)):
        m = CSS_TRANS_LINEAR_RX.search(line) or TW_LINEAR_RX.search(line)
        s = max(0, m.start() - 40)
        findings.append((line_no, "E47", EXTRA_DESC["E47"], line[s:m.end() + 40].strip()))

    # E48: transition / duration-* outside 60..800 ms (ignores motion-reduce: and 0)
    e48_hit = None
    for m in CSS_TRANS_DUR_RX.finditer(line):
        for tm in CSS_TIME_RX.finditer(m.group(1)):
            ms = _to_ms(tm.group(1), tm.group(2))
            if (0 < ms < 60) or ms > 800:
                e48_hit = m
                break
        if e48_hit:
            break
    if e48_hit is None:
        for m in TW_DUR_RX.finditer(line):
            if m.group(1):  # motion-reduce:
                continue
            if m.group(2):
                ms = _to_ms(m.group(2), m.group(3))
            else:
                ms = float(m.group(4))
            if (0 < ms < 60) or ms > 800:
                e48_hit = m
                break
    if e48_hit is not None:
        s = max(0, e48_hit.start() - 40)
        findings.append((line_no, "E48", EXTRA_DESC["E48"], line[s:e48_hit.end() + 40].strip()))

    # E58: transition: all or Tailwind transition-all
    m_all = re.search(r"\btransition\s*:\s*all\b|\btransition-property\s*:\s*all\b|\btransition-all\b", line, re.I)
    if m_all:
        s = max(0, m_all.start() - 30)
        findings.append((line_no, "E58", A11Y_DESC["E58"], line[s:m_all.end() + 30].strip()))

    # E59: scale(0) or scale-0 entrance
    m_sc0 = re.search(r"\bscale[XY]?\(\s*0\s*\)|\bscale-0\b", line)
    if m_sc0:
        s = max(0, m_sc0.start() - 30)
        findings.append((line_no, "E59", A11Y_DESC["E59"], line[s:m_sc0.end() + 30].strip()))

    # E60: ease-in (not ease-in-out) on transition/animation
    m_ei = re.search(r"(?:\b(?:transition|animation)(?:-timing-function)?\s*:[^;{}]*\bease-in\b(?!-out)|\bease-in\b(?!-out)(?=[^\"'`]*\btransition))", line, re.I)
    if m_ei:
        s = max(0, m_ei.start() - 30)
        findings.append((line_no, "E60", A11Y_DESC["E60"], line[s:m_ei.end() + 30].strip()))

    return findings


def check_ungated_hover_css(text, lines):
    """E61: :hover rule applying transform outside @media (hover: hover)."""
    findings = []
    # Strip @media (hover: hover) blocks before checking remaining :hover transform rules
    stripped = re.sub(
        r"@media[^{]*hover\s*:\s*hover[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}",
        lambda m: "\n" * m.group(0).count("\n"),
        text,
        flags=re.I | re.S,
    )
    for m in re.finditer(r":hover[^{]*\{([^}]*)\}", stripped, re.I | re.S):
        if re.search(r"\btransform\s*:", m.group(1), re.I):
            line_no = stripped.count("\n", 0, m.start()) + 1
            findings.append((line_no, "E61", A11Y_DESC["E61"], lines[line_no - 1].strip()[:120]))
    return findings



# --- Static accessibility (E50-E57; see references/accessibility.md) ---

ATTR_RX = re.compile(r"""([\w:.-]+)\s*=\s*(?:"([^"]*)"|'([^']*)'|\{([^}]*)\})""")
REDUNDANT_ROLE = {
    "button": "button", "nav": "navigation", "main": "main", "ul": "list",
    "ol": "list", "li": "listitem", "img": "img", "table": "table",
    "form": "form", "header": "banner", "footer": "contentinfo",
}
LABEL_EXEMPT_TYPES = {"hidden", "submit", "button", "reset", "image"}
FOCUSABLE_TAGS = {"button", "a", "input", "select", "textarea"}


def _attrs_dict(attrs):
    out = {}
    for m in ATTR_RX.finditer(attrs):
        out[m.group(1).lower()] = next((g for g in m.groups()[1:] if g is not None), "")
    return out


def _has_accessible_name(attrs_d, inner_raw=""):
    if attrs_d.get("aria-label", "").strip() or attrs_d.get("aria-labelledby", "").strip():
        return True
    if attrs_d.get("title", "").strip():
        return True
    # img with non-empty alt inside control names the control
    for m in re.finditer(r"<img\b[^>]*>", inner_raw, re.I):
        alt = _attrs_dict(m.group(0)).get("alt", "")
        if alt.strip():
            return True
    text = re.sub(r"<[^>]+>", " ", inner_raw)
    text = re.sub(r"\{[^}]*\}", " ", text)  # JSX/Blade expression counts as content
    return bool(text.strip()) or "{" in inner_raw


def check_a11y_markup(text, lines):
    """E50-E55: alt, label, accessible name, lang, tabindex, redundant role."""
    findings = []
    tags = list(_iter_tags(text))
    label_fors = set()
    for start, end, is_close, name, attrs, self_closing in tags:
        if not is_close and name.lower() == "label":
            target = _attrs_dict(attrs).get("for") or _attrs_dict(attrs).get("htmlfor")
            if target:
                label_fors.add(target.strip())

    stack = []
    for start, end, is_close, name, attrs, self_closing in tags:
        lname = name.lower()
        line_no = text.count("\n", 0, start) + 1
        snippet = lines[line_no - 1].strip()[:120] if line_no <= len(lines) else ""
        if is_close:
            for idx in range(len(stack) - 1, -1, -1):
                if stack[idx][0] == lname:
                    frame = stack[idx]
                    del stack[idx:]
                    if lname in ("button", "a"):
                        inner = text[frame[2]:start]
                        if not _has_accessible_name(frame[3], inner):
                            findings.append((frame[1], "E52", A11Y_DESC["E52"],
                                             lines[frame[1] - 1].strip()[:120]))
                    break
            continue

        ad = _attrs_dict(attrs)
        if lname == "html" and not ad.get("lang", "").strip() and "lang" not in attrs.lower():
            findings.append((line_no, "E53", A11Y_DESC["E53"], snippet))
        if lname == "img" and "alt" not in ad:
            findings.append((line_no, "E50", A11Y_DESC["E50"], snippet))
        if lname in ("input", "select", "textarea"):
            itype = ad.get("type", "text").strip().lower()
            wrapped = any(f[0] == "label" for f in stack)
            named = (ad.get("aria-label", "").strip() or ad.get("aria-labelledby", "").strip()
                     or (ad.get("id", "").strip() in label_fors) or wrapped)
            if itype not in LABEL_EXEMPT_TYPES and not named:
                findings.append((line_no, "E51", A11Y_DESC["E51"], snippet))
        tabindex = ad.get("tabindex", "").strip()
        if tabindex.lstrip("+").isdigit() and int(tabindex) > 0:
            findings.append((line_no, "E54", A11Y_DESC["E54"], snippet))
        role = ad.get("role", "").strip().lower()
        if role and REDUNDANT_ROLE.get(lname) == role:
            findings.append((line_no, "E55", A11Y_DESC["E55"], snippet))
        if lname == "a" and role == "link" and "href" in ad:
            findings.append((line_no, "E55", A11Y_DESC["E55"], snippet))
        if ad.get("aria-hidden", "").strip().lower() == "true" and (
                lname in FOCUSABLE_TAGS or tabindex.lstrip("-+").isdigit()):
            findings.append((line_no, "E55", A11Y_DESC["E55"], snippet))

        if not self_closing and lname not in VOID_TAGS:
            stack.append((lname, line_no, end, ad))
    return findings


def _parse_color(value):
    value = value.strip().lower()
    m = re.fullmatch(r"#([0-9a-f]{3}|[0-9a-f]{6})", value)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    m = re.fullmatch(r"rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)(?:\s*,\s*[\d.]+)?\s*\)", value)
    if m:
        return tuple(int(g) for g in m.groups())
    return {"white": (255, 255, 255), "black": (0, 0, 0)}.get(value)


def _luminance(rgb):
    def channel(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg, bg):
    l1, l2 = sorted((_luminance(fg), _luminance(bg)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


OUTLINE_NONE_RX = re.compile(r"\boutline\s*:\s*(none|0)\b|\boutline-none\b", re.I)
FOCUS_SUBSTITUTE_RX = re.compile(
    r"(:focus(-visible)?[^{]*\{[^}]*(outline\s*:(?!\s*(?:none|0)\b)\s*\S|box-shadow\s*:(?!\s*none\b)\s*\S)"
    r"|focus(-visible)?:(ring|outline-(?!none)|shadow))", re.I)
COLOR_DECL_RX = re.compile(r"(?<![-\w])color\s*:\s*([^;}\"']+)", re.I)
BG_DECL_RX = re.compile(r"\bbackground(?:-color)?\s*:\s*([^;}\"']+)", re.I)
FONT_SIZE_DECL_RX = re.compile(r"\bfont-size\s*:\s*([\d.]+)px", re.I)
BOLD_RX = re.compile(r"\bfont-weight\s*:\s*(bold|[6-9]00)\b", re.I)


def check_a11y_css(text, lines):
    """E56 (outline removed without replacement) and E57 (declared contrast)."""
    findings = []
    has_substitute = bool(FOCUS_SUBSTITUTE_RX.search(text))
    for n, line in enumerate(lines, 1):
        if OUTLINE_NONE_RX.search(line) and not has_substitute:
            # focus:ring / focus:outline-* on the same line counts as replacement
            if not re.search(r"focus(-visible)?:(ring|outline-(?!none)|shadow)", line):
                findings.append((n, "E56", A11Y_DESC["E56"], line.strip()[:120]))
    # Simple blocks: CSS rule { ... } or style="..." attribute
    blocks = [(m.start(), m.group(1)) for m in re.finditer(r"\{([^{}]+)\}", text)]
    blocks += [(m.start(), m.group(1)) for m in re.finditer(r'style\s*=\s*"([^"]+)"', text)]
    for pos, block in blocks:
        fg_m, bg_m = COLOR_DECL_RX.search(block), BG_DECL_RX.search(block)
        if not fg_m or not bg_m:
            continue
        fg, bg = _parse_color(fg_m.group(1)), _parse_color(bg_m.group(1))
        if not fg or not bg:
            continue
        ratio = contrast_ratio(fg, bg)
        size_m = FONT_SIZE_DECL_RX.search(block)
        large = bool(size_m) and (float(size_m.group(1)) >= 24
                                   or (float(size_m.group(1)) >= 18.66 and BOLD_RX.search(block)))
        minimum = 3.0 if large else 4.5
        if ratio < minimum:
            line_no = text.count("\n", 0, pos) + 1
            desc = f"{A11Y_DESC['E57']} [{ratio:.2f}:1 < {minimum}:1]"
            findings.append((line_no, "E57", desc, lines[line_no - 1].strip()[:120]))
    return findings


def audit_text(text, suffix=".tsx"):
    lines = text.splitlines()
    findings = []
    for n, line in enumerate(lines, 1):
        if len(line) > 2000:
            line = line[:2000]
        for rid, desc, rx in COMPILED:
            m = rx.search(line)
            if m:
                s = max(0, m.start() - 40)
                snippet = line[s:m.end() + 40].strip()
                findings.append((n, rid, desc, snippet))
        findings.extend(check_motion_line(line, n))
    if suffix.lower() in MARKUP_EXTS:
        findings.extend(check_structural(text, lines))
        findings.extend(check_a11y_markup(text, lines))
    findings.extend(check_a11y_css(text, lines))
    if suffix.lower() in {".css", ".scss"}:
        findings.extend(check_ungated_hover_css(text, lines))
    findings.sort(key=lambda x: (x[0], x[1]))
    return findings


def files(paths):
    for p in map(Path, paths):
        if p.is_file():
            yield p
        elif p.is_dir():
            for f in p.rglob("*"):
                if f.is_file() and (f.suffix.lower() in EXTS or f.name.lower().endswith(".blade.php")) and not (SKIP_DIRS & set(f.parts)):
                    yield f


def main(argv):
    if not argv:
        print(__doc__.strip())
        return 2
    counts = {}
    for f in files(argv):
        try:
            text = f.read_text(errors="ignore")
        except OSError:
            continue
        for n, rid, desc, snippet in audit_text(text, f.suffix):
            counts[rid] = counts.get(rid, 0) + 1
            print(f"{f}:{n}  [{rid}] {desc}  | {snippet}")
    print("\nSummary:")
    for rid, desc, _ in COMPILED:
        if rid in counts:
            print(f"  {rid:4} {counts[rid]:4}x  {desc}")
    for rid, desc in STRUCTURAL_META + EXTRA_META + A11Y_META:
        if rid in counts:
            print(f"  {rid:4} {counts[rid]:4}x  {desc}")
    if not counts:
        print("  no code-level tells detected (still inspect the rendered page)")
    print("\nA* = act on 1st occurrence; B* = weighs together; C* = only with companions. Details in references/tells.md. Visual-only tells"
          " (template layout, identical cards, missing imagery, generic SaaS feel) do not appear here.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
