#!/usr/bin/env python3
"""
Builds the 16 collection pages (8 collections x English + Hindi).

    python3 tools/build-collections.py

The words live in tools/collections_data.py and the look lives in
tools/collection-template.html. Edit those, run this script, and commit the
regenerated *.html files and sitemap.xml.
"""
import hashlib
import html
import json
import os
import re
import sys
from datetime import date
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections_data import COLLECTIONS, FABRICS, PHOTOS, SIZE_CHARTS, SIZE_WORDS, UI  # noqa: E402

SITE = "https://wearzenia.com/"
WA = "917718912170"
TODAY = date.today().isoformat()
YEAR = date.today().year
BY_SLUG = {c["slug"]: c for c in COLLECTIONS}

with open(os.path.join(ROOT, "tools", "collection-template.html"), encoding="utf-8") as _f:
    TEMPLATE = _f.read()

# Same WhatsApp icon as zenia-enquiry.js
with open(os.path.join(ROOT, "zenia-enquiry.js"), encoding="utf-8") as _f:
    _js = _f.read()
    WA_ICON = _js[_js.index("'<svg viewBox=\"0 0 32 32\""):].split("\n")[0].strip().rstrip(";").strip("'")

CLARITY = """<script type="text/javascript">
    (function(c,l,a,r,i,t,y){
      c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
      t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
      y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    })(window, document, "clarity", "script", "zlo30cn7mq");
  </script>"""

LINK = re.compile(r"\[\[([a-z-]+)\|([^\]]+)\]\]")


def e(s):
    return html.escape(s, quote=True)


def page_url(slug, lang):
    return f"{slug}{UI[lang]['suffix']}.html"


def rich(text, lang):
    """Escape text and turn [[slug|words]] into links to that collection page."""
    out, last = [], 0
    for m in LINK.finditer(text):
        out.append(e(text[last:m.start()]))
        if m.group(1) not in BY_SLUG:
            raise SystemExit(f"Unknown collection in link: {m.group(1)}")
        out.append(f'<a href="./{page_url(m.group(1), lang)}">{e(m.group(2))}</a>')
        last = m.end()
    out.append(e(text[last:]))
    return "".join(out)


def plain(text):
    return LINK.sub(lambda m: m.group(2), text)


def fill(s, t):
    return s.replace("{short}", t["short"]).replace("{Short}", t["short"][:1].upper() + t["short"][1:])


# ---------------------------------------------------------------------------
# Photos: every image in a collection's folder is used, so adding a photo is
# just uploading it. JPG/PNG uploads are converted to WebP here.
# ---------------------------------------------------------------------------
IMAGE_EXT = (".webp", ".jpg", ".jpeg", ".png")
SIZES = {}
ALTS = dict(PHOTOS)


def safe_name(path):
    folder, name = os.path.split(path)
    stem = re.sub(r"[^a-z0-9]+", "-", os.path.splitext(name)[0].lower()).strip("-") or "photo"
    return f"{folder}/{stem}.webp"


def to_webp(path):
    """Convert an upload (JPG/PNG, or a WebP with an awkward name) to a web-sized WebP; return its path."""
    from PIL import Image, ImageOps
    out = safe_name(path)
    if out == path:
        return path
    if not os.path.exists(os.path.join(ROOT, out)):
        im = ImageOps.exif_transpose(Image.open(os.path.join(ROOT, path))).convert("RGB")
        if im.height > 1200:
            im = im.resize((round(im.width * 1200 / im.height), 1200), Image.LANCZOS)
        im.save(os.path.join(ROOT, out), "WEBP", quality=80, method=6)
        print("converted", path, "->", out)
    return out


def size_of(path):
    if path not in SIZES:
        from PIL import Image
        with Image.open(os.path.join(ROOT, path)) as im:
            SIZES[path] = im.size
    return SIZES[path]


def collection_photos(c):
    folder = f"Assets/{c['folder']}"
    names = sorted(f for f in os.listdir(os.path.join(ROOT, folder)) if f.lower().endswith(IMAGE_EXT))
    webps = {f"{folder}/{f}" for f in names if f.lower().endswith(".webp")}
    files = []
    for f in names:
        path = f"{folder}/{f}"
        if safe_name(path) != path:
            path = to_webp(path)
            if path in webps:
                continue
        files.append(path)
    files = list(dict.fromkeys(c.get("extra", []) + sorted(set(files))))
    unique, seen = [], set()
    for path in files:  # skip exact duplicates (same photo saved twice)
        digest = hashlib.md5(open(os.path.join(ROOT, path), "rb").read()).hexdigest()
        if digest not in seen:
            seen.add(digest)
            unique.append(path)
    return unique


def prepare(c):
    photos = collection_photos(c)
    if not photos:
        raise SystemExit(f"No photos in Assets/{c['folder']}/")
    for i, path in enumerate(photos, 1):
        if path not in ALTS:
            ALTS[path] = (f"{c['en']['card']} — Zenia design {i}", f"{c['hi']['card']} — Zenia डिज़ाइन {i}")
    if c.get("hero") not in photos:
        c["hero"] = photos[0]
    rest = [p for p in photos if p != c["hero"]] or photos
    if c.get("story_img") not in rest:
        c["story_img"] = rest[0]
    others = [p for p in rest if p != c["story_img"]]
    # Side photo only when there are plenty, so the page doesn't repeat itself
    c["side_img"] = (c["side_img"] if c.get("side_img") in others else others[0]) if len(photos) >= 6 else None
    c["gallery"] = photos


def img(src, lang, cls="", eager=False, alt=None):
    alt = alt if alt is not None else ALTS[src][0 if lang == "en" else 1]
    extra = ' fetchpriority="high"' if eager else ' loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    w, h = size_of(src)
    return f'<img{c} src="./{src}" alt="{e(alt)}" width="{w}" height="{h}"{extra}>'


def manifest():
    """assets-manifest.js: the photos the home page cards cycle through."""
    keys = {"nighties": "nighties", "kaftans": "kaftans", "coords": "coords", "nightsuits": "nightsuits",
            "midi": "midi", "feedingnighty": "feedingnighty", "shortkaftan": "shortkaftan", "fancy": "fancy"}
    by_folder = {c["folder"]: c for c in COLLECTIONS}
    lines = ["// Built by tools/build-collections.py from the photo folders. Don't edit by hand.",
             "window.COLLECTION_IMAGES = {"]
    for key, folder in keys.items():
        c = by_folder[folder]
        own = [p for p in c["gallery"] if p.startswith(f"Assets/{folder}/")] or c["gallery"]
        lines.append(f"    {key}: {json.dumps(own)},")
    lines.append("};")
    return "\n".join(lines) + "\n"


def faqs(c, lang):
    t, u = c[lang], UI[lang]
    common = list(u["common_faq"])
    if c["slug"] in SIZE_CHARTS:
        q, a = SIZE_WORDS[lang]["faq"]
        common[0] = (q, a.replace("{sizes}", size_list(c["slug"])).replace("{one}", t["one"]))
    return list(t["faq"]) + [(fill(q, t), fill(a, t)) for q, a in common]


def json_ld(c, lang):
    t, u = c[lang], UI[lang]
    url = SITE + page_url(c["slug"], lang)
    graph = [
        {"@type": "CollectionPage", "@id": url, "url": url, "name": t["card"],
         "description": t["desc"], "inLanguage": u["hreflang"],
         "primaryImageOfPage": SITE + c["hero"],
         "image": [SITE + p for p in dict.fromkeys([c["hero"]] + c["gallery"])],
         "isPartOf": {"@type": "WebSite", "name": "Zenia", "url": SITE},
         "publisher": {"@type": "Organization", "name": "Zenia", "legalName": "Sachin Creation", "url": SITE}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": u["crumb_home"], "item": u["home_abs"]},
            {"@type": "ListItem", "position": 2, "name": u["crumb_cat"], "item": u["home_abs"] + "#collections"},
            {"@type": "ListItem", "position": 3, "name": t["name"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
            for q, a in faqs(c, lang)]},
    ]
    s = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    return s.replace("</", "<\\/")


def guide_link(c, lang):
    """A link to a related guide article (titles come from tools/guides_data.py)."""
    if not c.get("guide"):
        return ""
    from guides_data import GUIDES
    g = {x["slug"]: x for x in GUIDES}[c["guide"]]
    return (f'<p class="guide-link">{e(UI[lang]["read_guide"])} '
            f'<a href="./{c["guide"]}{UI[lang]["suffix"]}.html">{e(g[lang]["card"])} →</a></p>')


# ---------------------------------------------------------------------------
# Size charts: drawings + tables (used here, on size-chart.html and in the PDF)
# ---------------------------------------------------------------------------
# Outlines in a 130 x 150 box. Each: (garment path, extra detail, chest line or None, length line)
SIZE_SHAPES = {
    # Full-length nighty with short set-in sleeves; flares gently to the hem.
    "nighty": ("M47 16 Q60 28 73 16 L92 24 L100 44 L86 50 L84 46 L98 140 L22 140 L36 46 L34 50 L20 44 L28 24 Z",
               "", (37, 56, 83), (118, 16, 140)),
    # Kaftan: one wide, flowing piece with a V neck; inner seams (dashed) form the sleeves.
    # Chest is measured across the full width, edge to edge.
    "kaftan": ("M48 14 L58 30 L68 14 L110 22 Q113 80 112 140 L4 140 Q3 80 6 22 Z",
               "M30 62 Q31 100 30 140 M86 62 Q85 100 86 140", (6.5, 50, 109.5), (122, 14, 140)),
    # Button-down shirt with a collar and short sleeves.
    "top": ("M45 18 L54 15 Q60 22 66 15 L75 18 L100 30 L94 52 L84 48 L84 122 L36 122 L36 48 L26 52 L20 30 Z",
            "M54 15 L58 26 L60 22 M66 15 L62 26 L60 22 M60 24 L60 122", (36, 52, 84), (112, 15, 122)),
    # Pyjama with a waistband.
    "pyjama": ("M36 18 L84 18 L90 140 L66 140 L60 58 L54 140 L30 140 Z",
               "M35.6 28 L84.4 28", None, (104, 18, 140)),
}
BUTTONS = {"top": [(60, y) for y in (40, 60, 80, 100)]}


def size_svg(kind, lang):
    w = SIZE_WORDS[lang]
    path, extra, chest, length = SIZE_SHAPES[kind]
    out = [f'<path d="{path}" class="g"/>']
    if extra:
        dash = ' stroke-dasharray="3 2.5"' if kind == "kaftan" else ""
        out.append(f'<path d="{extra}" class="d"{dash}/>')
    out += [f'<circle cx="{x}" cy="{y}" r="1.6" class="b"/>' for x, y in BUTTONS.get(kind, [])]
    if chest:
        x1, y, x2 = chest
        out.append(f'<path d="M{x1} {y} H{x2}" class="m"/><circle cx="{x1}" cy="{y}" r="1.8" class="p"/><circle cx="{x2}" cy="{y}" r="1.8" class="p"/>'
                   f'<text x="{(x1 + x2) / 2}" y="{y - 4}" class="t">{e(w["chest"])}</text>')
    x, y1, y2 = length
    out.append(f'<path d="M{x} {y1} V{y2}" class="m"/><circle cx="{x}" cy="{y1}" r="1.8" class="p"/><circle cx="{x}" cy="{y2}" r="1.8" class="p"/>'
               f'<text x="{x}" y="{(y1 + y2) / 2}" class="t" transform="rotate(90 {x} {(y1 + y2) / 2})" dy="-4">{e(w["length"])}</text>')
    return (f'<svg class="garment" viewBox="0 0 130 150" role="img" aria-label="{e(w["drawing"][kind])}">'
            + "".join(out) + "</svg>")


def inch(v):
    return (f"{v:g}" + "″", f"{int(v * 2.54 + 0.5)} cm")


def size_table(kind, rows, lang, caption=True):
    w = SIZE_WORDS[lang]
    has_chest = rows[0][1] is not None
    cols = [w["size"]] + ([w["chest"]] if has_chest else []) + [w["length"]]
    head = "".join(f'<th scope="col">{e(c)}</th>' for c in cols)
    body = ""
    for size, chest, length in rows:
        cells = "".join(f"<td>{a}<small>{b}</small></td>" for a, b in
                        ([inch(chest)] if has_chest else []) + [inch(length)])
        body += f'<tr><th scope="row">{size}</th>{cells}</tr>'
    cap = f"<caption>{e(w['titles'][kind])}</caption>" if caption else ""
    return f'<table class="size-table">{cap}<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def size_cards(charts, lang):
    return "\n          ".join(
        f'<div class="size-card"><figure>{size_svg(kind, lang)}<figcaption>{e(SIZE_WORDS[lang]["drawing"][kind])}</figcaption></figure>'
        f'{size_table(kind, rows, lang)}</div>' for kind, rows in charts)


def size_list(slug):
    return ", ".join(r[0] for r in SIZE_CHARTS[slug][0][1])


def size_how(lang, kinds=("kaftan",)):
    w = SIZE_WORDS[lang]
    items = list(w["how"]) + ([w["how_kaftan"]] if "kaftan" in kinds else [])
    how = "<br>".join(f"<b>{e(a)}</b> — {e(b)}" for a, b in items)
    return f'<p class="size-how">{how}</p>\n        <p class="size-note">{e(w["note"])}</p>'


def size_section(c, lang):
    if c["slug"] not in SIZE_CHARTS:
        return ""
    w, sfx = SIZE_WORDS[lang], UI[lang]["suffix"]
    return f"""
      <section class="block" id="size-chart">
        <p class="label">{e(w['label'])}</p>
        <h2>{e(w['h2'][0])} <em>{e(w['h2'][1])}</em></h2>
        <p>{e(w['intro'])}</p>
        <div class="sizes">
          {size_cards(SIZE_CHARTS[c['slug']], lang)}
        </div>
        {size_how(lang, [k for k, _ in SIZE_CHARTS[c['slug']]])}
        <p class="guide-link"><a href="./size-chart{sfx}.html">{e(w['full'])} →</a> · <a href="./Assets/zenia-size-chart.pdf">{e(w['pdf'])}</a></p>
      </section>
"""


def build(c, lang):
    t, u = c[lang], UI[lang]
    other = "hi" if lang == "en" else "en"
    url = SITE + page_url(c["slug"], lang)
    price, upto = c["price"][lang]
    fab_names = [FABRICS[f][lang][0] for f in c["fabrics"]]
    home = "./" + (u["home"] if u["home"] != "./" else "")

    if len(fab_names) > 2:
        fabric_fact = u["fabric_count"].format(n=len(fab_names))
        fabric_list = f"{fab_names[0]} … {fab_names[-1]}"
    else:
        fabric_fact = " & ".join(fab_names) if lang == "en" else " और ".join(fab_names)
        fabric_list = {"en": "Soft, breathable fabric", "hi": "मुलायम, हवादार फैब्रिक"}[lang]

    fact_rows = list(u["facts"])
    sizes_dd = u["sizes"]
    if c["slug"] in SIZE_CHARTS:
        rng = SIZE_CHARTS[c["slug"]][0][1]
        fact_rows[2] = (f"{rng[0][0]}–{rng[-1][0]}", SIZE_WORDS[lang]["fact"])
        sizes_dd = SIZE_WORDS[lang]["dl"].format(sizes=size_list(c["slug"]))
    facts = "\n      ".join(
        f"<div><b>{e(a.format(price=price, fabric_fact=fabric_fact))}</b><span>{e(b.format(upto=upto, fabric_list=fabric_list))}</span></div>"
        for a, b in fact_rows)

    fabric_cards = []
    for f in c["fabrics"]:
        name, desc, best = FABRICS[f][lang]
        title = f"{name} {t['one']}" if len(c["fabrics"]) > 1 and lang == "en" and " " not in name and t["one"] != "fancy nightwear" else name
        fabric_cards.append(f"<div><h3>{e(title)}</h3><p>{e(desc)}</p><b>{e(best)}</b></div>")
    fab_cls = "fabrics" + (" few" if len(fabric_cards) < 4 else "")

    gallery = "\n          ".join(
        f"<figure>{img(p, lang)}<figcaption>{e(ALTS[p][0 if lang == 'en' else 1])}</figcaption></figure>"
        for p in c["gallery"])

    more = "\n          ".join(
        f'<a href="./{page_url(o["slug"], lang)}">{img(o["hero"], lang, alt="")}<span>{e(o[lang]["card"])}</span></a>'
        for o in COLLECTIONS if o["slug"] != c["slug"])

    guide = "\n            ".join(f"<li><h3>{e(h)}</h3><p>{rich(p, lang)}</p></li>" for h, p in t["guide"])

    faq_html = "\n          ".join(
        f"<details{' open' if i == 0 else ''}><summary>{e(q)}</summary><p>{rich(a, lang)}</p></details>"
        for i, (q, a) in enumerate(faqs(c, lang)))

    steps = "\n        ".join(
        f'<li><div class="n">{i}</div><h3>{e(fill(h, t))}</h3><p>{e(p)}</p></li>'
        for i, (h, p) in enumerate(u["steps"], 1))

    dl_vals = [", ".join(fab_names), f"{u['from']} {price} — {upto}" if lang == "en" else f"{price} से — {upto}",
               sizes_dd, t["great_for"], u["brand"]]
    dl = "\n            ".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in zip(u["dl"], dl_vals))

    head = f"""<meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{e(t['title'])}</title>
  <meta name="description" content="{e(t['desc'])}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en-IN" href="{SITE}{page_url(c['slug'], 'en')}">
  <link rel="alternate" hreflang="hi-IN" href="{SITE}{page_url(c['slug'], 'hi')}">
  <link rel="alternate" hreflang="x-default" href="{SITE}{page_url(c['slug'], 'en')}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Zenia">
  <meta property="og:locale" content="{u['locale']}">
  <meta property="og:title" content="{e(t['title'].rsplit(' | ', 1)[0])}">
  <meta property="og:description" content="{e(t['desc'])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}{c['hero']}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/png" href="./favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;1,300;1,400&family=DM+Sans:wght@300;400;500&family=Hind:wght@300;400;500&display=swap" rel="stylesheet">
  <link rel="preload" as="image" href="./{c['hero']}">
  <link rel="stylesheet" href="./zenia-enquiry.css">
  <script src="./zenia-enquiry.js" defer></script>
  {CLARITY}
  <script type="application/ld+json">
{json_ld(c, lang)}
  </script>"""

    h1a, h1b = t["h1"]
    s1, s2 = t["story_h2"]
    g1, g2 = t["gallery_h2"]
    f1, f2 = t["fabric_h2"]
    b1, b2 = t["guide_h2"]
    rep = {
        "LANG": u["lang"], "HEAD": head, "HOME": home, "CONTACT": "./" + u["contact"],
        "NAV_COLLECTIONS": e(u["nav_collections"]), "NAV_CONTACT": e(u["nav_contact"]),
        "SWITCH_URL": "./" + page_url(c["slug"], other), "SWITCH_LANG": UI[other]["lang"],
        "SWITCH": e(u["switch"]), "SWITCH_LABEL": e(u["switch_label"]),
        "HERO_IMG": img(c["hero"], lang, eager=True),
        "CRUMB_HOME": e(u["crumb_home"]), "CRUMB_CAT": e(u["crumb_cat"]), "NAME": e(t["name"]),
        "LABEL_TOP": e(u["label_top"]), "H1A": e(h1a), "H1B": e(h1b), "LEAD": e(t["lead"]),
        "PRICE_LABEL": e(u["price_label"]),
        "PRICE": e(f"{u['from']} {price}" if lang == "en" else f"{price} से"), "UPTO": e(upto),
        "TAGS": "".join(f'<span class="tag">{e(n)}</span>' for n in fab_names),
        "WA_URL": e(f"https://wa.me/{WA}?text={quote(fill(u['wa_text'], t))}"), "WA_ICON": WA_ICON,
        "WA": e(u["wa"]), "FIND": e(u["find"]), "FACTS": facts,
        "LABEL_STORY": e(u["label_story"]), "S1": e(s1), "S2": e(s2),
        "STORY": "\n          ".join(f"<p>{rich(p, lang)}</p>" for p in t["story"]),
        "STORY_IMG": img(c["story_img"], lang),
        "LABEL_DESIGNS": e(u["label_designs"]), "G1": e(g1), "G2": e(g2),
        "GALLERY_NOTE": fill(u["gallery_note"], t), "GALLERY": gallery,
        "LABEL_MORE": e(u["label_more"]), "MORE_H2": e(u["more_h2"]), "MORE": more,
        "LABEL_FABRIC": e(u["label_fabric"]), "F1": e(f1), "F2": e(f2), "FABRIC_INTRO": e(t["fabric_intro"]),
        "SIZE": size_section(c, lang), "FAB_CLS": fab_cls, "FABRICS": "\n          ".join(fabric_cards),
        "LABEL_BUY": e(fill(u["label_buy"], t)), "BUY_H2": u["buy_h2"], "BUY_INTRO": e(fill(u["buy_intro"], t)),
        "STEPS": steps,
        "LABEL_GUIDE": e(u["label_guide"]), "B1": e(b1), "B2": e(b2), "GUIDE": guide,
        "LABEL_GLANCE": e(u["label_glance"]), "DETAILS_H2": e(u["details_h2"]), "DL": dl,
        "SIDE_IMG": img(c["side_img"], lang, cls="side-img") if c["side_img"] else "",
        "GALLERY_COLS": str(min(len(c["gallery"]), 4)),
        "GUIDE_LINK": guide_link(c, lang),
        "SWIPE": "Swipe for more" if lang == "en" else "और देखने के लिए स्वाइप करें",
        "LABEL_FAQ": e(u["label_faq"]), "FAQ_H2": e(fill(u["faq_h2"], t)), "FAQ_NOTE": u["faq_note"],
        "FAQ": faq_html,
        "BIZ_H2": e(fill(u["biz_h2"], t)), "BIZ_P": e(fill(u["biz_p"], t)), "BIZ_CTA": e(u["biz_cta"]),
        "FOOTER": e(u["footer"].format(year=YEAR)), "ABOUT": e(u["about_link"]),
        "PRIVACY": e(u["privacy"]), "TERMS": e(u["terms"]),
    }
    out = TEMPLATE
    for k, v in rep.items():
        out = out.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{[A-Z_0-9]+\}\}", out)
    if left:
        raise SystemExit(f"Unfilled placeholders in {c['slug']} {lang}: {left}")
    return out


def sitemap():
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']

    def pair(en, hi, pen, phi):
        for loc, pr in ((en, pen), (hi, phi)):
            out.extend([
                "  <url>",
                f"    <loc>{SITE}{loc}</loc>",
                f"    <lastmod>{TODAY}</lastmod>",
                f"    <priority>{pr}</priority>",
                f'    <xhtml:link rel="alternate" hreflang="en-IN" href="{SITE}{en}"/>',
                f'    <xhtml:link rel="alternate" hreflang="hi-IN" href="{SITE}{hi}"/>',
                "  </url>",
            ])

    pair("", "index-hi.html", "1.0", "0.9")
    for c in COLLECTIONS:
        pair(page_url(c["slug"], "en"), page_url(c["slug"], "hi"), "0.9", "0.8")
    pair("contact.html", "contact-hi.html", "0.8", "0.7")
    for single, pr in (("about-zenia.html", "0.6"), ("privacy.html", "0.3"), ("terms.html", "0.3")):
        out.extend(["  <url>", f"    <loc>{SITE}{single}</loc>", f"    <lastmod>{TODAY}</lastmod>",
                    f"    <priority>{pr}</priority>", "  </url>"])
    out.append("</urlset>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    for c in COLLECTIONS:
        prepare(c)
    for c in COLLECTIONS:
        for lang in ("en", "hi"):
            p = page_url(c["slug"], lang)
            with open(os.path.join(ROOT, p), "w", encoding="utf-8", newline="\n") as f:
                f.write(build(c, lang))
            print("wrote", p)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write(sitemap())
    print("wrote sitemap.xml")
    with open(os.path.join(ROOT, "assets-manifest.js"), "w", encoding="utf-8", newline="\n") as f:
        f.write(manifest())
    print("wrote assets-manifest.js")
