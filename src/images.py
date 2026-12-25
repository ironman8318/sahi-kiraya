"""Draws the WhatsApp card and link preview for each city. Needs Playwright, Pillow and the fonts:
npm i @fontsource/baloo-2 @fontsource/mukta ; python3 src/images.py path/to/node_modules [slug ...]"""
import io, pathlib, re, sys
from PIL import Image
from playwright.sync_api import sync_playwright
import build as B
from art import art

NM = pathlib.Path(sys.argv[1]).resolve()
ONLY = set(sys.argv[2:])
OUT = B.ROOT / 'assets'
FF = ''
for fam, pkg, ws in (('Baloo 2', 'baloo-2', (600, 700, 800)), ('Mukta', 'mukta', (400, 600, 700))):
    for w in ws:
        for sub, rng in (('devanagari', 'U+0900-097F,U+200C-200D,U+20B9,U+25CC'), ('latin', 'U+0000-00FF,U+2013-2014,U+2018-201D,U+20AC'), ('latin-ext', 'U+0100-024F,U+20A0-20A8,U+20AA-20AB,U+20AD-20B8,U+20BA-20C0')):
            p = NM / f'@fontsource/{pkg}/files/{pkg}-{sub}-{w}-normal.woff2'
            if p.exists():
                FF += f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('file://{p}');unicode-range:{rng}}}"
VARS = re.search(r':root\{.*?\}', (B.SRC / 'style.css').read_text())[0]
BASE = f'<!doctype html><meta charset=utf-8><style>{FF}{VARS}*{{box-sizing:border-box;margin:0}}'
SITE = B.BASE.split('//')[1].rstrip('/')

def pic(c):
    return art(c['scene'], c['car'], B.pick(c['board'], 0), 'किराया सूची', '')

def card(c):
    name = B.pick(c['name'], 0)
    fares = ''.join(f'<div><span>{B.esc(l, 0)}</span><b>{B.esc(p, 0)}</b></div>' for l, p in c['fares'][:4])
    rows = ''.join(f'<div class=x><span>{B.esc(t, 0)}</span><span class=q>{B.say(s, 0)}</span></div>' for t, _, s in c['scams'][:5])
    tel = ''.join(f'<span>{B.esc(l, 0).split(",")[0]} <b>{n}</b></span>' for n, l in c['help'][:2])
    return BASE + '''body{width:1080px;height:1620px;background:#ffc629;color:#10262c;font:600 32px/1.32 Mukta;display:flex;flex-direction:column}
h1,h2,b,.q{font-family:'Baloo 2';line-height:1.15}h1{font-size:%dpx;font-weight:800;text-wrap:balance}
.top{display:grid;grid-template-columns:1fr 480px;align-items:end;padding:40px 0 0 56px;overflow:hidden}.top svg{width:480px;display:block;overflow:visible}.top p{font-size:34px;margin:10px 0 64px}
.f{background:#06495a;color:#fff;padding:26px 56px 30px}.f div{display:flex;justify-content:space-between;align-items:center;gap:28px;padding:6px 0}.f b{font-size:44px;font-weight:800;color:#ffc629;white-space:nowrap}
.w{background:#fff;flex:1;padding:26px 56px;display:flex;flex-direction:column;justify-content:space-evenly}h2{font-size:46px;font-weight:800;color:#c4125a}
.x{display:grid;grid-template-columns:350px 1fr;gap:28px;align-items:center}.q{font-weight:700;font-size:33px;background:#ffc629;border-radius:24px 24px 24px 5px;padding:12px 24px}.q small{display:block;font:600 25px/1.3 Mukta}
.b{background:#c4125a;color:#fff;padding:22px 56px 24px}.b b{font-size:46px;font-weight:800}.b div{display:flex;justify-content:space-between;align-items:baseline}.b p{font-size:24px;margin-top:4px}
</style>''' % (76 if len(name) < 9 else 58 if len(name) < 16 else 48) + f'''<div class=top><div><h1>{name} जा रहे हैं?</h1><p>पहले सही रेट देख लें</p></div>{pic(c)}</div>
<div class=f>{fares}</div><div class=w><h2>ऐसा हो तो यह बोलें</h2>{rows}</div>
<div class=b><div>{tel}</div><p>दाम अनुमानित हैं और बदल सकते हैं। जानकारी: {B.CHECKED[0]}<br>{SITE}/{c["slug"]}</p></div>'''

def link(c):
    head = B.pick(c['name'], 0) if c['slug'] else 'नए शहर में सही किराया जानें'
    sub = B.esc(c['hook'], 0) if c['slug'] else 'सही रेट और सही जवाब'
    size = 92 if len(head) < 10 else 72
    return BASE + f'''body{{width:1200px;height:630px;background:#ffc629;color:#10262c;overflow:hidden;position:relative}}svg{{position:absolute;right:30px;bottom:0;width:640px;overflow:visible}}div{{position:absolute;z-index:1;left:60px;top:56px;width:540px}}h1{{font:800 {size}px/1.12 'Baloo 2'}}p{{font:600 38px/1.35 Mukta;margin-top:16px;width:440px}}b{{font:800 34px 'Baloo 2';color:#c4125a}}</style>{pic(c)}<div><b>सही किराया</b><h1>{head}</h1><p>{sub}</p></div>'''

def save(page, name):
    im = Image.open(io.BytesIO(page.screenshot())).convert('RGB').quantize(128, dither=Image.Dither.NONE)
    im.save(OUT / name, optimize=True)

with sync_playwright() as p:
    b = p.chromium.launch()
    tmp = pathlib.Path('/tmp/sk.html')
    for c in [B.HOME] + B.CITIES:
        s = c['slug'] or 'home'
        if ONLY and s not in ONLY:
            continue
        jobs = [(link(c), f'{s}-share.png', 1200, 630)]
        if 'scams' in c:
            jobs.append((card(c), f'{s}-card.png', 1080, 1620))
        for doc, name, w, h in jobs:
            tmp.write_text(doc)
            g = b.new_page(viewport={'width': w, 'height': h})
            g.goto(f'file://{tmp}')
            g.evaluate('document.fonts.ready')
            g.wait_for_timeout(150)
            size = g.evaluate('[document.documentElement.scrollWidth, document.documentElement.scrollHeight]')
            if size != [w, h]:
                print('OVERFLOW', name, size)
            save(g, name)
            g.close()
    b.close()
