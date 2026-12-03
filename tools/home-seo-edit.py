"""One-off: home page SEO edits for index.html and index-hi.html (keeps CRLF)."""
import json
import re
import sys

SITE = "https://wearzenia.com/"
CARDS = ["nighties", "kaftans", "coord-sets", "night-suits", "midi-dresses", "feeding-nighties", "short-kaftans", "fancy-nightwear"]

CFG = {
    "index.html": {
        "suffix": "",
        "title": "Women's Nightwear — Nighties, Kaftans &amp; Night Suits | Zenia®",
        "og": "Women's Nightwear — Nighties, Kaftans & Night Suits | Zenia®",
        "eyebrow_old": '<p class="hero-eyebrow">Zenia® Loungewear</p>',
        "h1": "Women's nightwear &amp; loungewear",
        "intro": "Nighties, kaftans, night suits, co-ord sets and more — comfortable sleepwear and loungewear for women.",
        "names": ["Nighties", "Kaftans", "Co-ord Sets", "Night Suits", "Midi Dresses", "Feeding Nighty", "Short Kaftans", "Fancy Nightwear"],
        "old_names": ["Nighties", "Kaftans", "Co-ord Sets", "Night Suits", "Midi", "Feeding Nighty", "Short Kaftans", "Fancy"],
        "view": ["View all nighties", "View all kaftans", "View all co-ord sets", "View all night suits", "View all midi dresses", "View all feeding nighties", "View all short kaftans", "View all fancy nightwear"],
        "list_name": "Zenia women's nightwear collections",
        "footer_names": ["Nighties", "Kaftans", "Co-ord Sets", "Night Suits", "Midi Dresses", "Feeding Nighties", "Short Kaftans", "Fancy Nightwear"],
        "lang_h2": "Select your language",
    },
    "index-hi.html": {
        "suffix": "-hi",
        "title": "महिलाओं के नाइटवियर — नाइटी, काफ्तान और नाइट सूट | Zenia®",
        "og": "महिलाओं के नाइटवियर — नाइटी, काफ्तान और नाइट सूट | Zenia®",
        "eyebrow_old": '<p class="hero-eyebrow">Zenia® Loungewear</p>',
        "h1": "महिलाओं के नाइटवियर और लाउंजवियर",
        "intro": "नाइटी, काफ्तान, नाइट सूट, को-ऑर्ड सेट और भी बहुत कुछ — महिलाओं के लिए आरामदायक नाइटवियर और लाउंजवियर।",
        "names": ["नाइटीज़", "काफ्तान", "को-ऑर्ड सेट्स", "नाइट सूट्स", "मिडी ड्रेस", "फीडिंग नाइटी", "शॉर्ट काफ्तान", "फैंसी नाइटवियर"],
        "old_names": ["नाइटीज़", "काफ्तान", "को-ऑर्ड सेट्स", "नाइट सूट्स", "मिडी", "फीडिंग नाइटी", "शॉर्ट काफ्तान", "फैंसी (Fancy)"],
        "view": ["सभी नाइटीज़ देखें", "सभी काफ्तान देखें", "सभी को-ऑर्ड सेट्स देखें", "सभी नाइट सूट्स देखें", "सभी मिडी ड्रेस देखें", "सभी फीडिंग नाइटी देखें", "सभी शॉर्ट काफ्तान देखें", "सभी फैंसी नाइटवियर देखें"],
        "list_name": "Zenia महिलाओं के नाइटवियर संग्रह",
        "footer_names": ["नाइटीज़", "काफ्तान", "को-ऑर्ड सेट्स", "नाइट सूट्स", "मिडी ड्रेस", "फीडिंग नाइटी", "शॉर्ट काफ्तान", "फैंसी नाइटवियर"],
        "lang_h2": "अपनी भाषा चुनें",
    },
}


def sub1(pattern, repl, s, flags=0):
    new, n = re.subn(pattern, repl, s, count=1, flags=flags)
    if n != 1:
        sys.exit(f"pattern not found: {pattern[:80]}")
    return new


for fname, c in CFG.items():
    s = open(fname, encoding="utf-8", newline="").read()
    url = lambda slug: f"{slug}{c['suffix']}.html"  # noqa: E731

    # 3. Title + og:title
    s = sub1(r"<title>[^<]*</title>", f"<title>{c['title']}</title>", s)
    s = sub1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{c["og"]}">', s)

    # 2. Eyebrow becomes the H1; poetic headline stays, as a <p>
    s = s.replace(c["eyebrow_old"], f'<h1 class="hero-eyebrow">{c["h1"]}</h1>', 1)
    s = sub1(r'<h1 class="hero-headline serif">(.*?)</h1>', r'<p class="hero-headline serif">\1</p>', s, re.S)

    # 4. Intro line under the collections heading
    s = sub1(r'(<h2 class="section-headline serif" style="font-size:clamp\(36px,3vw,48px\);">.*?</h2>)',
             lambda m: m.group(1) + f'\r\n          <p class="collections-intro">{c["intro"]}</p>', s, re.S)

    # 1 + 4. Card names link to their pages, plus a "View all" link
    for slug, old, new, view in zip(CARDS, c["old_names"], c["names"], c["view"]):
        pat = (r'<h3 class="product-name serif">' + re.escape(old) + r'</h3>(\s*<p class="product-desc">.*?</p>)')
        s = sub1(pat, lambda m: (f'<h3 class="product-name serif"><a href="{url(slug)}">{new}</a></h3>' + m.group(1)
                                 + f'\r\n              <a class="product-more" href="{url(slug)}">{view} →</a>'), s, re.S)

    # Footer collection links -> the 8 pages
    s = sub1(r'(<p class="footer-col-title">[^<]*</p>\s*<ul>)((?:\s*<li><a href="index(?:-hi)?\.html#collections">[^<]*</a></li>){5})',
             lambda m: m.group(1) + "".join(f'\r\n            <li><a href="{url(sl)}">{n}</a></li>' for sl, n in zip(CARDS, c["footer_names"])), s)

    # 5. ItemList structured data
    items = [{"@type": "ListItem", "position": i, "name": n, "url": SITE + url(sl)}
             for i, (sl, n) in enumerate(zip(CARDS, c["footer_names"]), 1)]
    ld = json.dumps({"@context": "https://schema.org", "@type": "ItemList", "name": c["list_name"], "itemListElement": items}, ensure_ascii=False)
    s = sub1(r'(<script type="application/ld\+json">.*?</script>)', lambda m: m.group(1) + f'\r\n  <script type="application/ld+json">\r\n{ld}\r\n</script>', s, re.S)

    # 5. Hidden language popup: heading -> paragraph (keeps the look)
    s = sub1(r'<h2(\s+style="font-family:\'Cormorant Garamond\',serif;font-size:32px;[^"]*">\s*' + re.escape(c["lang_h2"]) + r')</h2>', r'<p\1</p>', s)

    if fname == "index-hi.html":
        # Hindi footer fixes: Explore links point to this page's sections; contact links to the Hindi contact page
        for old_text, anchor in (("हमारी कहानी", "story"), ("संग्रह", "collections"), ("ग्राहक अनुभव", "testimonials"), ("हमें खोजें", "find-us")):
            s = s.replace(f'<li><a href="contact.html">{old_text}</a></li>', f'<li><a href="index-hi.html#{anchor}">{old_text}</a></li>', 1)
        s = s.replace('href="contact.html"', 'href="contact-hi.html"')

    open(fname, "w", encoding="utf-8", newline="").write(s)
    print("edited", fname)
