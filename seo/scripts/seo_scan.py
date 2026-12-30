#!/usr/bin/env python3
"""Scanner de SEO objetivo: busca URL + robots.txt + sitemap.xml e
extrai sinais do HTML servido. Só biblioteca padrão.

Uso: python3 seo_scan.py <url> [<url>...] [--json]
Não mede ranking, CWV de campo nem backlink — só o que o HTML mostra.
"""
import argparse
import json
import re
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser

UA = "seo-scan/1.0 (skill seo; checagem do proprio site)"


def buscar(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            corpo = r.read(2_000_000)
            return r.status, r.geturl(), corpo.decode("utf-8", "replace"), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, url, e.read(200_000).decode("utf-8", "replace"), dict(e.headers or {})
    except Exception as e:  # rede, DNS, TLS
        return None, url, "", {"erro": str(e)}


class Pagina(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = ""
        self._em_title = False
        self.metas = {}
        self.og = {}
        self.canonical = None
        self.hreflang = []
        self.rss = []
        self.headings = {"h1": [], "h2": []}
        self._heading = None
        self.imagens = []
        self.links = []
        self.jsonld = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self._em_title = True
        elif tag == "meta":
            chave = (a.get("name") or a.get("property") or "").lower()
            if chave:
                self.metas[chave] = a.get("content", "")
                if chave.startswith(("og:", "twitter:")):
                    self.og[chave] = a.get("content", "")
        elif tag == "link":
            rel = (a.get("rel") or "").lower()
            if rel == "canonical":
                self.canonical = a.get("href")
            elif rel == "alternate" and a.get("hreflang"):
                self.hreflang.append((a["hreflang"], a.get("href")))
            elif rel == "alternate" and "rss" in (a.get("type") or ""):
                self.rss.append(a.get("href"))
        elif tag in ("h1", "h2"):
            self._heading = tag
            self.headings[tag].append("")
        elif tag == "img":
            self.imagens.append({"src": a.get("src", ""), "alt": a.get("alt")})
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self._heading = "jsonld"
            self.jsonld.append("")

    def handle_endtag(self, tag):
        if tag == "title":
            self._em_title = False
        if tag in ("h1", "h2", "script"):
            self._heading = None

    def handle_data(self, data):
        if self._em_title:
            self.title += data
        elif self._heading in ("h1", "h2"):
            self.headings[self._heading][-1] += data
        elif self._heading == "jsonld":
            self.jsonld[-1] += data


def tipos_jsonld(blocos):
    tipos, erros = [], 0
    for b in blocos:
        try:
            dado = json.loads(b)
        except Exception:
            erros += 1
            continue
        itens = dado.get("@graph", [dado]) if isinstance(dado, dict) else dado
        for item in itens if isinstance(itens, list) else [itens]:
            if isinstance(item, dict) and item.get("@type"):
                t = item["@type"]
                tipos.extend(t if isinstance(t, list) else [t])
    return tipos, erros


def analisar(url):
    status, final, html, headers = buscar(url)
    p = Pagina()
    if html:
        p.feed(html)
    host = urllib.parse.urlparse(final).netloc
    internos = externos = 0
    for href in p.links:
        destino = urllib.parse.urljoin(final, href)
        if destino.startswith(("mailto:", "tel:", "#")):
            continue
        if urllib.parse.urlparse(destino).netloc == host:
            internos += 1
        else:
            externos += 1
    tipos, erros_ld = tipos_jsonld(p.jsonld)
    sem_alt = [i["src"] for i in p.imagens if i["alt"] is None]
    return {
        "url": url, "url_final": final, "status": status,
        "https": final.startswith("https://"),
        "lang": p.lang,
        "title": p.title.strip(), "title_chars": len(p.title.strip()),
        "meta_description": p.metas.get("description"),
        "meta_robots": p.metas.get("robots"),
        "viewport": p.metas.get("viewport"),
        "canonical": p.canonical,
        "og": p.og,
        "hreflang": p.hreflang,
        "rss": p.rss,
        "h1": [h.strip() for h in p.headings["h1"]],
        "h2_total": len(p.headings["h2"]),
        "imagens_total": len(p.imagens),
        "imagens_sem_alt": sem_alt,
        "links_internos": internos, "links_externos": externos,
        "jsonld_tipos": tipos, "jsonld_erros": erros_ld,
        "erro_rede": headers.get("erro"),
    }


def raiz(url):
    u = urllib.parse.urlparse(url)
    return f"{u.scheme}://{u.netloc}"


def checar_raiz(url):
    base = raiz(url)
    resultado = {}
    status, _, texto, _ = buscar(base + "/robots.txt")
    resultado["robots_txt"] = {
        "status": status,
        "sitemaps_declarados": re.findall(r"(?im)^sitemap:\s*(\S+)", texto),
        "bloqueia_tudo": bool(re.search(r"(?im)^disallow:\s*/\s*$", texto)),
    }
    status, _, texto, _ = buscar(base + "/sitemap.xml")
    resultado["sitemap_xml"] = {
        "status": status,
        "urls": texto.count("<loc>") if status == 200 else 0,
    }
    status, _, _, _ = buscar(base + "/llms.txt")
    resultado["llms_txt"] = {"status": status}
    return resultado


def alertas(p):
    a = []
    if p["status"] != 200:
        a.append(f"status {p['status']} (esperado 200)")
    if not p["https"]:
        a.append("sem HTTPS")
    if not p["title"]:
        a.append("sem title")
    elif not 10 <= p["title_chars"] <= 70:
        a.append(f"title com {p['title_chars']} caracteres (régua 50-60)")
    if not p["meta_description"]:
        a.append("sem meta description")
    if not p["canonical"]:
        a.append("sem canonical")
    if p["meta_robots"] and "noindex" in p["meta_robots"]:
        a.append("meta robots com noindex — intencional?")
    if not p["viewport"]:
        a.append("sem viewport")
    if not p["lang"]:
        a.append("sem lang no html")
    if len(p["h1"]) != 1:
        a.append(f"{len(p['h1'])} H1 (esperado 1 descritivo)")
    if p["imagens_sem_alt"]:
        a.append(f"{len(p['imagens_sem_alt'])} imagem(ns) sem alt")
    if not p["jsonld_tipos"]:
        a.append("sem JSON-LD")
    if p["jsonld_erros"]:
        a.append(f"{p['jsonld_erros']} bloco(s) JSON-LD inválido(s)")
    for chave in ("og:title", "og:description", "og:image"):
        if chave not in p["og"]:
            a.append(f"sem {chave}")
    return a


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    paginas = [analisar(u) for u in args.urls]
    raizes = {raiz(u): checar_raiz(u) for u in args.urls}
    if args.json:
        print(json.dumps({"paginas": paginas, "raizes": raizes},
                         ensure_ascii=False, indent=2))
        return
    for base, r in raizes.items():
        print(f"== {base}")
        print(f"  robots.txt: {r['robots_txt']['status']}"
              f" | sitemaps declarados: {r['robots_txt']['sitemaps_declarados'] or 'nenhum'}"
              f" | bloqueia tudo: {r['robots_txt']['bloqueia_tudo']}")
        print(f"  sitemap.xml: {r['sitemap_xml']['status']}"
              f" | {r['sitemap_xml']['urls']} URLs")
        print(f"  llms.txt: {r['llms_txt']['status']} (experimental, opcional)")
    for p in paginas:
        print(f"\n== {p['url_final']} [{p['status']}]")
        print(f"  title ({p['title_chars']}): {p['title']!r}")
        print(f"  description: {(p['meta_description'] or '')[:110]!r}")
        print(f"  canonical: {p['canonical']} | lang: {p['lang']}"
              f" | robots: {p['meta_robots']}")
        print(f"  H1: {p['h1']} | H2: {p['h2_total']}"
              f" | imagens: {p['imagens_total']} ({len(p['imagens_sem_alt'])} sem alt)")
        print(f"  links: {p['links_internos']} internos, {p['links_externos']} externos"
              f" | JSON-LD: {p['jsonld_tipos'] or 'nenhum'}"
              f" | RSS: {p['rss'] or 'não descoberto'}")
        print(f"  OG: {sorted(p['og']) or 'nenhum'}")
        for alerta in alertas(p):
            print(f"  ! {alerta}")
        if not alertas(p):
            print("  ok: nenhum alerta objetivo")


if __name__ == "__main__":
    sys.exit(main())
