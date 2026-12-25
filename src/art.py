"""The drawing at the top of every page: a skyline, a vehicle with a fare board, and the monkey."""
import pathlib
L = (pathlib.Path(__file__).parent / 'rickshaw.svg').read_text().splitlines()
TEMPLE = L[1]
ROAD, SHADOW = L[2], L[3]
WHEELS = next(x for x in L if x.startswith('<g><circle cx="176"'))
MONKEY = next(x for x in L if 'cx="184" cy="30"' in x)
b = next(i for i, x in enumerate(L) if x.startswith('<g transform="rotate(-2'))
RICK = '\n'.join(L[4:b])
RICK_FRONT = L[L.index(WHEELS) + 1]

def g(*p):
    return '<g fill="var(--far)">' + ''.join(p) + '</g>'

SCENES = {
 'temple': TEMPLE,
 'domes': g('<path d="M196 400V236h248v164z"/><path d="M238 238q-34-86 82-150q116 64 82 150z"/><path d="M316 92h8V56h-8z"/><path d="M34 400V130q14-26 28 0v270zM578 400V130q14-26 28 0v270z"/><path d="M112 400V282q32-50 64 0v118zM464 400V282q32-50 64 0v118z"/>'),
 'beach': g('<circle cx="540" cy="150" r="62"/><path d="M56 400q24-120 6-226l14-4q22 110 6 230z"/><path d="M68 176q-52-44-84 8q40-26 84-8zM68 176q-20-70-70-54q46 10 70 54zM68 176q20-72 74-56q-50 12-74 56zM68 176q60-34 82 22q-40-32-82-22z"/><path d="M590 400q-14-80 2-150l12 3q-14 70 0 147z"/><path d="M598 254q-46-32-68 12q34-20 68-12zM598 254q-8-56 42-50q-34 14-42 50z"/>'),
 'hills': g('<path d="M-80 400L70 150l70 104l44-54l110 200z"/><path d="M330 400L500 96l66 116l40-52l160 240z"/>'),
 'city': g('<path d="M10 400V210h70v190zM92 400V140h58v260zM470 400V170h52v230zM530 400V96h22V56h10v40h22v304zM592 400V230h70v170z"/><path d="M160 400V290h300v110z"/>'),
 'pagoda': g('<path d="M36 400V330h108v70zM16 332q74-14 148 0l-26-34H42zM30 298q60-12 120 0l-24-34H54zM44 264q46-10 92 0l-34-58l-12-60l-12 60z"/><path d="M474 400V320h136v80zM450 322q92-16 184 0l-30-40H480zM470 282q72-14 144 0l-28-40h-88zM492 242q50-10 100 0l-38-70l-12-76l-12 76z"/>'),
 'tower': g('<path d="M500 400q48-120 54-330h12q6 210 54 330h-30q-10-50-30-50t-30 50zM520 300h80v14h-80zM538 200h44v12h-44z"/><path d="M10 400V270l20-26h110l20 26v130z"/>'),
 'clock': g('<path d="M524 400V150h72v250zM516 152h88l-12-30h-64zM534 122l26-70l26 70z"/><circle cx="560" cy="186" r="22" fill="var(--hero)"/><path d="M0 400V290h520v110z"/><path d="M30 292V230l14-34l14 34v62zM150 292V240l14-34l14 34v52z"/>'),
 'arches': g('<path fill-rule="evenodd" d="M-40 400V170h150v230zM-14 400v-60q26-44 52 0v60zM52 400v-60q22-40 44 0v60zM-14 290v-50q26-40 52 0v50zM52 290v-50q22-36 44 0v50z"/><path fill-rule="evenodd" d="M480 400V120h200v280zM500 400v-74q30-50 60 0v74zM576 400v-74q30-50 60 0v74zM500 280v-60q30-46 60 0v60zM576 280v-60q30-46 60 0v60z"/>'),
 'pyramids': g('<path d="M-90 400L70 176l160 224z"/><path d="M350 400L540 110l190 290z"/>'),
}
TAXI = '''<path d="M172 288l50-84q8-14 26-14h158q18 0 30 13l74 85z" fill="var(--rick2)"/>
<path d="M204 282l42-68q5-8 14-8h60v76zM334 206h66q11 0 18 8l58 68H334z" fill="var(--glass)"/>
<path d="M252 282v-8q0-28 26-28t26 28v8z" fill="var(--pink)"/><circle cx="279" cy="234" r="16" fill="#b9744a"/><path d="M261 236q-2-24 18-24t18 24q-4-14-18-14t-18 14z" fill="#2a1a14"/>
<path d="M372 282v-10q0-28 27-28t27 28v10z" fill="#fff"/><circle cx="400" cy="230" r="17" fill="#9a5c38"/><path d="M382 228q-2-22 18-22t19 18q-17-7-37 4z" fill="#2a1a14"/>
<rect x="356" y="164" width="74" height="26" rx="6" fill="var(--pink)"/><text x="393" y="183" text-anchor="middle" font-family="'Baloo 2',sans-serif" font-weight="800" font-size="18" fill="#fff">TAXI</text>
<path d="M84 304q0-22 24-22h398q62 4 76 34q6 12 6 38H84z" fill="var(--rick)"/><path d="M84 334h504v20H84z" fill="var(--rick2)"/>
<circle cx="566" cy="316" r="11" fill="#fff"/><path d="M84 296h16v18H84z" fill="var(--pink)"/>'''

def art(scene, car, board, head, label):
    size = min(43, int(196 / (max(len(board), 5) * .56)))
    plate = (f'<g transform="rotate(-2 300 316)"><rect x="196" y="262" width="214" height="88" rx="7" fill="#fff" stroke="var(--pink)" stroke-width="5"/>'
             f'<text x="303" y="289" text-anchor="middle" font-family="\'Baloo 2\',sans-serif" font-weight="700" font-size="21" fill="#10262c">{head}</text>'
             f'<text x="303" y="{320 + size // 3}" text-anchor="middle" font-family="\'Baloo 2\',sans-serif" font-weight="800" font-size="{size}" fill="#c4125a">{board}</text></g>')
    if car == 'taxi':
        body = TAXI + plate + WHEELS.replace('"506"', '"480"') + '<g transform="translate(66 87)">' + MONKEY + '</g>'
    else:
        body = RICK + plate + WHEELS + RICK_FRONT + MONKEY
    return f'<svg viewBox="0 0 640 450" role="img" aria-label="{label}">\n{SCENES[scene]}\n{ROAD}\n{SHADOW}\n{body}\n</svg>\n'
