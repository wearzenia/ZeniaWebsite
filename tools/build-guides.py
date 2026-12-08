#!/usr/bin/env python3
"""
Builds the guide articles, the guides index and the wholesale (retailers) page,
in English and Hindi, and adds them to sitemap.xml.

    python3 tools/build-guides.py      (run after build-collections.py)

Words live in tools/guides_data.py. The look reuses the collection page styles.
"""
import importlib.util
import json
import os
import re
import sys
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
_spec = importlib.util.spec_from_file_location("bc", os.path.join(HERE, "build-collections.py"))
bc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bc)

from guides_data import GUIDES, INDEX, SIZE_PAGE, UPDATED, WHOLESALE, WORDS  # noqa: E402

ROOT, SITE, WA, UI, BY_SLUG, e = bc.ROOT, bc.SITE, bc.WA, bc.UI, bc.BY_SLUG, bc.e
BY_GUIDE = {g["slug"]: g for g in GUIDES}

with open(os.path.join(HERE, "collection-template.html"), encoding="utf-8") as f:
    _t = f.read()
BASE_CSS = _t[_t.index("<style>") + len("<style>"):_t.index("</style>")]

EXTRA_CSS = """
    /* Article pages */
    .hero.small .wrap { grid-template-columns:1fr 1.25fr; }
    .hero.small h1 { font-size:clamp(40px,5vw,64px); }
    .meta { font-size:13px; color:rgba(255,255,255,.55); margin-top:16px; }
    .article { max-width:760px; margin:0 auto; padding:56px 20px 0; }
    .article h2 { font-size:clamp(28px,3.4vw,38px); margin:40px 0 12px; }
    .article h2:first-child { margin-top:0; }
    .article p, .article li { font-size:17px; }
    .article ul, .article ol { margin:8px 0 8px 22px; color:var(--mid); }
    .article li { margin:6px 0; }
    .article li::marker { color:var(--red); }
    .article b { color:var(--char); font-weight:500; }
    .tip { background:var(--blush); border-left:3px solid var(--red); padding:18px 20px; margin:28px 0; }
    .tip p { color:var(--char); font-size:16px; }
    .table-wrap { overflow-x:auto; margin:16px 0 8px; }
    table { width:100%; border-collapse:collapse; background:#fff; font-size:15px; min-width:520px; }
    th, td { text-align:left; padding:11px 14px; border-bottom:1px solid var(--border); vertical-align:top; }
    th { font-size:11px; letter-spacing:.12em; text-transform:uppercase; color:var(--red); font-weight:500; background:var(--blush); }
    td { color:var(--mid); }
    td:first-child { color:var(--char); font-weight:500; }
    .cards { display:grid; grid-template-columns:repeat(3,1fr); gap:16px; margin-top:24px; }
    .card { background:#fff; border:1px solid var(--border); text-decoration:none; display:flex; flex-direction:column; }
    .card img { aspect-ratio:4/3; object-fit:cover; object-position:top; width:100%; }
    .card div { padding:18px 18px 22px; }
    .card h3 { color:var(--char); font-size:24px; }
    .card p { font-size:14px; margin-top:6px; }
    .card span { display:inline-block; margin-top:12px; font-size:12px; letter-spacing:.1em; text-transform:uppercase; color:var(--red); font-weight:500; }
    .guide-links { list-style:none; margin-top:12px; }
    .guide-links li { border-bottom:1px solid var(--rule); }
    .guide-links a { display:block; padding:14px 0; text-decoration:none; font-family:'Cormorant Garamond','Hind',serif; font-size:22px; color:var(--char); }
    .guide-links a:hover { color:var(--red); }
    .buy .btn-wa { margin-top:24px; }
    .more .grid.rel { grid-template-columns:repeat(var(--n),1fr); max-width:920px; }
    @media (max-width:900px) {
      .hero.small .wrap { grid-template-columns:1fr; }
      .hero.small .hero-img { aspect-ratio:4/3; }
      .cards { grid-template-columns:1fr; }
      .more .grid.rel { grid-template-columns:none; }
      .article { padding-top:40px; }
    }
"""

LINK = re.compile(r"\[\[([a-z:-]+)\|([^\]]+)\]\]")


def url(slug, lang):
    return f"{slug}{UI[lang]['suffix']}.html"


def link_target(key, lang):
    if key.startswith("g:"):
        if key[2:] not in BY_GUIDE:
            raise SystemExit(f"Unknown guide link: {key}")
        return "./" + url(key[2:], lang)
    if key == "contact":
        return "./" + UI[lang]["contact"] + "#contactForm"
    if key == "size-chart":
        return "./" + url(SIZE_PAGE["slug"], lang)
    if key == "wholesale":
        return "./" + url(WHOLESALE["slug"], lang)
    if key not in BY_SLUG:
        raise SystemExit(f"Unknown collection link: {key}")
    return "./" + url(key, lang)


def rich(text, lang):
    out, last = [], 0
    for m in LINK.finditer(text):
        out.append(e(text[last:m.start()]))
        out.append(f'<a href="{link_target(m.group(1), lang)}">{e(m.group(2))}</a>')
        last = m.end()
    out.append(e(text[last:]))
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", "".join(out))


def plain(text):
    return re.sub(r"\*\*(.+?)\*\*", r"\1", LINK.sub(lambda m: m.group(2), text))


def blocks(body, lang):
    html = []
    for b in body:
        kind = b[0]
        if kind == "h2":
            html.append(f"<h2>{e(b[1])}</h2>")
        elif kind == "p":
            html.append(f"<p>{rich(b[1], lang)}</p>")
        elif kind in ("ul", "ol"):
            items = "".join(f"<li>{rich(i, lang)}</li>" for i in b[1])
            html.append(f"<{kind}>{items}</{kind}>")
        elif kind == "tip":
            html.append(f'<div class="tip"><p>{rich(b[1], lang)}</p></div>')
        elif kind == "table":
            head = "".join(f"<th>{e(h)}</th>" for h in b[1])
            rows = "".join("<tr>" + "".join(f"<td>{rich(c, lang)}</td>" for c in r) + "</tr>" for r in b[2])
            html.append(f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
        else:
            raise SystemExit(f"Unknown block: {kind}")
    return "\n        ".join(html)


def faq_html(faq, lang):
    return "\n          ".join(
        f"<details{' open' if i == 0 else ''}><summary>{e(q)}</summary><p>{rich(a, lang)}</p></details>"
        for i, (q, a) in enumerate(faq))


def head(page, t, lang, graph):
    u = UI[lang]
    page_url = SITE + url(page["slug"], lang)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1).replace("</", "<\\/")
    return f"""<meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{e(t['title'])}</title>
  <meta name="description" content="{e(t['desc'])}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{page_url}">
  <link rel="alternate" hreflang="en-IN" href="{SITE}{url(page['slug'], 'en')}">
  <link rel="alternate" hreflang="hi-IN" href="{SITE}{url(page['slug'], 'hi')}">
  <link rel="alternate" hreflang="x-default" href="{SITE}{url(page['slug'], 'en')}">
  <meta property="og:type" content="{'article' if page.get('body_type') == 'article' else 'website'}">
  <meta property="og:site_name" content="Zenia">
  <meta property="og:locale" content="{u['locale']}">
  <meta property="og:title" content="{e(t['title'].rsplit(' | ', 1)[0])}">
  <meta property="og:description" content="{e(t['desc'])}">
  <meta property="og:url" content="{page_url}">
  <meta property="og:image" content="{SITE}{page['image']}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/png" href="./favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;1,300;1,400&family=DM+Sans:wght@300;400;500&family=Hind:wght@300;400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="./zenia-enquiry.css">
  <script src="./zenia-enquiry.js" defer></script>
  {bc.CLARITY}
  <script type="application/ld+json">
{ld}
  </script>
  <style>{BASE_CSS}{EXTRA_CSS}  </style>"""


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": link} for i, (n, link) in enumerate(items, 1)]}


def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faq]}


def page(page, lang, title_parts, label, lead, meta, hero_ctas, main, crumbs):
    u, w = UI[lang], WORDS[lang]
    other = "hi" if lang == "en" else "en"
    home = "./" + (u["home"] if u["home"] != "./" else "")
    crumb_html = " › ".join([f'<a href="{c[1]}">{e(c[0])}</a>' for c in crumbs[:-1]] + [e(crumbs[-1][0])])
    meta_html = f'<p class="meta">{e(meta)}</p>' if meta else ""
    return f"""<!DOCTYPE html>
<html lang="{u['lang']}">

<head>
  {{HEAD}}
</head>

<body>
  <header><div class="wrap">
    <a class="logo" href="{home}"><img src="./Assets/ZeniaTransparentText.webp" alt="Zenia nightwear" width="300" height="300"></a>
    <nav><a href="./{url('guides', lang)}">{e(w['guides'])}</a><a class="hide-sm" href="{home}#collections">{e(u['nav_collections'])}</a><a class="lang" href="./{url(page['slug'], other)}" hreflang="{UI[other]['lang']}" lang="{UI[other]['lang']}" aria-label="{e(u['switch_label'])}">{e(u['switch'])}</a></nav>
  </div></header>

  <main>
    <section class="hero small"><div class="wrap">
      <div class="hero-img">{bc.img(page['image'], lang, eager=True)}</div>
      <div class="hero-text">
        <nav class="crumbs" aria-label="Breadcrumb">{crumb_html}</nav>
        <p class="label gold">{e(label)}</p>
        <h1>{e(title_parts[0])} <em>{e(title_parts[1])}</em></h1>
        <p class="lead">{e(lead)}</p>
        {meta_html}{hero_ctas}
      </div>
    </div></section>
{main}
  </main>

  <footer><p>{e(u['footer'].format(year=bc.YEAR))} · <a href="./{url('guides', lang)}">{e(w['all_guides'])}</a> · <a href="./{url(SIZE_PAGE['slug'], lang)}">{e(SIZE_PAGE[lang]['label'])}</a> · <a href="./{url(WHOLESALE['slug'], lang)}">{e(w['retailers'])}</a> · <a href="./about-zenia.html">{e(u['about_link'])}</a> · <a href="./privacy.html">{e(u['privacy'])}</a></p></footer>
</body>

</html>
"""


def related_cards(slugs, lang):
    return "\n          ".join(
        f'<a href="./{url(s, lang)}">{bc.img(BY_SLUG[s]["hero"], lang, alt="")}<span>{e(BY_SLUG[s][lang]["card"])}</span></a>'
        for s in slugs)


def wa_btn(text, label):
    return f'<a class="btn btn-wa" href="https://wa.me/{WA}?text={quote(text)}">{bc.WA_ICON}{e(label)}</a>'


def build_guide(g, lang):
    t, u, w = g[lang], UI[lang], WORDS[lang]
    home_abs = u["home_abs"]
    page_url = SITE + url(g["slug"], lang)
    crumbs = [(u["crumb_home"], "./" + (u["home"] if u["home"] != "./" else "")),
              (w["guides"], "./" + url("guides", lang)), (t["card"], "")]
    graph = [
        {"@type": "Article", "@id": page_url + "#article", "headline": t["card"], "description": t["desc"],
         "inLanguage": u["hreflang"], "image": SITE + g["image"], "datePublished": UPDATED, "dateModified": UPDATED,
         "mainEntityOfPage": page_url,
         "author": {"@type": "Organization", "name": "Zenia", "url": SITE},
         "publisher": {"@type": "Organization", "name": "Zenia", "legalName": "Sachin Creation", "url": SITE,
                       "logo": {"@type": "ImageObject", "url": SITE + "Assets/ZeniaLogoTransparent.webp"}}},
        crumbs_ld([(u["crumb_home"], home_abs), (w["guides"], SITE + url("guides", lang)), (t["card"], page_url)]),
        faq_ld(t["faq"]),
    ]
    others = [o for o in GUIDES if o["slug"] != g["slug"]]
    more = "".join(f'<li><a href="./{url(o["slug"], lang)}">{e(o[lang]["card"])} →</a></li>' for o in others)
    main = f"""
    <article class="article">
        {blocks(t['body'], lang)}
    </article>

    <div class="wrap">
      <section class="block more">
        <p class="label">{e(u['label_more'])}</p>
        <h2>{e(w['related_h2'])}</h2>
        <div class="grid rel" style="--n:{len(g['related'])}">
          {related_cards(g['related'], lang)}
        </div>
      </section>

      <section class="block faq">
        <div><p class="label">{e(u['label_faq'])}</p><h2>{e(w['faq_h2'])}</h2></div>
        <div>
          {faq_html(t['faq'], lang)}
        </div>
      </section>
    </div>

    <section class="buy"><div class="wrap">
      <p class="label gold">{e(u['label_top'])}</p>
      <h2>{e(w['where_h2'])}</h2>
      <p class="intro">{w['where_p']}</p>
      {wa_btn(w['where_wa'], w['where_btn'])}
    </div></section>

    <div class="wrap">
      <section class="block">
        <p class="label">{e(w['label'])}</p>
        <h2>{e(w['more_guides'])}</h2>
        <ul class="guide-links">{more}<li><a href="./{url(WHOLESALE['slug'], lang)}">{e(WHOLESALE[lang]['card'])} →</a></li></ul>
      </section>
    </div>"""
    meta = f"{w['updated']} · {t['read']}"
    out = page(g, lang, t["h1"], w["label"], t["lead"], meta, "", main, crumbs)
    return out.replace("{HEAD}", head(dict(g, body_type="article"), t, lang, graph))


def build_wholesale(lang):
    g, t, u, w = WHOLESALE, WHOLESALE[lang], UI[lang], WORDS[lang]
    page_url = SITE + url(g["slug"], lang)
    crumbs = [(u["crumb_home"], "./" + (u["home"] if u["home"] != "./" else "")), (t["card"], "")]
    graph = [
        {"@type": "WebPage", "@id": page_url, "url": page_url, "name": t["title"].rsplit(" | ", 1)[0],
         "description": t["desc"], "inLanguage": u["hreflang"], "primaryImageOfPage": SITE + g["image"],
         "about": {"@type": "Organization", "name": "Zenia", "legalName": "Sachin Creation", "url": SITE,
                   "address": {"@type": "PostalAddress", "addressLocality": "Mumbai", "addressRegion": "Maharashtra", "addressCountry": "IN"}}},
        crumbs_ld([(u["crumb_home"], u["home_abs"]), (t["card"], page_url)]),
        faq_ld(t["faq"]),
    ]
    contact = "./" + u["contact"] + "#contactForm"
    ctas = f"""<div class="ctas">
          <a class="btn btn-wa" style="background:var(--red)" href="{contact}">{e(t['cta_btn'])}</a>
          {wa_btn(t['wa_text'], t['cta_wa'])}
        </div>"""
    main = f"""
    <article class="article">
        {blocks(t['body'], lang)}
    </article>

    <div class="wrap">
      <section class="block faq">
        <div><p class="label">{e(u['label_faq'])}</p><h2>{e(w['faq_h2'])}</h2></div>
        <div>
          {faq_html(t['faq'], lang)}
        </div>
      </section>

      <section class="biz">
        <div><h2>{e(t['cta_h2'])}</h2><p>{e(t['cta_p'])}</p></div>
        <a class="btn" href="{contact}">{e(t['cta_btn'])}</a>
      </section>
    </div>"""
    out = page(g, lang, t["h1"], t["label"], t["lead"], "", ctas, main, crumbs)
    return out.replace("{HEAD}", head(g, t, lang, graph))


def build_index(lang):
    g, t, u, w = INDEX, INDEX[lang], UI[lang], WORDS[lang]
    page_url = SITE + url(g["slug"], lang)
    crumbs = [(u["crumb_home"], "./" + (u["home"] if u["home"] != "./" else "")), (w["guides"], "")]
    graph = [
        {"@type": "CollectionPage", "@id": page_url, "url": page_url, "name": t["title"].rsplit(" | ", 1)[0],
         "description": t["desc"], "inLanguage": u["hreflang"],
         "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": i, "name": x[lang]["card"], "url": SITE + url(x["slug"], lang)}
             for i, x in enumerate(GUIDES, 1)]}},
        crumbs_ld([(u["crumb_home"], u["home_abs"]), (w["guides"], page_url)]),
    ]
    cards = "\n          ".join(
        f'<a class="card" href="./{url(x["slug"], lang)}">{bc.img(x["image"], lang, alt="")}'
        f'<div><h3>{e(x[lang]["card"])}</h3><p>{e(x[lang]["desc"])}</p><span>{e(w["read_guide"])}</span></div></a>'
        for x in GUIDES)
    main = f"""
    <div class="wrap">
      <section class="block">
        <div class="cards">
          {cards}
        </div>
      </section>

      <section class="block">
        <p class="label">{e(WHOLESALE[lang]['label'])}</p>
        <h2>{e(WHOLESALE[lang]['cta_h2'])}</h2>
        <p>{e(WHOLESALE[lang]['cta_p'])} <a href="./{url(WHOLESALE['slug'], lang)}">{e(WHOLESALE[lang]['card'])} →</a></p>
      </section>
    </div>"""
    out = page(g, lang, t["h1"], w["label"], t["lead"], "", "", main, crumbs)
    return out.replace("{HEAD}", head(g, t, lang, graph))


def build_sizes(lang):
    g, t, u, w = SIZE_PAGE, SIZE_PAGE[lang], UI[lang], WORDS[lang]
    sw = bc.SIZE_WORDS[lang]
    page_url = SITE + url(g["slug"], lang)
    crumbs = [(u["crumb_home"], "./" + (u["home"] if u["home"] != "./" else "")), (t["card"], "")]
    graph = [
        {"@type": "WebPage", "@id": page_url, "url": page_url, "name": t["title"].rsplit(" | ", 1)[0],
         "description": t["desc"], "inLanguage": u["hreflang"], "primaryImageOfPage": SITE + g["image"],
         "isPartOf": {"@type": "WebSite", "name": "Zenia", "url": SITE},
         "publisher": {"@type": "Organization", "name": "Zenia", "legalName": "Sachin Creation", "url": SITE}},
        crumbs_ld([(u["crumb_home"], u["home_abs"]), (t["card"], page_url)]),
        faq_ld(t["faq"]),
    ]
    charts = [x for slug in bc.SIZE_CHARTS for x in bc.SIZE_CHARTS[slug]]
    ctas = f"""<div class="ctas">
          <a class="btn btn-wa" style="background:var(--red)" href="./Assets/zenia-size-chart.pdf">{e(sw['pdf'])}</a>
          {wa_btn(t['wa_text'], t['wa_btn'])}
        </div>"""
    main = f"""
    <div class="wrap">
      <section class="block" id="size-chart">
        <p class="label">{e(sw['label'])}</p>
        <h2>{e(t['tables_h2'])}</h2>
        <p>{e(sw['intro'])}</p>
        <div class="sizes">
          {bc.size_cards(charts, lang)}
        </div>
      </section>

      <section class="block">
        <p class="label">{e(sw['flat'])}</p>
        <h2>{e(t['how_h2'])}</h2>
        {bc.size_how(lang)}
      </section>

      <section class="block more">
        <p class="label">{e(u['label_more'])}</p>
        <h2>{e(t['shop_h2'])}</h2>
        <div class="grid rel" style="--n:{len(bc.SIZE_CHARTS)}">
          {related_cards(list(bc.SIZE_CHARTS), lang)}
        </div>
      </section>

      <section class="block faq">
        <div><p class="label">{e(u['label_faq'])}</p><h2>{e(w['faq_h2'])}</h2></div>
        <div>
          {faq_html(t['faq'], lang)}
        </div>
      </section>
    </div>

    <section class="buy"><div class="wrap">
      <p class="label gold">{e(u['label_top'])}</p>
      <h2>{e(w['where_h2'])}</h2>
      <p class="intro">{w['where_p']}</p>
      {wa_btn(w['where_wa'], w['where_btn'])}
    </div></section>"""
    out = page(g, lang, t["h1"], t["label"], t["lead"], "", ctas, main, crumbs)
    return out.replace("{HEAD}", head(g, t, lang, graph))


def all_pages():
    for lang in ("en", "hi"):
        yield url("guides", lang), build_index(lang)
        for g in GUIDES:
            yield url(g["slug"], lang), build_guide(g, lang)
        yield url(WHOLESALE["slug"], lang), build_wholesale(lang)
        yield url(SIZE_PAGE["slug"], lang), build_sizes(lang)


def add_to_sitemap():
    path = os.path.join(ROOT, "sitemap.xml")
    s = open(path, encoding="utf-8").read()
    s = re.sub(r"  <url>\n    <loc>[^<]*(guides|wholesale-nightwear|size-chart|" + "|".join(g["slug"] for g in GUIDES) + r")[^<]*</loc>.*?</url>\n", "", s, flags=re.S)
    entries = []
    for slug, pr in [("guides", ("0.6", "0.5")), (WHOLESALE["slug"], ("0.7", "0.6")), (SIZE_PAGE["slug"], ("0.6", "0.5"))] + [(g["slug"], ("0.6", "0.5")) for g in GUIDES]:
        for lang, p in zip(("en", "hi"), pr):
            entries.append(f"""  <url>
    <loc>{SITE}{url(slug, lang)}</loc>
    <lastmod>{bc.TODAY}</lastmod>
    <priority>{p}</priority>
    <xhtml:link rel="alternate" hreflang="en-IN" href="{SITE}{url(slug, 'en')}"/>
    <xhtml:link rel="alternate" hreflang="hi-IN" href="{SITE}{url(slug, 'hi')}"/>
  </url>
""")
    s = s.replace("</urlset>", "".join(entries) + "</urlset>")
    open(path, "w", encoding="utf-8", newline="\n").write(s)


if __name__ == "__main__":
    for c in bc.COLLECTIONS:
        bc.prepare(c)  # resolves each collection's photos (used for the "shop the collections" cards)
    for name, html in all_pages():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("wrote", name)
    add_to_sitemap()
    print("updated sitemap.xml")
