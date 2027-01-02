#!/usr/bin/env python3
"""Objective SEO scanner: fetches URL + robots.txt + sitemap.xml and extracts
signals from served HTML. Python standard library only.

Usage: python3 seo_scan.py <url> [<url>...] [--json]
Does not measure rankings, field CWV, or backlinks — only what the HTML exposes.
"""
import argparse
import json
import re
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser

UA = "seo-scan/1.0 (seo skill; own-site check)"


def fetch(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read(2_000_000)
            return r.status, r.geturl(), body.decode("utf-8", "replace"), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, url, e.read(200_000).decode("utf-8", "replace"), dict(e.headers or {})
    except Exception as e:  # network, DNS, TLS
        return None, url, "", {"error": str(e)}


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = ""
        self._in_title = False
        self.metas = {}
        self.og = {}
        self.canonical = None
        self.hreflang = []
        self.rss = []
        self.headings = {"h1": [], "h2": []}
        self._heading = None
        self.images = []
        self.links = []
        self.jsonld = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                self.metas[key] = a.get("content", "")
                if key.startswith(("og:", "twitter:")):
                    self.og[key] = a.get("content", "")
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
            self.images.append({"src": a.get("src", ""), "alt": a.get("alt")})
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self._heading = "jsonld"
            self.jsonld.append("")

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag in ("h1", "h2", "script"):
            self._heading = None

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        elif self._heading in ("h1", "h2"):
            self.headings[self._heading][-1] += data
        elif self._heading == "jsonld":
            self.jsonld[-1] += data


def jsonld_types(blocks):
    types, errors = [], 0
    for b in blocks:
        try:
            data = json.loads(b)
        except Exception:
            errors += 1
            continue
        items = data.get("@graph", [data]) if isinstance(data, dict) else data
        for item in items if isinstance(items, list) else [items]:
            if isinstance(item, dict) and item.get("@type"):
                t = item["@type"]
                types.extend(t if isinstance(t, list) else [t])
    return types, errors


def analyze(url):
    status, final, html, headers = fetch(url)
    p = PageParser()
    if html:
        p.feed(html)
    host = urllib.parse.urlparse(final).netloc
    internal = external = 0
    for href in p.links:
        target = urllib.parse.urljoin(final, href)
        if target.startswith(("mailto:", "tel:", "#")):
            continue
        if urllib.parse.urlparse(target).netloc == host:
            internal += 1
        else:
            external += 1
    types, ld_errors = jsonld_types(p.jsonld)
    missing_alt = [i["src"] for i in p.images if i["alt"] is None]
    return {
        "url": url, "final_url": final, "status": status,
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
        "images_total": len(p.images),
        "images_missing_alt": missing_alt,
        "internal_links": internal, "external_links": external,
        "jsonld_types": types, "jsonld_errors": ld_errors,
        "network_error": headers.get("error"),
    }


def origin(url):
    u = urllib.parse.urlparse(url)
    return f"{u.scheme}://{u.netloc}"


def check_root(url):
    base = origin(url)
    result = {}
    status, _, text, _ = fetch(base + "/robots.txt")
    result["robots_txt"] = {
        "status": status,
        "declared_sitemaps": re.findall(r"(?im)^sitemap:\s*(\S+)", text),
        "blocks_all": bool(re.search(r"(?im)^disallow:\s*/\s*$", text)),
    }
    status, _, text, _ = fetch(base + "/sitemap.xml")
    result["sitemap_xml"] = {
        "status": status,
        "urls": text.count("<loc>") if status == 200 else 0,
    }
    status, _, _, _ = fetch(base + "/llms.txt")
    result["llms_txt"] = {"status": status}
    return result


def warnings_for(p):
    w = []
    if p["status"] != 200:
        w.append(f"status {p['status']} (expected 200)")
    if not p["https"]:
        w.append("not HTTPS")
    if not p["title"]:
        w.append("missing title")
    elif not 10 <= p["title_chars"] <= 70:
        w.append(f"title length {p['title_chars']} chars (target 50-60)")
    if not p["meta_description"]:
        w.append("missing meta description")
    if not p["canonical"]:
        w.append("missing canonical")
    if p["meta_robots"] and "noindex" in p["meta_robots"]:
        w.append("meta robots has noindex — intentional?")
    if not p["viewport"]:
        w.append("missing viewport")
    if not p["lang"]:
        w.append("missing lang on html")
    if len(p["h1"]) != 1:
        w.append(f"{len(p['h1'])} H1 tags (expected 1 descriptive H1)")
    if p["images_missing_alt"]:
        w.append(f"{len(p['images_missing_alt'])} image(s) missing alt")
    if not p["jsonld_types"]:
        w.append("missing JSON-LD")
    if p["jsonld_errors"]:
        w.append(f"{p['jsonld_errors']} invalid JSON-LD block(s)")
    for key in ("og:title", "og:description", "og:image"):
        if key not in p["og"]:
            w.append(f"missing {key}")
    return w


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    pages = [analyze(u) for u in args.urls]
    roots = {origin(u): check_root(u) for u in args.urls}
    if args.json:
        print(json.dumps({"pages": pages, "roots": roots},
                         ensure_ascii=False, indent=2))
        return
    for base, r in roots.items():
        print(f"== {base}")
        print(f"  robots.txt: {r['robots_txt']['status']}"
              f" | declared sitemaps: {r['robots_txt']['declared_sitemaps'] or 'none'}"
              f" | blocks all: {r['robots_txt']['blocks_all']}")
        print(f"  sitemap.xml: {r['sitemap_xml']['status']}"
              f" | {r['sitemap_xml']['urls']} URLs")
        print(f"  llms.txt: {r['llms_txt']['status']} (experimental, optional)")
    for p in pages:
        print(f"\n== {p['final_url']} [{p['status']}]")
        print(f"  title ({p['title_chars']}): {p['title']!r}")
        print(f"  description: {(p['meta_description'] or '')[:110]!r}")
        print(f"  canonical: {p['canonical']} | lang: {p['lang']}"
              f" | robots: {p['meta_robots']}")
        print(f"  H1: {p['h1']} | H2: {p['h2_total']}"
              f" | images: {p['images_total']} ({len(p['images_missing_alt'])} missing alt)")
        print(f"  links: {p['internal_links']} internal, {p['external_links']} external"
              f" | JSON-LD: {p['jsonld_types'] or 'none'}"
              f" | RSS: {p['rss'] or 'not discovered'}")
        print(f"  OG: {sorted(p['og']) or 'none'}")
        for w in warnings_for(p):
            print(f"  ! {w}")
        if not warnings_for(p):
            print("  ok: no objective warnings")


if __name__ == "__main__":
    sys.exit(main())
