"""Builds the site into the repo root. Run: python3 src/build.py

Page bodies hold both languages as [[Hindi||English]]. Hindi pages sit at /<page>/,
English ones at /en/<page>/. To add a city: write src/<city>.html, add it to PAGES,
add assets/<city>-card.png and assets/<city>-share.png, and link it from src/home.html.
"""
import pathlib, re
from urllib.parse import quote

SRC = pathlib.Path(__file__).parent
ROOT = SRC.parent
BASE = 'https://ironman8318.github.io/sahi-kiraya/'  # change this when a domain is bought
UPDATED = '2026-12-23'

# slug: (title, description, heading, intro), each as (Hindi, English)
PAGES = {
    '': (('सही किराया: शहर का सही रेट और ठगी से बचाव', 'Sahi Kiraya: fair fares and scam alerts by city'),
         ('ऑटो और ई-रिक्शा का सही किराया, आम ठगी के तरीके और सामने वाले से क्या बोलना है। हिंदी और अंग्रेज़ी में, शहर के हिसाब से।',
          'Fair auto and e-rickshaw fares, common tourist scams and what to say back. City by city, in Hindi and English.'),
         ('नए शहर में सही किराया जानें', 'Know the fair fare in a new city'),
         ('सही रेट, आम ठगी, और सामने वाले से क्या बोलना है।', 'The right price, the common tricks, and what to say back.')),
    'vrindavan': (('वृंदावन ई-रिक्शा और ऑटो किराया 2026, ठगी से बचाव', 'Vrindavan e-rickshaw and auto fares 2026, scams to avoid'),
         ('वृंदावन में ई-रिक्शा का तय किराया ₹10 या ₹20 है। रूट के हिसाब से रेट, मथुरा जंक्शन से ऑटो किराया, पार्किंग, दर्शन का समय और ठगी से बचने के तरीके।',
          'Vrindavan e-rickshaws have a fixed fare of ₹10 or ₹20. Route-wise rates, auto fares from Mathura Junction, parking, temple timings and scams to avoid.'),
         ('वृंदावन में ई-रिक्शा का तय किराया: ₹10 या ₹20', 'Vrindavan’s fixed e-rickshaw fare: ₹10 or ₹20'),
         ('सही रेट क्या है, कहाँ सावधान रहना है, और सामने वाले से क्या बोलना है।', 'The right price, where to be careful, and what to say back.')),
}
CARD = '''<section class="band" style="padding-top:0"><div class="in two card">
<div><h2>[[यह कार्ड परिवार को भेजें||Send this card to your family]]</h2>
<p>[[एक तस्वीर में सही रेट और जवाब। फ़ोन में सेव करें या WhatsApp पर भेजें।||The fares and replies in one picture, in Hindi. Save it to your phone or send it on WhatsApp.]]</p>
<div class="btns"><a class="btn" href="{up}assets/{slug}-card.png" download>[[कार्ड सेव करें||Save the card]]</a><a class="btn alt" href="https://wa.me/?text={wa}">[[पेज WhatsApp पर भेजें||Share page on WhatsApp]]</a></div></div>
<img src="{up}assets/{slug}-card.png" width="1080" height="1620" loading="lazy" alt="[[वृंदावन के सही रेट और जवाब वाला कार्ड||Hindi card with Vrindavan fares and replies]]">
</div></section>
'''

def pick(text, i):
    return re.sub(r'\[\[(.+?)\|\|(.+?)\]\]', lambda m: m[i + 1], text, flags=re.S)

def url(slug, i):
    return BASE + ('en/' if i else '') + (slug + '/' if slug else '')

def build():
    css = (SRC / 'style.css').read_text()
    svg = (SRC / 'rickshaw.svg').read_text()
    for slug, (title, desc, head, intro) in PAGES.items():
        for i, lang in enumerate(('hi', 'en')):
            up = '../' * (bool(slug) + i)          # path back to the site root
            home = '../' if slug else './'         # home page in the same language
            other = ('../' * (bool(slug) + 1) if i else ('../en/' if slug else 'en/')) + (slug + '/' if slug else '')
            body = (SRC / f'{slug or "home"}.html').read_text()
            if slug:
                cut = body.index('<section class="band help">')
                body = body[:cut] + CARD.format(up=up, slug=slug, wa=quote(f'{title[i]}\n{url(slug, i)}')) + body[cut:]
            art = svg.replace('aria-label="E-rickshaw with a fare board, and a monkey on the roof holding a pair of glasses"',
                              'aria-label="' + ('ई-रिक्शा, किराया सूची और छत पर चश्मा लिए बंदर', 'E-rickshaw with a fare list and a monkey holding glasses')[i] + '"')
            html = f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title[i]}</title>
<meta name="description" content="{desc[i]}">
<link rel="canonical" href="{url(slug, i)}">
<link rel="alternate" hreflang="hi" href="{url(slug, 0)}">
<link rel="alternate" hreflang="en" href="{url(slug, 1)}">
<link rel="alternate" hreflang="x-default" href="{url(slug, 0)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{('सही किराया', 'Sahi Kiraya')[i]}">
<meta property="og:locale" content="{('hi_IN', 'en_IN')[i]}">
<meta property="og:title" content="{title[i]}">
<meta property="og:description" content="{desc[i]}">
<meta property="og:url" content="{url(slug, i)}">
<meta property="og:image" content="{BASE}assets/{slug or 'home'}-share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffc629" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0f3d49" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{up}assets/icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;700;800&amp;family=Mukta:wght@400;600;700&amp;display=swap">
<style>
{css}</style>
</head>
<body>
<div class="band top"><div class="in"><a class="brand" href="{home}">{('सही किराया', 'Sahi Kiraya')[i]}</a><a class="lang" href="{other}" hreflang="{('en', 'hi')[i]}" lang="{('en', 'hi')[i]}">{('English', 'हिन्दी')[i]}</a></div></div>
<header class="band hero"><div class="in"><div class="t">
<h1>{head[i]}</h1>
<p>{intro[i]}</p>
</div>{art}</div></header>
<main>
{pick(body, i)}</main>
</body>
</html>
'''
            assert '[[' not in html
            out = ROOT / ('en' if i else '') / slug / 'index.html'
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(html)
    urls = ''.join(f'<url><loc>{url(s, i)}</loc><lastmod>{UPDATED}</lastmod></url>\n' for s in PAGES for i in (0, 1))
    (ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
    (ROOT / '404.html').write_text(f'<!doctype html><html lang="hi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>पेज नहीं मिला</title><body style="font:18px/1.6 sans-serif;background:#ffc629;color:#10262c;padding:15vh 24px;text-align:center"><h1>पेज नहीं मिला</h1><p>Page not found</p><p><a style="color:inherit" href="{BASE}">सही किराया: होम पेज</a></p></body></html>\n')
    (ROOT / '.nojekyll').write_text('')

if __name__ == '__main__':
    build()
