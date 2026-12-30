#!/usr/bin/env python3
# Escrito para a skill pixelart (Pillow). Comportamento inspirado no
# codixel (mankidev, MIT) — ver ATTRIBUICAO.md. Nenhum código portado.
"""Buffer de pixels e operações de imagem inteira, em Python.

    from efeitos import Buf, load, save, remove_bg, trim, resize, quantize
    from efeitos import cleanup, smooth_edge, sheet, gif, field

Buf(w, h) guarda RGBA com offset de mundo (ox, oy): todo desenho usa
coordenada de mundo, então ox=-120 põe o (0,0) a 120px da borda.
Métodos: pset, get, rect, line, poly, blob (círculo macio com dither),
ring, sprite (cola outro Buf), field(fn, palette), dither, scaled,
clear. Funções de imagem inteira devolvem Buf novo.
"""
import math
import os
import sys
from collections import Counter, deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw  # noqa: E402
from pixelstudio import hex2rgba, nearest  # noqa: E402

BAYER4 = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))


def _rgba(c):
    if c is None:
        return (0, 0, 0, 0)
    if isinstance(c, str):
        return hex2rgba(c)
    return tuple(c) if len(c) == 4 else tuple(c) + (255,)


class Buf:
    def __init__(self, w, h, ox=0, oy=0, img=None):
        self.img = img.convert("RGBA") if img is not None else Image.new("RGBA", (w, h))
        self.w, self.h = self.img.size
        self.ox, self.oy = ox, oy

    # -- desenho em coordenada de mundo --
    def pset(self, x, y, color):
        x, y = x - self.ox, y - self.oy
        if 0 <= x < self.w and 0 <= y < self.h:
            self.img.putpixel((x, y), _rgba(color))

    def get(self, x, y):
        x, y = x - self.ox, y - self.oy
        if 0 <= x < self.w and 0 <= y < self.h:
            return self.img.getpixel((x, y))
        return (0, 0, 0, 0)

    def clear(self, color=None):
        self.img.paste(_rgba(color), (0, 0, self.w, self.h))

    def rect(self, x0, y0, x1, y1, color, fill=True):
        d = ImageDraw.Draw(self.img)
        box = [x0 - self.ox, y0 - self.oy, x1 - self.ox, y1 - self.oy]
        d.rectangle(box, fill=_rgba(color) if fill else None,
                    outline=None if fill else _rgba(color))

    def line(self, x0, y0, x1, y1, color):
        ImageDraw.Draw(self.img).line(
            [x0 - self.ox, y0 - self.oy, x1 - self.ox, y1 - self.oy], fill=_rgba(color))

    def poly(self, points, color, fill=True):
        pts = [(x - self.ox, y - self.oy) for x, y in points]
        d = ImageDraw.Draw(self.img)
        (d.polygon if fill else d.line)(pts, fill=_rgba(color))

    def blob(self, cx, cy, r, color, soft=0.5):
        """Círculo macio: núcleo cheio, borda dissolvendo em dither."""
        c = _rgba(color)
        for y in range(int(cy - r), int(cy + r) + 1):
            for x in range(int(cx - r), int(cx + r) + 1):
                d = math.hypot(x - cx, y - cy) / r if r else 1
                if d >= 1:
                    continue
                if d < 1 - soft or (BAYER4[y % 4][x % 4] / 16) < (1 - d) / soft:
                    self.pset(x, y, c)

    def ring(self, cx, cy, r, color, width=1):
        for y in range(int(cy - r - width), int(cy + r + width) + 1):
            for x in range(int(cx - r - width), int(cx + r + width) + 1):
                if abs(math.hypot(x - cx, y - cy) - r) < width / 2 + 0.5:
                    self.pset(x, y, color)

    def sprite(self, other, x=0, y=0):
        self.img.alpha_composite(other.img, (x - self.ox + other.ox, y - self.oy + other.oy))

    def field(self, fn, palette):
        """fn(x, y) -> valor 0..1 vira cor da paleta, com dither entre degraus."""
        pal = [_rgba(c) for c in palette]
        px = self.img.load()
        for y in range(self.h):
            for x in range(self.w):
                v = max(0.0, min(1.0, fn(x + self.ox, y + self.oy)))
                pos = v * (len(pal) - 1)
                lo = int(pos)
                frac = pos - lo
                idx = lo + (1 if frac > BAYER4[y % 4][x % 4] / 16 and lo < len(pal) - 1 else 0)
                px[x, y] = pal[idx]

    def dither(self, x0, y0, x1, y1, c1, c2, mix=0.5):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.pset(x, y, c2 if BAYER4[y % 4][x % 4] / 16 < mix else c1)

    def scaled(self, n):
        return Buf(self.w * n, self.h * n,
                   img=self.img.resize((self.w * n, self.h * n), Image.NEAREST))


def load(path):
    with Image.open(path) as im:
        return Buf(im.width, im.height, img=im.copy())


def save(buf, path, scale=1):
    (buf.scaled(scale) if scale > 1 else buf).img.save(path)
    return path


def bounds(buf):
    return buf.img.getchannel("A").getbbox()  # (x0,y0,x1,y1) exclusivo ou None


def crop(buf, x, y, w, h):
    return Buf(w, h, img=buf.img.crop((x, y, x + w, y + h)))


def trim(buf, pad=0):
    b = bounds(buf)
    if not b:
        return Buf(1, 1)
    x0, y0 = max(0, b[0] - pad), max(0, b[1] - pad)
    x1, y1 = min(buf.w, b[2] + pad), min(buf.h, b[3] + pad)
    return crop(buf, x0, y0, x1 - x0, y1 - y0)


def _erode(img, n):
    for _ in range(n):
        a = img.getchannel("A")
        px, out = a.load(), Image.new("L", a.size, 0)
        op = out.load()
        for y in range(a.height):
            for x in range(a.width):
                if px[x, y] and all(
                        0 <= x + dx < a.width and 0 <= y + dy < a.height and px[x + dx, y + dy]
                        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    op[x, y] = px[x, y]
        img.putalpha(out)
    return img


def remove_bg(buf, tol=48, color=None, flood=True, erode=0):
    """Remove fundo liso: cor das bordas (ou dada), flood a partir delas.

    tol = distância de cor que ainda conta como fundo. flood=False também
    remove a cor dentro do assunto (buraco entre pernas). erode corta
    1–2px da borda pra matar o halo claro/escuro de borda macia.
    """
    img = buf.img.copy()
    px = img.load()
    if color is None:
        edge = [px[x, 0] for x in range(buf.w)] + [px[x, buf.h - 1] for x in range(buf.w)] \
             + [px[0, y] for y in range(buf.h)] + [px[buf.w - 1, y] for y in range(buf.h)]
        color = Counter(c[:3] for c in edge if c[3] > 0).most_common(1)[0][0]
    bg = _rgba(color)[:3]

    def is_bg(x, y):
        c = px[x, y]
        return c[3] == 0 or sum((a - b) ** 2 for a, b in zip(c[:3], bg)) <= tol * tol

    if flood:
        seen, q = set(), deque()
        for x in range(buf.w):
            q += [(x, 0), (x, buf.h - 1)]
        for y in range(buf.h):
            q += [(0, y), (buf.w - 1, y)]
        while q:
            x, y = q.popleft()
            if (x, y) in seen or not (0 <= x < buf.w and 0 <= y < buf.h) or not is_bg(x, y):
                continue
            seen.add((x, y))
            px[x, y] = (0, 0, 0, 0)
            q += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    else:
        for y in range(buf.h):
            for x in range(buf.w):
                if is_bg(x, y):
                    px[x, y] = (0, 0, 0, 0)
    if erode:
        img = _erode(img, erode)
    return Buf(buf.w, buf.h, img=img)


def resize(buf, w, h=None, mode=False):
    """Reduz pra largura w (h opcional). Média borra detalhe (olho vira
    mancha); mode=True pega a cor mais comum da célula — use em imagem
    já quantizada no tamanho cheio. Saída sempre alfa 0 ou 255."""
    h = h or max(1, round(buf.h * w / buf.w))
    px, out = buf.img.load(), Image.new("RGBA", (w, h))
    op = out.load()
    for oy in range(h):
        for ox in range(w):
            xs = range(ox * buf.w // w, max(ox * buf.w // w + 1, (ox + 1) * buf.w // w))
            ys = range(oy * buf.h // h, max(oy * buf.h // h + 1, (oy + 1) * buf.h // h))
            cell = [px[x, y] for y in ys for x in xs if px[x, y][3] > 127]
            if not cell:
                continue
            if mode:
                c = Counter(cell).most_common(1)[0][0]
            else:
                c = tuple(sum(ch[i] for ch in cell) // len(cell) for i in range(3)) + (255,)
            op[ox, oy] = c[:3] + (255,)
    return Buf(w, h, img=out)


def quantize(buf, n=None, palette=None, dither=False):
    """Corta pra n cores ou mapeia numa paleta dada. Devolve (Buf, paleta).

    dither mistura as duas cores mais próximas na faixa onde se encontram,
    pra sombreamento macio manter degrau em vez de virar banda chapada.
    """
    img = buf.img
    if palette is None:
        if not n:
            raise ValueError("quantize pede n ou palette")
        q = img.convert("RGB").quantize(colors=n, method=Image.MEDIANCUT)
        raw = q.getpalette()[:n * 3]
        palette = [tuple(raw[i:i + 3]) + (255,) for i in range(0, len(raw), 3)]
    pal = [_rgba(c) for c in palette]
    px, out = img.load(), Image.new("RGBA", img.size)
    op = out.load()
    for y in range(img.height):
        for x in range(img.width):
            c = px[x, y]
            if c[3] < 128:
                continue
            if dither:
                ranked = sorted(pal, key=lambda p: sum((a - b) ** 2 for a, b in zip(c[:3], p[:3])))
                d0 = math.sqrt(sum((a - b) ** 2 for a, b in zip(c[:3], ranked[0][:3])))
                d1 = math.sqrt(sum((a - b) ** 2 for a, b in zip(c[:3], ranked[1][:3]))) if len(ranked) > 1 else d0 + 1
                t = d0 / (d0 + d1) if d0 + d1 else 0
                op[x, y] = ranked[1] if len(ranked) > 1 and BAYER4[y % 4][x % 4] / 16 < t else ranked[0]
            else:
                op[x, y] = nearest(c, pal)
    return Buf(img.width, img.height, img=out), pal


def cleanup(buf, tol=48, keep_lone=False):
    """Remove pixel solto. Mantém solitário de cor muito diferente dos
    vizinhos (olho, highlight). Sem nenhum vizinho sólido sai, salvo
    keep_lone (fagulha flutuando). Depois de dither use tol<=20."""
    px, out = buf.img.load(), buf.img.copy()
    op = out.load()
    for y in range(buf.h):
        for x in range(buf.w):
            c = px[x, y]
            if c[3] == 0:
                continue
            viz = [px[x + dx, y + dy] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
                   if 0 <= x + dx < buf.w and 0 <= y + dy < buf.h and px[x + dx, y + dy][3] > 0]
            if not viz:
                if not keep_lone:
                    op[x, y] = (0, 0, 0, 0)
            elif all(sum((a - b) ** 2 for a, b in zip(c[:3], v[:3])) <= tol * tol for v in viz) \
                    and len(viz) <= 2 and all(v[:3] != c[:3] for v in viz):
                # cercado só por cor parecida e diferente: ruído de borda
                op[x, y] = Counter(viz).most_common(1)[0][0]
    return Buf(buf.w, buf.h, img=out)


def smooth_edge(buf, fill=None):
    """Suaviza escada da silhueta: pixel de borda com 3+ vizinhos sólidos
    ganha o canto; saliência de 1px com 1 vizinho sai. fill = cor dos
    pixels acrescentados (padrão: vizinho mais comum)."""
    px, out = buf.img.load(), buf.img.copy()
    op = out.load()
    for y in range(buf.h):
        for x in range(buf.w):
            viz = [px[x + dx, y + dy] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
                   if 0 <= x + dx < buf.w and 0 <= y + dy < buf.h and px[x + dx, y + dy][3] > 0]
            if px[x, y][3] == 0 and len(viz) >= 3:
                op[x, y] = _rgba(fill) if fill else Counter(viz).most_common(1)[0][0]
            elif px[x, y][3] > 0 and len(viz) <= 1:
                op[x, y] = (0, 0, 0, 0)
    return Buf(buf.w, buf.h, img=out)


def sheet(frames, scale=6, cols=None, label=True, bg=(32, 32, 40, 255)):
    """Folha de frames numerada pra conferir movimento (GIF só mostra o
    primeiro frame ao ler). Último frame repetido ao lado do primeiro
    quando há loop pra conferir a emenda."""
    cols = cols or len(frames)
    rows = math.ceil(len(frames) / cols)
    w, h = frames[0].w * scale, frames[0].h * scale
    out = Image.new("RGBA", (cols * w + (cols + 1) * 4, rows * (h + 14) + 4), bg)
    d = ImageDraw.Draw(out)
    for i, fr in enumerate(frames):
        x, y = 4 + (i % cols) * (w + 4), 4 + (i // cols) * (h + 14)
        out.alpha_composite(fr.scaled(scale).img, (x, y))
        if label:
            d.text((x + 2, y + h + 2), str(i), fill=(255, 255, 255, 255))
    return Buf(out.width, out.height, img=out)


def gif(frames, path, duration=100, scale=6, loop=0):
    imgs = [fr.scaled(scale).img.convert("RGBA") for fr in frames]
    imgs[0].save(path, save_all=True, append_images=imgs[1:],
                 duration=duration, loop=loop, disposal=2)
    return path
