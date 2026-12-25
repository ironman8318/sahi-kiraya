"""Builds the site into the repo root. Run: python3 src/build.py  (then src/images.py if a city changed)

Text holds both languages as 'Hindi||English'. Hindi pages sit at /<city>/, English ones at /en/<city>/.
Cities live in cities_india.py and cities_world.py. Vrindavan has its own longer page in vrindavan.html.
"""
import html, pathlib, re, sys
from urllib.parse import quote

SRC = pathlib.Path(__file__).parent
ROOT = SRC.parent
sys.path.insert(0, str(SRC))
from art import art
from cities_india import INDIA, IN_HELP
from cities_world import WORLD

BASE = 'https://ironman8318.github.io/sahi-kiraya/'  # change this when a domain is bought
CHECKED = ('25 दिसंबर 2026', '25 December 2026')
UPDATED = '2026-12-25'

VRINDAVAN = dict(slug='vrindavan', name='वृंदावन||Vrindavan', country='भारत||India', region='in', scene='temple', car='rick', board='₹10 · ₹20',
    find='mathura मथुरा banke bihari बांके बिहारी prem mandir up gokul',
    title='वृंदावन ई-रिक्शा और ऑटो किराया 2026, ठगी से बचाव||Vrindavan e-rickshaw and auto fares 2026, scams to avoid',
    head='वृंदावन में ई-रिक्शा का तय किराया: ₹10 या ₹20||Vrindavan’s fixed e-rickshaw fare: ₹10 or ₹20',
    intro='सही रेट क्या है, कहाँ सावधान रहना है, और सामने वाले से क्या बोलना है।||The right price, where to be careful, and what to say back.',
    hook='ई-रिक्शा का तय रेट, VIP दर्शन की ठगी||Fixed e-rickshaw fares, paid-darshan fraud', page='vrindavan.html', date='2026-12-23')
CITIES = [VRINDAVAN] + INDIA + WORLD
HOME = dict(slug='', scene='temple', car='rick', board='₹10 · ₹20', page='home.html',
    title='सही किराया: 29 जगहों का सही रेट और ठगी से बचाव||Sahi Kiraya: fair fares and scam alerts for 29 destinations',
    desc='वृंदावन, दिल्ली, गोवा से बैंकॉक और दुबई तक: टैक्सी का सही किराया, आम ठगी के तरीके और सामने वाले से क्या बोलना है।||From Delhi and Goa to Bangkok and Dubai: fair taxi fares, common tourist scams and what to say back, in Hindi and English.',
    head='नए शहर में सही किराया जानें||Know the fair fare in a new city',
    intro='सही रेट, आम ठगी, और सामने वाले से क्या बोलना है।||The right price, the common tricks, and what to say back.')
assert f'{len(CITIES)} ' in HOME['title']
assert len({c['slug'] for c in CITIES}) == len(CITIES)

def pick(text, i):
    return text.split('||')[i if '||' in text else 0]

def esc(text, i):
    return html.escape(pick(text, i), quote=False)

def pick_page(text, i):
    return re.sub(r'\[\[(.+?)\|\|(.+?)\]\]', lambda m: m[i + 1], text, flags=re.S)

def url(slug, i):
    return BASE + ('en/' if i else '') + (slug + '/' if slug else '')

def say(text, i):
    line = pick(text, i)
    if text.startswith('!'):
        return html.escape(line.lstrip('!'), quote=False)
    line, _, meaning = line.partition(' ~ ')
    out = '“' + html.escape(line, quote=False) + '”'
    return out + (f'<small>{html.escape(meaning, quote=False)}</small>' if meaning else '')

def price(p, i):
    p = esc(p, i)
    return f'<span class="n{" long" if len(p) > 8 else ""}">{p}</span>'

def section(inner, cls='', style=''):
    return f'<section class="band{" " + cls if cls else ""}"{style}><div class="in">\n{inner}\n</div></section>\n'

def city_body(c, i, up):
    T = lambda h, e: (h, e)[i]
    fares = ''.join(f'<div class="r"><span>{esc(l, i)}</span>{price(p, i)}</div>\n' for l, p in c['fares'])
    scams = ''.join(f'<div class="s"><div><h3>{esc(t, i)}</h3><p>{esc(x, i)}</p></div><p class="say">{say(s, i)}</p></div>\n' for t, x, s in c['scams'])
    know = ''.join(f'<li>{esc(k, i)}</li>' for k in c['know'])
    src = ''.join('<li>' + (f'<a href="{html.escape(u)}">{n}</a>' if u else n) + f': {esc(w, i)}</li>\n' for n, u, w in c['src'])
    return (section(f'<h2>{T("सही रेट", "Fair prices")}</h2>\n<div class="fares">\n{fares}</div>\n<p class="note">{esc(c["note"], i)}</p>')
        + section(f'<h2>{T("ऐसा हो तो यह बोलें", "If this happens, say this")}</h2>\n{scams}', style=' style="padding-top:0"')
        + section(f'<h2>{T("यह भी जान लें", "Also good to know")}</h2>\n<ul>{know}</ul>', 'deep')
        + share(c, i, up) + helpline(c, i)
        + section(f'<h2>{T("जानकारी कहाँ से आई", "Where this comes from")}</h2>\n<p>' + T(
            f'{CHECKED[0]} को छपी हुई ख़बरों और वेबसाइटों से मिलाया गया। मौके पर जाकर जाँच अभी बाकी है। हम इलाके और तरीके बताते हैं, किसी होटल, दुकान या गाड़ी वाले का नाम नहीं। ज़्यादातर लोग ईमानदार होते हैं।',
            f'Checked against published news and websites on {CHECKED[1]}. Not yet confirmed in person. We describe areas and methods, and never name a hotel, shop or driver. Most people are honest.')
            + f'</p>\n<ul class="note">\n{src}</ul>'))

def share(c, i, up):
    T = lambda h, e: (h, e)[i]
    wa = quote(f'{pick(c["title"], i)}\n{url(c["slug"], i)}')
    img = f'{up}assets/{c["slug"]}-card.png'
    return (f'<section class="band"><div class="in two card">\n<div><h2>{T("यह कार्ड परिवार को भेजें", "Send this card to your family")}</h2>\n'
        f'<p>{T("एक तस्वीर में सही रेट और जवाब। फ़ोन में सेव करें या WhatsApp पर भेजें।", "The prices and replies in one picture, in Hindi. Save it to your phone or send it on WhatsApp.")}</p>\n'
        f'<div class="btns"><a class="btn" href="{img}" download>{T("कार्ड सेव करें", "Save the card")}</a><a class="btn alt" href="https://wa.me/?text={wa}">{T("पेज WhatsApp पर भेजें", "Share page on WhatsApp")}</a></div></div>\n'
        f'<img src="{img}" width="1080" height="1620" loading="lazy" alt="{T(pick(c["name"], 0) + " के सही रेट और जवाब वाला कार्ड", "Hindi card with prices and replies for " + pick(c["name"], 1))}">\n</div></section>\n')

def helpline(c, i):
    rows = ''.join(f'<div><div class="n">{n}</div><p>{esc(l, i)}</p></div>\n' for n, l in c.get('help', IN_HELP))
    return section(f'<h2>{("परेशानी हो तो फ़ोन करें", "Who to call")[i]}</h2>\n<div class="big">\n{rows}</div>', 'help')

def tiles(cities, i, pre=''):
    return ''.join(f'<li data-find="{html.escape((c["name"] + " " + c["country"] + " " + c["find"]).lower().replace("||", " "))}"><a href="{pre}{c["slug"]}/"><b>{esc(c["name"], i)}</b><span>{esc(c["hook"], i)}</span></a></li>\n' for c in cities)

def more(c, i):
    rest = [x for x in CITIES if x['region'] == c['region'] and x is not c]
    links = ''.join(f'<a href="../{x["slug"]}/">{esc(x["name"], i)}</a>' for x in rest)
    return section(f'<h2>{("और शहर", "More cities")[i]}</h2>\n<div class="chips">{links}<a href="../">{("सभी शहर देखें", "See all cities")[i]}</a></div>', style=' style="padding-top:0"')

def page(c, i):
    slug, lang = c['slug'], ('hi', 'en')[i]
    up = '../' * (bool(slug) + i)
    other = ('../' * (bool(slug) + 1) if i else ('../en/' if slug else 'en/')) + (slug + '/' if slug else '')
    title, head, intro = (pick(c[k], i) for k in ('title', 'head', 'intro'))
    desc = pick(c['desc'], i) if 'desc' in c else f'{head}{("।", ".")[i]} {intro}'
    if 'page' in c:
        body = pick_page((SRC / c['page']).read_text(), i)
        if slug:
            a, b = body.index('<section class="band help">'), body.index('</section>', body.index('<section class="band help">')) + 11
            body = body[:a] + share(c, i, up) + helpline(c, i) + body[b:]
        else:
            body = body.replace('{{INDIA}}', tiles([x for x in CITIES if x['region'] == 'in'], i)).replace('{{WORLD}}', tiles(WORLD, i))
    else:
        body = city_body(c, i, up)
    if slug:
        body += more(c, i)
    label = ('किराया सूची के साथ गाड़ी, और छत पर चश्मा लिए बंदर', 'A vehicle with a fare list, and a monkey on the roof holding glasses')[i]
    pic = art(c['scene'], c['car'], pick(c['board'], i), ('किराया सूची', 'Fare list')[i], label)
    q = lambda s: html.escape(s)
    out = f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{q(title)}</title>
<meta name="description" content="{q(desc)}">
<link rel="canonical" href="{url(slug, i)}">
<link rel="alternate" hreflang="hi" href="{url(slug, 0)}">
<link rel="alternate" hreflang="en" href="{url(slug, 1)}">
<link rel="alternate" hreflang="x-default" href="{url(slug, 0)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{('सही किराया', 'Sahi Kiraya')[i]}">
<meta property="og:locale" content="{('hi_IN', 'en_IN')[i]}">
<meta property="og:title" content="{q(title)}">
<meta property="og:description" content="{q(desc)}">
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
<link rel="stylesheet" href="{up}assets/style.css">
</head>
<body>
<div class="band top"><div class="in"><a class="brand" href="{'../' if slug else './'}">{('सही किराया', 'Sahi Kiraya')[i]}</a><a class="lang" href="{other}" hreflang="{('en', 'hi')[i]}" lang="{('en', 'hi')[i]}">{('English', 'हिन्दी')[i]}</a></div></div>
<header class="band hero"><div class="in"><div class="t">
<h1>{html.escape(head, quote=False)}</h1>
<p>{html.escape(intro, quote=False)}</p>
</div>{pic}</div></header>
<main>
{body}</main>
</body>
</html>
'''
    assert not re.search(r'\[\[|\|\||\{\{| ~ ', out), (slug, lang)
    return out

def build():
    for c in [HOME] + CITIES:
        for i in (0, 1):
            f = ROOT / ('en' if i else '') / c['slug'] / 'index.html'
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(page(c, i))
    (ROOT / 'assets/style.css').write_text((SRC / 'style.css').read_text())
    urls = ''.join(f'<url><loc>{url(c["slug"], i)}</loc><lastmod>{c.get("date", UPDATED)}</lastmod></url>\n' for c in [HOME] + CITIES for i in (0, 1))
    (ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
    (ROOT / '404.html').write_text(f'<!doctype html><html lang="hi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>पेज नहीं मिला</title><body style="font:18px/1.6 sans-serif;background:#ffc629;color:#10262c;padding:15vh 24px;text-align:center"><h1>पेज नहीं मिला</h1><p>Page not found</p><p><a style="color:inherit" href="{BASE}">सही किराया: होम पेज</a></p></body></html>\n')
    (ROOT / '.nojekyll').write_text('')

if __name__ == '__main__':
    build()
    print(len(CITIES), 'cities built')
