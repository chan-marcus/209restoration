#!/usr/bin/env python3
"""Draws the 3:2 picture each guide shows on the blog page.

The diagrams inside the posts are mostly words, which turn to mush at
thumbnail size, so every post gets its own small scene here instead.

New post: add a function-free entry to SCENES (post slug: drawing), then run
  python3 scripts/blog-thumbs.py
"""
import os

OUT = os.path.join(os.path.dirname(__file__), '..', 'public', 'images', 'blog', 'thumbs')
NAVY, NAVY2, TEAL, DEEP, BRIGHT = '#0a1c2b', '#102a3d', '#0d94a8', '#0a7486', '#67d3e0'
PALE, MID, WHITE, SAND, WOOD, RUST, MOLD = '#e6f4f6', '#c3e3e8', '#ffffff', '#ead9bd', '#c08a58', '#a8503c', '#4d6150'


def rect(x, y, w, h, fill, r=0, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'


def circ(x, y, r, fill, extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'


def path(d, fill='none', stroke=None, w=0, extra=''):
    s = f' stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ''
    return f'<path d="{d}" fill="{fill}"{s} {extra}/>'


def g(inner, tf):
    return f'<g transform="{tf}">{inner}</g>'


def drop(x, y, s=1, fill=TEAL):
    return g(path('M0 -30 C16 -8 22 2 22 13 A22 22 0 0 1 -22 13 C-22 2 -16 -8 0 -30Z', fill), f'translate({x} {y}) scale({s})')


def water(y, fill=TEAL, op=.9, amp=12):
    d = f'M0 {y}' + ''.join(f' q45 {-amp} 90 0 t90 0' for _ in range(4)) + ' V480 H0Z'
    return path(d, fill, extra=f'opacity="{op}"')


def room(wall=PALE, floor=MID):
    return rect(0, 0, 720, 480, wall) + rect(0, 372, 720, 108, floor) + rect(0, 358, 720, 14, WHITE)


def outside(sky=PALE, land='#b9d6cf'):
    return rect(0, 0, 720, 480, sky) + rect(0, 370, 720, 110, land)


def cloud(x, y, s=1, fill=WHITE):
    return g(circ(0, 0, 42, fill) + circ(52, -20, 54, fill) + circ(112, 0, 44, fill) + rect(0, 0, 112, 43, fill), f'translate({x} {y}) scale({s})')


def rain(x0, x1, y, n, fill=TEAL):
    return ''.join(path(f'M{x0 + i * (x1 - x0) / n:.0f} {y + (i % 3) * 26} l-12 34', stroke=fill, w=6) for i in range(n))


def house(x, y, s=1, roof=NAVY2, wall=WHITE, win=BRIGHT, windows=True):
    b = rect(-120, -130, 240, 130, wall) + path('M-150 -124 L0 -232 L150 -124Z', roof, roof, 8)
    b += rect(-22, -84, 44, 84, DEEP, 4) + circ(12, -42, 4, WHITE)
    if windows:
        for wx in (-94, 46):
            b += rect(wx, -98, 48, 46, win, 4) + path(f'M{wx + 24} -98 v46 M{wx} -75 h48', stroke=WHITE, w=4)
    return g(b, f'translate({x} {y}) scale({s})')


def spots(x, y, s=1, fill=MOLD):
    pts = [(0, 0, 34), (48, -24, 22), (-46, 18, 24), (36, 34, 26), (-24, -42, 16), (84, 12, 13), (-80, -12, 11), (8, 74, 15), (70, 58, 9), (-60, 60, 10)]
    return g(''.join(circ(a, b, r, fill, 'opacity=".85"') + circ(a, b, r * .45, '#2f3f33', 'opacity=".55"') for a, b, r in pts), f'translate({x} {y}) scale({s})')


def boards(x, y, w, h, n=4):
    out = rect(x, y, w, h, NAVY)
    bh = h / n
    for i in range(n):
        out += g(rect(-14, 0, w + 28, bh - 9, WOOD, 4) + circ(4, bh / 2 - 4, 4, NAVY) + circ(w - 4, bh / 2 - 4, 4, NAVY), f'translate({x} {y + i * bh + 4:.0f}) rotate({(-1.6, 1.2, -.8, 1.8)[i % 4]})')
    return out


def fan(x, y, s=1):
    b = rect(-78, -78, 156, 156, DEEP, 34) + circ(0, 0, 60, NAVY) + ''.join(g(path('M0 0 C10 -30 34 -46 46 -30 C44 -10 22 2 0 0Z', BRIGHT), f'rotate({a})') for a in (0, 90, 180, 270)) + circ(0, 0, 11, WHITE)
    b += rect(-62, 76, 34, 16, NAVY, 4) + rect(28, 76, 34, 16, NAVY, 4)
    return g(b, f'translate({x} {y}) scale({s})')


def airflow(x, y):
    return ''.join(path(f'M{x} {y + i * 34} q26 -16 52 0 t52 0 t52 0', stroke=TEAL, w=7) for i in range(3))


def clock(x, y, r=90, hand='M0 0 V-56 M0 0 L38 20', wedge=True):
    b = circ(0, 0, r, WHITE, f'stroke="{NAVY2}" stroke-width="13"')
    if wedge:
        b += path(f'M0 0 V{-(r - 14)} A{r - 14} {r - 14} 0 0 1 {r - 14} 0Z', BRIGHT)
    b += path(hand, stroke=NAVY2, w=10) + circ(0, 0, 9, NAVY2)
    return g(b, f'translate({x} {y})')


def calendar(x, y, marks, s=1):
    b = rect(-120, -110, 240, 230, WHITE, 16) + path('M-120 -56 V-94 A16 16 0 0 1 -104 -110 H104 A16 16 0 0 1 120 -94 V-56Z', DEEP)
    b += rect(-72, -132, 16, 42, NAVY2, 8) + rect(56, -132, 16, 42, NAVY2, 8)
    for i in range(12):
        b += rect(-98 + (i % 4) * 52, -34 + (i // 4) * 50, 38, 36, marks.get(i, PALE), 7)
    return g(b, f'translate({x} {y}) scale({s})')


def tag(x, y, s=1, rot=-12, fill=RUST):
    b = path('M-96 0 L-52 -46 H96 A10 10 0 0 1 106 -36 V36 A10 10 0 0 1 96 46 H-52Z', fill) + circ(-56, 0, 11, WHITE)
    b += path('M52 -18 C40 -30 12 -26 14 -9 C16 6 50 -2 52 14 C52 30 22 30 10 18 M31 -34 V34', stroke=WHITE, w=9)
    return g(b, f'translate({x} {y}) rotate({rot}) scale({s})')


def clipboard(x, y, s=1, n=4):
    b = rect(-104, -138, 208, 282, NAVY2, 16) + rect(-88, -116, 176, 244, WHITE, 6) + rect(-44, -156, 88, 38, TEAL, 10)
    for i in range(n):
        yy = -78 + i * 54
        b += circ(-56, yy, 17, TEAL) + path(f'M-64 {yy} l6 7 l11 -13', stroke=WHITE, w=5) + rect(-26, yy - 6, (96, 74, 88, 62)[i], 12, MID, 6)
    return g(b, f'translate({x} {y}) scale({s})')


def boot_line(y):
    return path(f'M0 {y} H720', stroke=NAVY2, w=4, extra='opacity=".25"')


NIGHT = rect(0, 0, 720, 480, NAVY) + circ(590, 96, 44, '#f3ead2') + circ(572, 86, 40, NAVY) + ''.join(circ(a, b, 3, WHITE, 'opacity=".7"') for a, b in ((80, 60), (170, 120), (300, 50), (430, 90), (500, 40), (660, 190), (40, 190)))
VALVE = ''.join(rect(-8, -62, 16, 124, RUST, 8, f'transform="rotate({a})"') for a in (0, 60, 120)) + circ(0, 0, 62, 'none', f'stroke="{RUST}" stroke-width="16"') + circ(0, 0, 16, NAVY2)

SCENES = {
    '24-hour-board-up-what-to-expect': NIGHT + rect(0, 400, 720, 80, '#07141f') + rect(110, 130, 500, 280, NAVY2) + path('M70 140 L360 6 L650 140Z', '#1b3d55')
        + boards(180, 190, 170, 140) + rect(440, 200, 100, 210, DEEP, 6) + circ(522, 306, 7, WHITE) + rect(470, 160, 40, 16, '#f6d489', 6) + path('M450 178 L400 410 H590 L530 178Z', '#f6d489', extra='opacity=".18"'),
    'commercial-water-damage-stay-open': outside() + rect(90, 110, 540, 300, WHITE) + rect(90, 76, 540, 52, NAVY2, 6)
        + ''.join(path(f'M{90 + i * 60} 128 h60 v44 a30 30 0 0 1 -60 0Z', TEAL if i % 2 else WHITE, NAVY2, 3) for i in range(9))
        + rect(126, 226, 180, 130, BRIGHT, 4) + rect(414, 226, 180, 130, BRIGHT, 4) + rect(324, 222, 72, 188, DEEP, 4) + circ(382, 320, 6, WHITE) + water(404),
    'mold-inspection-when-you-need-one': room() + spots(330, 190, 1.25) + path('M440 290 L560 420', stroke=NAVY2, w=34) + circ(350, 196, 128, WHITE, f'fill-opacity=".22" stroke="{NAVY2}" stroke-width="20"'),
    'washing-machine-dishwasher-leak-cleanup': room() + rect(220, 86, 280, 304, WHITE, 18, f'stroke="{NAVY2}" stroke-width="8"') + rect(220, 86, 280, 60, NAVY2, 16) + circ(262, 116, 13, BRIGHT) + rect(390, 104, 84, 24, BRIGHT, 6)
        + circ(360, 262, 88, NAVY2) + circ(360, 262, 68, PALE) + path('M294 270 q33 -20 66 0 t67 0 A68 68 0 0 1 294 270Z', TEAL) + path('M96 432 C120 392 240 408 330 396 C440 384 600 392 628 430 C640 462 90 468 96 432Z', TEAL, extra='opacity=".85"') + drop(520, 352, .8),
    'water-damaged-hardwood-floors': rect(0, 0, 720, 480, PALE) + ''.join(path(f'M-20 {150 + i * 84} Q180 {112 + i * 84} 360 {150 + i * 84} T740 {150 + i * 84} V{222 + i * 84} Q550 {184 + i * 84} 360 {222 + i * 84} T-20 {222 + i * 84}Z', c) + path(f'M60 {176 + i * 84} q80 -18 160 -4 M430 {196 + i * 84} q90 14 190 -6', stroke='#8f6038', w=4, extra='opacity=".5"') for i, c in enumerate((WOOD, '#b27c4c', '#cb9868', WOOD))) + drop(250, 82, 1.2) + drop(360, 56, .9) + drop(450, 92, 1.4),
    'water-in-crawl-space-after-rain': rect(0, 0, 720, 480, PALE) + rect(0, 300, 720, 180, '#a98d69') + rect(110, 256, 500, 160, NAVY2) + rect(110, 90, 500, 160, WHITE) + path('M70 100 L360 -30 L650 100Z', DEEP)
        + rect(180, 140, 90, 70, BRIGHT, 5) + rect(450, 140, 90, 70, BRIGHT, 5) + rect(320, 130, 80, 120, TEAL, 5) + rect(96, 242, 528, 20, WOOD)
        + ''.join(rect(x, 262, 28, 154, MID) for x in (160, 346, 532)) + path('M110 360 q42 -14 84 0 t83 0 t83 0 t83 0 t84 0 t83 0 V416 H110Z', TEAL),
    'water-stain-on-ceiling': rect(0, 0, 720, 480, PALE) + rect(0, 0, 720, 150, WHITE) + rect(0, 150, 720, 16, MID)
        + path('M210 60 C250 10 420 6 470 50 C530 96 470 140 380 132 C300 150 170 120 210 60Z', '#d9bd8d') + path('M258 68 C290 34 400 30 430 62 C460 96 400 114 350 108 C300 116 236 100 258 68Z', '#c39a5f') + drop(350, 218, 1.1) + drop(350, 300, .8)
        + rect(264, 372, 172, 108, DEEP, 10) + path('M256 372 H444', stroke=NAVY2, w=14) + path('M350 352 m-34 0 q34 -26 68 0', stroke=TEAL, w=6),
    'fire-and-smoke-damage-first-48-hours': outside('#e9e4df', '#c9c2b6') + ''.join(circ(x, y, r, '#5b666d', f'opacity="{o}"') for x, y, r, o in ((330, 110, 58, .75), (400, 66, 72, .6), (490, 30, 84, .42), (280, 60, 44, .45))) + house(360, 412, 1.35, wall='#f4efe9', win='#f0a04b')
        + path('M330 236 C300 190 344 172 340 120 C384 150 408 190 392 236Z', '#e2692f') + path('M346 236 C332 206 358 196 358 168 C382 190 388 212 378 236Z', '#f7c75b'),
    'black-mold-removal-cost': room() + spots(250, 176, 1.35) + spots(420, 110, .6) + tag(500, 280, 1.25),
    'flood-damage-restoration-outside-water': rect(0, 0, 720, 480, '#cfe0e4') + cloud(90, 90, 1.1, '#9db3bd') + cloud(420, 70, 1.3, '#8aa3af') + rain(120, 660, 140, 12) + house(370, 420, 1.4) + water(340, '#8d7a55', .95, 18) + water(396, '#6f5f41', .9, 14),
    'emergency-water-extraction-what-to-expect': room() + water(400, TEAL, .75, 8) + rect(150, 196, 190, 190, NAVY2, 26) + rect(172, 150, 146, 64, TEAL, 18) + circ(245, 290, 42, BRIGHT) + path('M245 290 l22 -24', stroke=NAVY2, w=8) + circ(190, 400, 24, NAVY) + circ(300, 400, 24, NAVY)
        + path('M318 184 C430 90 470 180 500 270 L548 392', stroke=NAVY, w=20) + path('M492 420 L520 376 H590 L616 420Z', DEEP),
    'how-to-choose-water-damage-restoration-company': rect(0, 0, 720, 480, PALE) + clipboard(270, 246, 1.3) + path('M520 150 L610 182 V262 C610 330 566 372 520 392 C474 372 430 330 430 262 V182Z', TEAL, WHITE, 12) + path('M482 268 l28 32 l52 -62', stroke=WHITE, w=18),
    'water-mitigation-vs-restoration': rect(0, 0, 360, 480, PALE) + rect(360, 0, 360, 480, SAND) + rect(0, 380, 360, 100, MID) + rect(360, 380, 360, 100, WOOD) + fan(140, 286, 1.05) + airflow(218, 250).replace(' t52 0 t52 0', ' t52 0') + rect(354, 0, 12, 480, WHITE)
        + rect(440, 70, 200, 190, WHITE) + rect(430, 90, 214, 66, DEEP, 14) + path('M644 122 H676 V210 H540 V250', stroke=NAVY2, w=12) + rect(526, 246, 28, 112, WOOD, 10),
    'storm-damage-board-up-first-48-hours': outside('#d5e2e6') + cloud(60, 80, 1, '#a9bdc6') + rain(60, 240, 130, 5) + g(rect(-160, -150, 320, 150, WHITE) + path('M-196 -144 L0 -270 L196 -144Z', NAVY2, NAVY2, 8), 'translate(390 414) scale(1.15)') + path('M390 118 L470 174 L430 226 L330 164Z', '#3b82b0')
        + boards(270, 288, 90, 78, 3) + rect(410, 294, 64, 120, DEEP, 4) + rect(500, 290, 58, 60, BRIGHT, 4) + path('M640 420 L520 150', stroke='#7a5a3c', w=26) + circ(500, 120, 54, '#5f8b6d') + circ(552, 96, 42, '#4f7a5d') + circ(560, 150, 40, '#6d9a7b'),
    'burst-pipe-water-leak-shutoff': rect(0, 0, 720, 480, PALE) + rect(0, 210, 720, 74, '#8fa7b1') + rect(0, 222, 720, 14, WHITE, 0, 'opacity=".5"') + rect(196, 190, 40, 114, NAVY2, 8) + rect(312, 190, 40, 114, NAVY2, 8) + rect(258, 128, 32, 90, NAVY2) + g(VALVE, 'translate(274 112)')
        + path('M520 214 l18 22 l-14 16 l20 26', stroke=NAVY, w=8) + ''.join(path(d, stroke=TEAL, w=11) for d in ('M530 206 C520 150 480 130 452 128', 'M536 204 C540 140 560 110 590 96', 'M544 210 C570 170 610 160 646 172')) + drop(440, 170, .7) + drop(610, 214, .8) + drop(540, 340, 1) + drop(500, 410, .8) + drop(580, 420, 1.1),
    'sewage-backup-cleanup': room() + path('M286 90 H434 V230 H286Z', WHITE, NAVY2, 8) + rect(272, 72, 176, 28, WHITE, 8, f'stroke="{NAVY2}" stroke-width="8"') + path('M262 236 H458 C458 306 420 330 402 338 L412 396 H308 L318 338 C300 330 262 306 262 236Z', WHITE, NAVY2, 8) + path('M282 246 H438 C434 270 424 284 410 292 H310 C296 284 286 270 282 246Z', '#7a6342')
        + path('M70 440 C110 392 250 414 330 398 C450 382 620 396 660 438 C670 474 60 476 70 440Z', '#7a6342', extra='opacity=".9"'),
    'how-long-does-water-damage-restoration-take': room() + calendar(250, 220, {0: TEAL, 1: TEAL, 2: TEAL, 3: BRIGHT, 4: BRIGHT}, 1.2) + fan(540, 292, 1.02),
    'how-fast-mold-grows-after-water-damage': rect(0, 0, 720, 480, PALE) + ''.join(circ(x, 300, r, WHITE, f'stroke="{NAVY2}" stroke-width="8"') + spots(x, 300, s) for x, r, s in ((120, 70, .28), (318, 92, .62), (560, 128, 1.02))) + clock(320, 108, 66, 'M0 0 V-40 M0 0 L26 14'),
    'atmospheric-river-flood-prep-central-valley': rect(0, 0, 720, 480, '#cbdde3') + path('M0 60 C160 0 300 120 460 60 S660 20 720 60 V150 C600 190 520 110 380 150 S120 190 0 140Z', '#8aa3af') + rain(40, 700, 160, 16) + house(360, 424, 1.15) + water(420)
        + ''.join(rect(x, y, 66, 30, SAND, 14, 'stroke="#c4ab80" stroke-width="3"') for x, y in ((150, 404), (218, 404), (440, 404), (508, 404), (184, 376), (474, 376))),
    'water-damage-restoration-cost-stockton': rect(0, 0, 720, 480, PALE) + ''.join(rect(96 + i * 116, 400 - h, 84, h, c, 8) for i, (h, c) in enumerate(((90, BRIGHT), (150, TEAL), (220, DEEP), (300, NAVY2)))) + rect(60, 400, 520, 8, NAVY2) + drop(170, 150, 1.7) + tag(560, 170, 1.1),
    'first-hour-water-damage': room() + clock(360, 176, 112, 'M0 0 V-72 M0 0 L48 0') + water(402, TEAL, .85, 9) + rect(92, 300, 40, 74, SAND) + circ(112, 262, 50, '#5f8b6d') + rect(574, 280, 100, 14, WOOD) + rect(584, 292, 12, 110, WOOD) + rect(652, 292, 12, 110, WOOD),
    'water-damage-insurance-california': outside() + rain(90, 690, 50, 12) + path('M110 210 C130 40 590 40 610 210 C570 176 520 176 485 210 C450 176 400 176 360 210 C320 176 270 176 235 210 C200 176 150 176 110 210Z', TEAL) + path('M235 210 C250 130 300 80 360 78 C420 80 470 130 485 210 C450 176 400 176 360 210 C320 176 270 176 235 210Z', DEEP) + path('M360 78 V56', stroke=NAVY2, w=10) + house(360, 428, .95),
}

os.makedirs(OUT, exist_ok=True)
for slug, art in SCENES.items():
    with open(os.path.join(OUT, f'{slug}.svg'), 'w') as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 480" width="720" height="480">{art}</svg>\n')
print(f'Wrote {len(SCENES)} blog thumbnails.')
