# Archiv: Entwürfe der Free-Guide-Seite (Runde 2 bis 4, J wurde am 09.12.2026 zu website/guide.html). Keine Quelle mehr.
# Baut die Konzepte der Free-Guide-Seite, Runde 3 (guide-c, guide-h, guide-i), die Vergleichsseite
# und die Ansicht „nebeneinander“. Anders sind nur Abschnitt 02 (wie die Gedanken neben dem Handy stehen)
# und Abschnitt 05 (zwei Fassungen). Das Handy ist immer im Stil „Fein“.
# Aufruf: python3 build.py   (im Ordner varianten/). Nach der Wahl wird das Konzept in guide.html übernommen
# und dieser Ordner gelöscht.
from pathlib import Path
from html import escape

HERE = Path(__file__).parent
for old in ('a', 'b', 'd', 'e', 'f', 'g'):
    (HERE / f'guide-{old}.html').unlink(missing_ok=True)


# ================================================================ Zeichenhelfer
def T(x, y, s, size=9.6, w=300, cls='', anchor='start', serif=False):
    """Text im Handy. Im Stil „Fein“ echter Text, im Stil „Linie“ ein abgerundeter Balken in Textlänge."""
    k = 0.47 if serif else 0.55
    width = len(s) * size * k * (1.07 if w >= 600 else 1)
    x0 = x - width / 2 if anchor == 'middle' else (x - width if anchor == 'end' else x)
    fam = ' hd-serif' if serif else ''
    bold = ' hd-b' if w >= 600 else ''
    return (f'<text class="hd-tx{fam}{bold} {cls}" x="{x}" y="{y}" font-size="{size}" font-weight="{w}" text-anchor="{anchor}">{escape(s)}</text>'
            f'<path class="hd-bar{bold}{fam} {cls}" d="M{x0 + size * .3:.1f} {y - size * .34:.1f}H{max(x0 + size * .3, x0 + width - size * .3):.1f}" stroke-width="{size * (.62 if serif else .5):.1f}"/>')


HAIR = {
    'lang': 'M50 12C31 12 22 27 23 47C24 62 19 75 14 88C24 90 31 86 35 79L36 54C36 40 42 31 50 31C58 31 64 40 64 54L65 79C69 86 76 90 86 88C81 75 76 62 77 47C78 27 69 12 50 12Z',
    'bob': 'M50 13C30 13 22 28 23 46C24 56 24 64 27 71C31 73 35 71 37 66L36 52C36 40 42 31 50 31C58 31 64 40 64 52L63 66C65 71 69 73 73 71C76 64 76 56 77 46C78 28 70 13 50 13Z',
}


def face(tx, ty, s, hair='lang'):
    """Gezeichnete Frau, in einem Kasten von 100 × 112, verschoben und skaliert."""
    return f'''<g class="hd-face" transform="translate({tx} {ty}) scale({s})">
  <path class="hd-hair" d="{HAIR[hair]}"/>
  <path class="hd-skin" d="M44 64V84H56V64Z"/>
  <path class="hd-cloth" d="M4 112C8 91 27 81 50 81C73 81 92 91 96 112L99 230H1Z"/>
  <path class="hd-skin" d="M50 31C42 31 36 39 36 50C36 61 42 69 50 69C58 69 64 61 64 50C64 39 58 31 50 31Z"/>
  <path class="hd-ln" d="M37 45C42 36 53 33 63 42"/>
  <path class="hd-ln hd-feat" d="M42 51q3 2.2 6 0M52 51q3 2.2 6 0M45 59q5 4 10 0"/>
</g>'''


def mini_av(cx, cy, r, ring=False):
    rg = f'<circle class="hd-o hd-ring" cx="{cx}" cy="{cy}" r="{r + 2.5}"/>' if ring else ''
    return (f'{rg}<circle class="hd-o hd-fill-plum" cx="{cx}" cy="{cy}" r="{r}"/>'
            f'<circle class="hd-o hd-thin" cx="{cx}" cy="{cy - r * .2:.1f}" r="{r * .36:.1f}"/>'
            f'<path class="hd-o hd-thin" d="M{cx - r * .62:.1f} {cy + r * .72:.1f}a{r * .62:.1f} {r * .52:.1f} 0 0 1 {r * 1.24:.1f} 0"/>')


HEART = 'M0 6C-7 1-9-3-7-6C-5-9-1-8 0-5C1-8 5-9 7-6C9-3 7 1 0 6Z'
BUBBLE = 'M-7 5A8 7 0 1 1-3 6.5L-8 8Z'
PLANE = 'M-8-7L9 0-8 7-5 0Z'


def ico(d, x, y, s=1, cls='hd-o'):
    return f'<path class="{cls}" transform="translate({x} {y}) scale({s})" d="{d}"/>'


# ================================================================ Profil (scrollt)
COLS = [0, 92.5, 185]
TW, TH = 91, 121
GRID_Y = 376


def tile_text(lines, acc, size, cls=''):
    lh = size * 1.12
    y0 = 60.5 - (len(lines) - 1) * lh / 2 + size * .34
    return ''.join(T(45.5, round(y0 + i * lh, 1), ln, size, 400, (cls + (' hd-acc' if i == acc else '')).strip(), 'middle', serif=True)
                   for i, ln in enumerate(lines))


def tile(i, x, y, bg, inner, icon=''):
    return (f'<g transform="translate({x} {y})"><clipPath id="hdk-t{i}"><rect width="{TW}" height="{TH}"/></clipPath>'
            f'<rect class="hd-o hd-tile {bg}" x=".5" y=".5" width="{TW - 1}" height="{TH - 1}"/>'
            f'<g clip-path="url(#hdk-t{i})">{inner}</g>{icon}</g>')


REEL_ICON = '<rect class="hd-o hd-thin" x="73" y="7" width="11" height="11" rx="3"/><path class="hd-o hd-thin" d="M77.5 10.3l3 2.2-3 2.2z"/>'
MULTI_ICON = '<path class="hd-o hd-thin" d="M76 7h9v9M73 10h9v9h-9z"/>'
PIN_ICON = '<path class="hd-o hd-thin" d="M76 9l5 5M78 16l-3 3M74 12l4-4 5 5-4 4z"/>'
LAND = '<path class="hd-o hd-fill-plum" d="M0 121V84l25-30 16 19 19-27 31 40v35Z"/><circle class="hd-o hd-fill-but2" cx="66" cy="30" r="8"/>'
CUP = ('<path class="hd-o hd-fill-but2" d="M28 60h32v22a10 10 0 0 1-10 10H38a10 10 0 0 1-10-10z"/><path class="hd-o" d="M60 66h4a6 6 0 0 1 0 12h-4M22 98h46"/>'
       '<path class="hd-o hd-thin" d="M37 52c-3-4 3-6 0-10M45 52c-3-4 3-6 0-10M53 52c-3-4 3-6 0-10"/>')
VIEWS = '<path class="hd-o hd-fill-fg" d="M7 109.5l5.5 3.2-5.5 3.2z"/>' + T(16, 116, '2.431', 8, 600, 'hd-on-photo')

TILES = [
    ('hd-fill-but', tile_text(['Schön,', 'dass du', 'da bist.'], 2, 15, 'hd-on-but'), PIN_ICON),
    ('hd-fill-plum', face(.5, 20, .9), PIN_ICON),
    ('hd-fill-bur', tile_text(['„Ich hab', 'fast alles', 'falsch', 'gemacht.“'], 3, 12.5), MULTI_ICON),
    ('hd-fill-nacht', LAND, ''),
    ('hd-fill-plum', face(-6, 14, 1.02) + VIEWS, REEL_ICON),
    ('hd-fill-aub', tile_text(['3 Dinge,', 'die ich', 'heute', 'anders', 'mache.'], 4, 11.5), MULTI_ICON),
    ('hd-fill-bur', face(8, 24, .86), REEL_ICON),
    ('hd-fill-nacht', CUP, ''),
    ('hd-fill-but', tile_text(['Frag', 'mich', 'alles.'], 2, 15, 'hd-on-but'), ''),
    ('hd-fill-plum', face(-2, 18, .95), REEL_ICON),
    ('hd-fill-aub', tile_text(['Mein', 'Warum.'], 1, 16), ''),
    ('hd-fill-nacht', LAND, MULTI_ICON),
]


def profile():
    hl = ''.join(
        f'<circle class="hd-o hd-hl" cx="{x}" cy="296" r="20"/><circle class="hd-o hd-thin hd-fill-plum" cx="{x}" cy="296" r="17"/>{T(x, 330, n, 8.5, 300, "", "middle")}'
        for x, n in zip([34, 86, 138, 190, 242], ['Über mich', 'Kundinnen', 'Podcast', 'Alltag', 'Fragen']))
    hl_glyph = ('<path class="hd-o hd-thin" d="M28 300a6 5 0 0 1 12 0M34 291m-3 0a3 3 0 1 0 6 0a3 3 0 1 0-6 0"/>'
                '<path class="hd-o hd-thin" transform="translate(86 297) scale(.8)" d="' + HEART + '"/>'
                '<path class="hd-o hd-thin" d="M135 290h6v8a3 3 0 0 1-6 0zM132 297a6 6 0 0 0 12 0M138 303v3"/>'
                '<path class="hd-o hd-thin" d="M183 293h12v6a6 6 0 0 1-12 0zM195 295h2a2 2 0 0 1 0 4h-2"/>'
                + T(242, 300, '?', 13, 400, '', 'middle', serif=True))
    tiles = ''.join(tile(i, COLS[i % 3], GRID_Y + (i // 3) * 122.5, *t) for i, t in enumerate(TILES))
    return f'''<svg class="hd-strip" viewBox="0 0 276 880" aria-hidden="true" focusable="false">
<rect class="hd-scrbg" width="276" height="880"/>
<path class="hd-o" d="M17 55l-6 6 6 6"/>{T(28, 65, 'dein.profil', 12.5, 600)}
<path class="hd-o" d="M224 67h12M226 67v-5a4 4 0 0 1 8 0v5M229 70h2"/><path class="hd-o hd-dots" d="M248 62h.01M253 62h.01M258 62h.01"/>
<clipPath id="hdk-av"><circle cx="52" cy="128" r="34"/></clipPath>
<circle class="hd-o hd-ring" cx="52" cy="128" r="38"/><circle class="hd-o hd-fill-plum" cx="52" cy="128" r="34"/>
<g clip-path="url(#hdk-av)">{face(16, 88, .72)}</g>
{T(102, 104, 'Dein Name', 11.5, 600)}
{T(102, 127, '212', 12, 600)}{T(156, 127, '3.480', 12, 600)}{T(214, 127, '405', 12, 600)}
{T(102, 141, 'Beiträge', 9, 300, 'hd-mut')}{T(156, 141, 'Follower', 9, 300, 'hd-mut')}{T(214, 141, 'Gefolgt', 9, 300, 'hd-mut')}
{T(14, 186, 'Coach für dein Thema', 10, 600)}
{T(14, 200, 'Hier steht, wem du hilfst', 9.8)}
{T(14, 213, 'und wohin du sie bringst.', 9.8)}
<path class="hd-o hd-acc-ln" d="M14 228l6-6M16 222h4v4"/>{T(25, 228, 'deine-seite.de/guide', 9.6, 600, 'hd-acc')}
<rect class="hd-o hd-btnf hd-fill-but" x="12" y="240" width="124" height="24" rx="7"/>{T(74, 255.5, 'Folgen', 10, 600, 'hd-on-but', 'middle')}
<rect class="hd-o hd-fill-plum" x="140" y="240" width="124" height="24" rx="7"/>{T(202, 255.5, 'Nachricht', 10, 600, '', 'middle')}
{hl}{hl_glyph}
<path class="hd-o hd-thin" d="M39 351h14v14h-14zM39 355.7h14M39 360.3h14M43.7 351v14M48.3 351v14"/>
<rect class="hd-o hd-thin" x="131" y="351" width="14" height="14" rx="3"/><path class="hd-o hd-thin" d="M136 355l5 3-5 3z"/>
<rect class="hd-o hd-thin" x="223" y="351" width="14" height="14" rx="3"/><circle class="hd-o hd-thin" cx="230" cy="356.5" r="2.5"/><path class="hd-o hd-thin" d="M225.5 363.5a5 4 0 0 1 9 0"/>
<path class="hd-f" d="M0 374.5h276"/><path class="hd-o hd-under" d="M0 374.5h92"/>
{tiles}
</svg>'''


# ================================================================ feste Teile des Bildschirms
STATUS = f'''<svg class="hd-status" viewBox="0 0 276 44" aria-hidden="true" focusable="false">
{T(30, 28, '9:41', 11.5, 600)}
<path class="hd-o hd-sig" d="M204 28v-3M208.5 28v-5M213 28v-7M217.5 28v-9"/>
<path class="hd-o" d="M224 22a9 9 0 0 1 12 0M227 25a5 5 0 0 1 6 0"/><path class="hd-o hd-dots" d="M230 28h.01"/>
<rect class="hd-o hd-thin" x="242" y="19" width="21" height="10.5" rx="3"/><rect class="hd-fill-fg hd-batt" x="244" y="21" width="14" height="6.5" rx="1.5"/><path class="hd-o hd-thin" d="M265 22.5v4"/>
</svg>'''

NAV = f'''<svg class="hd-nav" viewBox="0 0 276 598" aria-hidden="true" focusable="false">
<rect class="hd-o hd-pill" x="46" y="546" width="184" height="38" rx="19"/>
<path class="hd-o" d="M59 570v-7l7-6 7 6v7h-5v-5h-4v5z"/>
<rect class="hd-o" x="95" y="558" width="14" height="14" rx="4"/><path class="hd-o hd-thin" d="M100 562l5 3-5 3z"/>
{ico(PLANE, 138, 565, .82)}
<circle class="hd-o" cx="172" cy="564" r="5.5"/><path class="hd-o" d="M176 568l4 4"/>
<circle class="hd-o hd-ring" cx="210" cy="565" r="8"/><circle class="hd-o hd-fill-plum" cx="210" cy="565" r="6"/>
''' + ''.join(f'<g class="hd-badge hd-badge-{n}"><circle cx="147" cy="556" r="6.5"/>{T(147, 559, str(n), 8.5, 600, "hd-on-but", "middle")}</g>' for n in (1, 2, 3)) + '''
</svg>'''


def reel():
    return f'''<svg viewBox="0 0 276 598" aria-hidden="true" focusable="false">
<rect class="hd-scrbg hd-reelbg" width="276" height="598"/>
{face(8, 120, 2.6)}
<g class="hd-voice"><path class="hd-o hd-v1" d="M186 260q7 11 0 22"/><path class="hd-o hd-v2" d="M195 253q11 18 0 36"/><path class="hd-o hd-v3" d="M204 246q15 25 0 50"/></g>
{T(138, 474, 'Was ich gern früher', 17, 400, '', 'middle', serif=True)}{T(138, 494, 'gewusst hätte.', 17, 400, 'hd-acc', 'middle', serif=True)}
<path class="hd-o" d="M17 50l-6 6 6 6"/>
<path class="hd-o" d="M240 52h4l5-4v16l-5-4h-4z"/><path class="hd-o hd-thin hd-spk" d="M253 52a6 6 0 0 1 0 8M256 49a10 10 0 0 1 0 14"/>
{ico(HEART, 252, 340, 1.2)}{T(252, 362, '1.204', 8.5, 600, '', 'middle')}
{ico(BUBBLE, 252, 391, 1.15)}{T(252, 413, '87', 8.5, 600, '', 'middle')}
{ico(PLANE, 252, 442, .95)}{T(252, 464, '36', 8.5, 600, '', 'middle')}
<path class="hd-o hd-dots" d="M248 490h.01M252 490h.01M256 490h.01"/>
{mini_av(26, 528, 11, ring=True)}{T(44, 532, 'dein.profil', 10, 600)}
<rect class="hd-o hd-thin" x="110" y="519" width="44" height="18" rx="6"/>{T(132, 531.5, 'Folgen', 8.5, 600, '', 'middle')}
{T(16, 556, 'Was mir am Anfang keiner gesagt hat …', 9)}
<path class="hd-o hd-thin" d="M17 571v-7l6-1.5v7M17 571a2 1.6 0 1 1-.01 0M23 569.5a2 1.6 0 1 1-.01 0"/>{T(30, 573, 'dein.profil · Originalton', 8.5, 300, 'hd-mut')}
<g class="hd-wave-bars"><path class="hd-o hd-w1" d="M222 572v-6"/><path class="hd-o hd-w2" d="M227 574v-10"/><path class="hd-o hd-w3" d="M232 572v-6"/><path class="hd-o hd-w4" d="M237 575v-12"/><path class="hd-o hd-w5" d="M242 572v-6"/></g>
</svg>'''


def comment(y, x, name, when, lines, owner=False):
    out = mini_av(x + 10, y + 6, 9 if owner else 10, ring=owner)
    out += T(x + 26, y + 2, name, 8.5, 600) + T(x + 26 + len(name) * 5 + 6, y + 2, when, 8, 300, 'hd-mut')
    for i, ln in enumerate(lines):
        out += T(x + 26, y + 15 + i * 12, ln, 9.4)
    out += ico(HEART, 256, y + 8, .55, 'hd-o hd-thin' + (' hd-liked' if owner else ''))
    return out


def sheet():
    c = (comment(58, 4, 'lena.coacht', '2 Std.', ['Genau das hab ich heute gebraucht.'])
         + comment(100, 30, 'dein.profil', '1 Std.', ['Danke dir, Lena! Was nimmst du', 'für dich mit?'], owner=True)
         + comment(156, 4, 'mia.mentoring', '58 Min.', ['Wie lange hast du dafür gebraucht?'])
         + comment(198, 30, 'dein.profil', '40 Min.', ['Ehrlich? Fast ein Jahr. Erzähl ich', 'dir gern mal.'], owner=True)
         + comment(254, 4, 'sarah.schreibt', '12 Min.', ['Hab mich so wiedergefunden.']))
    return f'''<svg viewBox="0 0 276 360" aria-hidden="true" focusable="false">
<path class="hd-o hd-sheetbg" d="M0 360V16A16 16 0 0 1 16 0H260A16 16 0 0 1 276 16V360"/>
<path class="hd-o hd-grip" d="M124 9h28"/>{T(138, 30, 'Kommentare', 10.5, 600, '', 'middle')}<path class="hd-f" d="M0 42h276"/>
{c}
<rect class="hd-o hd-thin" x="12" y="316" width="252" height="28" rx="14"/>{mini_av(30, 330, 8)}{T(46, 333.5, 'Kommentar hinzufügen …', 9, 300, 'hd-mut')}
</svg>'''


# Abdunkeln: der ganze Bildschirm wird dunkler, nur die gemeinte Stelle bleibt hell (Spotlight)
FULL = 'M0 0H276V598H0Z'
HOLES = {
    1: 'M6 128a46 46 0 1 0 92 0a46 46 0 1 0-92 0Z',
    2: 'M16 168H200A10 10 0 0 1 210 178V228A10 10 0 0 1 200 238H16A10 10 0 0 1 6 228V178A10 10 0 0 1 16 168Z',
    3: 'M104 262a64 64 0 1 0 128 0a64 64 0 1 0-128 0Z',
    4: 'M40 326H262A10 10 0 0 1 272 336V462A10 10 0 0 1 262 472H40A10 10 0 0 1 30 462V336A10 10 0 0 1 40 326Z',
}
FX = ('<svg class="hd-fx" viewBox="0 0 276 598" aria-hidden="true" focusable="false">'
      + ''.join(f'<path class="hd-dim hd-dim-{n}" fill-rule="evenodd" d="{FULL}{h}"/>' for n, h in HOLES.items())
      + ''.join(f'<g class="hd-hi hd-hi-{n}"><path class="hd-hi-box" d="{h}"/><path class="hd-hi-ring" d="{h}"/></g>' for n, h in HOLES.items())
      + '<g class="hd-tap hd-tap-3"><circle class="hd-wave" cx="138" cy="243" r="9"/><circle class="hd-dot" cx="138" cy="243" r="7"/></g>'
      + '<g class="hd-tap hd-tap-4"><circle class="hd-wave" cx="252" cy="391" r="9"/><circle class="hd-dot" cx="252" cy="391" r="7"/></g>'
      + '</svg>')

FRAME = '''<svg class="hd-frame" viewBox="0 0 300 622" aria-hidden="true" focusable="false">
  <defs><linearGradient id="hdk-body" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:var(--pflaume)"/><stop offset=".55" style="stop-color:var(--aubergine)"/><stop offset="1" style="stop-color:var(--nacht)"/></linearGradient></defs>
  <path class="hd-body" d="M48 2H252A46 46 0 0 1 298 48V574A46 46 0 0 1 252 620H48A46 46 0 0 1 2 574V48A46 46 0 0 1 48 2ZM48 12H252A36 36 0 0 1 288 48V574A36 36 0 0 1 252 610H48A36 36 0 0 1 12 574V48A36 36 0 0 1 48 12Z"/>
  <path pathLength="1" style="--d:0" d="M48 2H252A46 46 0 0 1 298 48V574A46 46 0 0 1 252 620H48A46 46 0 0 1 2 574V48A46 46 0 0 1 48 2Z"/>
  <path pathLength="1" style="--d:1" class="hd-fine" d="M48 12H252A36 36 0 0 1 288 48V574A36 36 0 0 1 252 610H48A36 36 0 0 1 12 574V48A36 36 0 0 1 48 12Z"/>
  <path pathLength="1" style="--d:2" class="hd-island" d="M123 22H177A11 11 0 0 1 177 44H123A11 11 0 0 1 123 22Z"/>
  <path pathLength="1" style="--d:3" class="hd-btns" d="M.8 118v22M.8 160v36M.8 206v36M299.2 176v70"/>
  <path pathLength="1" style="--d:3" class="hd-home" d="M106 602h88"/>
</svg>'''

# Das Postfach füllt sich: erst ihre Nachricht, dann kommen zwei weitere dazu
DMS = [
    ('deine.wunschkundin', 'Das Thema beschäftigt mich gerade auch unfassbar. Wie bist du dazu gekommen?'),
    ('marie.findetsich', 'Dein Reel von gestern hab ich mir dreimal angeschaut.'),
    ('anna.neustart', 'Darf ich dich mal was fragen?'),
]


def dms():
    return ('<div class="hd-dms" aria-hidden="true">' + ''.join(
        f'<div class="hd-dm hd-dm-{i}"><span class="hd-dm-app"></span><span class="hd-dm-txt"><span class="hd-dm-top"><b>{n}</b><small>jetzt</small></span>{t}</span></div>'
        for i, (n, t) in enumerate(DMS, 1)) + '</div>')


def phone():
    return (f'<div class="hd-phone"><div class="hd-screen">'
            f'<div class="hd-prof"><div class="hd-prof-in">{profile()}</div></div>{NAV}'
            f'<div class="hd-reel">{reel()}</div><div class="hd-sheet">{sheet()}</div>'
            f'{STATUS}{FX}{dms()}</div>{FRAME}</div>')


# ================================================================ Abschnitt 02
# Was die Wunschkundin tut und was sie dabei denkt. Ich spreche als sie, durchgehend in der Ich-Form.
MOMENTS = [
    ('Ich lande auf deinem Profil.', '„Ist sie mir sympathisch?“'),
    ('Ich lese deine Bio.', '„Weiß ich, was mich erwartet, wenn ich ihr folge?“'),
    ('Ich tippe auf ein Reel und höre dich.', '„Hab ich auch eine Stimme zum Gesicht?“'),
    ('Ich schaue in die Kommentare.', '„Reagiert sie auch auf mich?“'),
    ('Zurück auf dein Profil. Ich entscheide mich.', '„Ich schreib ihr einfach.“'),
]
# Konzept J: Katharinas Fassung vom 08.12.2026. Die Wunschkundin spricht die Coachin direkt an, ohne Anführungszeichen.
MOMENTS_J = [
    ('Ich lande auf deinem Profil. Als Erstes schau ich dir ins Gesicht.', 'Bist du mir sympathisch?'),
    ('Dann will ich wissen, was du machst. Also lese ich deine Bio.', 'Check ich sofort, was mich hier erwartet? Und interessiert mich dein Thema?'),
    ('Jetzt will ich deine Stimme hören. Ich tippe auf ein Reel.', 'Spür ich, wie du dein Thema rüberbringst? Und passt dein Vibe zu mir?'),
    ('Wer bist du als Mensch? Ich lese die Kommentare.', 'Geht es dir nur um Likes?<br>Oder antwortest du ehrlich<br>und bist nahbar?'),
    ('Ich checke noch die restlichen Haken aus dem Guide ab. Dann entscheide ich, ob es matcht.', 'Es matcht.<br>Ich will Kontakt mit dir<br>und schreib dir eine DM.'),
]
# Stelle im Bildschirm (Anteil von Breite und Höhe) und Seite der Notiz
SPOTS = [(.03, .214, 'l'), (.03, .339, 'l'), (.84, .438, 'r'), (.12, .667, 'l'), (.95, .12, 'r')]
END = '<p class="hd-end" data-for="5">Ein starkes Profil füllt dein Postfach. <i>Mit Menschen, die schon wissen, warum sie dir schreiben.</i></p>'
HEAD = '''<div class="hd-head stack">
      <p class="kicker"><span>02</span><span class="line"></span><span>Der Weg deiner Wunschkunden</span></p>
      <h2 class="h2">Ich scrolle durch dein Profil. <i>So wie deine Wunschkunden.</i></h2>
    </div>'''


def fallback(moments=MOMENTS):
    """Liste zum Antippen, wenn die Bühne nicht steht (reduzierte Bewegung)."""
    li = ''.join(f'<li><button type="button" data-hd-go="{i}"><span class="hd-n">{i:02d}</span><span class="hd-what">{a}</span><span class="hd-think">{b.replace("<br>", " ")}</span></button></li>'
                 for i, (a, b) in enumerate(moments, 1))
    return f'<ol class="hd-list">{li}</ol>'


def notes(kind, moments=MOMENTS):
    out = ''
    for i, ((a, b), (sx, sy, side)) in enumerate(zip(moments, SPOTS), 1):
        style = f'--sx:{sx};--sy:{sy}'
        if kind == 'line':
            out += (f'<div class="hd-note hd-note-{side}" data-for="{i}" style="{style}" aria-hidden="true">'
                    f'<span class="hd-cline"></span><p class="tag">{a}</p><p class="hd-think">{b}</p></div>')
        else:
            out += (f'<div class="hd-note hd-cloud hd-note-{side}" data-for="{i}" style="{style}" aria-hidden="true">'
                    f'<div class="hd-cl"><p class="tag">{a}</p><p class="hd-think">{b}</p></div>'
                    f'<span class="hd-trail"><i></i><i></i><i></i></span></div>')
    return out


PERSONA = f'''<div class="hd-persona" aria-hidden="true">
      <div class="hd-clouds">{''.join(f'<div class="hd-pcloud" data-for="{i}"><p class="tag">{a}</p><p class="hd-think">{b}</p></div>' for i, (a, b) in enumerate(MOMENTS, 1))}<span class="hd-ptrail"><i></i><i></i><i></i></span></div>
      <div class="hd-pwho"><svg class="hd-pav is-fein" viewBox="0 0 100 100"><clipPath id="hdk-pav"><circle cx="50" cy="50" r="44"/></clipPath><circle class="hd-o hd-ring" cx="50" cy="50" r="48"/><circle class="hd-fill-bur" cx="50" cy="50" r="44"/><g clip-path="url(#hdk-pav)">{face(4, 14, .92, 'bob')}</g></svg><p class="tag">Deine Wunschkundin</p></div>
    </div>'''


def section(v):
    mm = MOMENTS_J if v == 'j' else MOMENTS
    if v in ('c', 'h', 'j'):
        inner = f'''<div class="wrap hd-grid">
    {HEAD}
    <div class="hd-art"><div class="hd-cstage">{phone()}{notes('cloud' if v == 'h' else 'line', mm)}</div></div>
    {END}
    <div class="hd-fb">{fallback(mm)}</div>
  </div>'''
    else:  # i
        inner = f'''<div class="wrap hd-grid">
    {HEAD}
    <div class="hd-side">{PERSONA}</div>
    <div class="hd-art">{phone()}</div>
    {END}
    <div class="hd-fb">{fallback()}</div>
  </div>'''
    return f'''<section class="section s s-aub hd hd-{"c hd-j" if v == "j" else v} is-fein" id="weg" data-hd data-step="1">
  <div class="hd-pin">
  {inner}
  </div>
</section>'''


# ================================================================ Abschnitt 04: fünf Fragen, nach jeder Antwort eine Rückmeldung
QS = ['Du steckst so viel Effort in deine Posts, aber es kommen nur wenige neue Leute oder Anfragen dazu?',
      'Du schaust oft bei anderen Coaches vorbei und fragst dich, was die anders machen?',
      'Du bist unsicher, ob man auf deinem Profil sieht, wer du wirklich bist?',
      'Du willst erst mal selbst an deinem Profil arbeiten, bevor du Geld investierst?',
      'Du hast Bock, dein Profil einmal mit fremden Augen zu sehen?']


def check(num='04'):
    q = ''.join(f'<p class="gq-q" data-q="{i}">{t}</p>' for i, t in enumerate(QS))
    bars = ''.join('<span></span>' for _ in QS)
    return f'''<section class="section fit s s-aub" id="check">
  <div class="wrap gd-ck gq" data-gq>
    <div class="gd-ck-side reveal">
      <p class="kicker"><span>{num}</span><span class="line"></span><span>Ist der Guide was für dich?</span></p>
      <h2 class="h2">Fünf Fragen. <i>Ehrlich beantwortet.</i></h2>
      <p class="gq-hint">Tipp einfach auf deine Antwort. Zu jeder bekommst du einen kurzen Impuls, am Ende siehst du, ob der Guide zu dir passt.</p>
    </div>
    <div class="gq-card reveal">
      <div class="hd-bars gq-bars" aria-hidden="true">{bars}</div>
      <div class="gq-stage"><p class="tag gq-count" aria-hidden="true"></p><div class="gq-qs">{q}</div>
        <div class="gq-ans"><button type="button" data-a="1">Ja, genau</button><button type="button" data-a="0">Eher nicht</button></div>
        <div class="gq-fb" aria-live="polite" hidden><p class="gq-fb-h"></p><p class="gq-fb-t"></p><button type="button" class="link gq-next">Nächste Frage</button></div></div>
      <div class="gq-result" hidden><div class="gd-out" aria-live="polite"><p class="gd-verdict"></p><p class="gd-out-text"></p><a class="btn" href="#anmelden" data-jump data-go hidden>Guide holen</a><a class="link" href="#" data-call hidden>Strategie-Infocall buchen</a></div><button type="button" class="link link-quiet gq-again">Nochmal von vorn</button></div>
    </div>
  </div>
</section>'''


# ================================================================ Abschnitt 05 in zwei Fassungen
WHY_STORY = '''<p>Irgendwann habe ich angefangen, anders zu scrollen. Nicht mehr, um mich berieseln zu lassen, sondern um <b>mich selbst zu beobachten</b>. Wo bleibe ich hängen? Wer spricht mich an, und warum? Ich habe mir die Profile von <b>vielen Coaches und Content Creatorn</b> angeschaut und gemerkt, worauf ich achte, <b>bevor ich jemandem folge oder sogar etwas kaufe</b>.</p>
        <p>Instagram ist ein <b>Heavy Game</b> und ändert sich ständig. Zum Jahreswechsel hat Instagram-Chef Adam Mosseri gesagt, dass KI Perfektion inzwischen beliebig nachbauen kann. Umso mehr zählt, dass du <b>echt, offen und beständig</b> bist. Am Ende entscheidet ein Mensch, ob er dir folgt. Genau das steckt in diesem Guide.</p>'''


def why(v, num='05'):
    if v == 'h':
        label, big = 'Warum es diesen Guide gibt', 'Ich wollte verstehen, warum ich jemandem folge. <i class="accent">Und irgendwann sogar buche.</i>'
        first = '<p>Am Anfang sah mein Instagram nach <b>Katastrophe</b> aus. Ich habe <b>so viel ausprobiert</b>, und jeder Schritt hat mich ein Stück <b>näher an meinen Vibe</b> gebracht.</p>'
    else:
        label, big = 'Warum von mir', 'Am Anfang sah mein Instagram nach Katastrophe aus. <i class="accent">Und genau das war wichtig.</i>'
        first = '<p>Ich habe <b>so viel ausprobiert</b>. Jeder Schritt hat mich ein Stück <b>näher an meinen Vibe</b> gebracht.</p>'
    return f'''<section class="section fit s s-bur ich-story ich-short gd-why" id="ich">
  <div class="wrap about">
    <div class="stack stack-28 reveal">
      <p class="kicker"><span>{num}</span><span class="line"></span><span>{label}</span></p>
      <p class="big">{big}</p>
      <div class="copy">
        {first}
        {WHY_STORY}
      </div>
      <div class="gd-later"><p>Wenn du nach dem Selbstcheck merkst, dass mehr dahintersteckt als deine Bio, <i>lass uns reden.</i></p><div class="actions"><a class="btn" href="#">Strategie-Infocall buchen</a></div></div>
    </div>
    <div class="pic reveal"><img src="../../website/img/portrait-nachdenklich.jpg" alt="Katharina Niesche sitzt nachdenklich lächelnd im Garten, das Kinn auf die Hand gestützt" width="692" height="900" loading="lazy" style="object-position:30% 30%"></div>
  </div>
</section>'''


# ================================================================ Konzept J: Inhalt des Guides und Fragen
# Was sie vom Guide hat, ohne den Inhalt vorwegzunehmen. Vorschlag, mit Katharina abstimmen.
GAINS = [
    ('Klarheit', 'statt Rätselraten', 'Du weißt endlich, warum Menschen auf deinem Profil bleiben oder weiterscrollen. Und du hörst auf, ins Blaue zu posten.'),
    ('Fremde Augen', 'statt Betriebsblindheit', 'Du siehst dein Profil so, wie deine Wunschkunden es sehen. Mit all den Stellen, die dir selbst nie auffallen.'),
    ('Du als Mensch', 'statt nur Expertise', 'Du merkst, wo du schon nahbar bist und wo du dich hinter deinem Wissen versteckst. Genau da entsteht Vertrauen.'),
    ('Ein Plan', 'statt tausend Baustellen', 'Du weißt, wo du als Erstes ansetzt. Und du arbeitest direkt im Guide an deinem Profil, statt nur darüber zu lesen.'),
]


def gains(num='05'):
    li = ''.join(f'<li><span aria-hidden="true">{i}</span><strong>{t} <i class="accent">{x}</i></strong><p>{d}</p></li>' for i, (t, x, d) in enumerate(GAINS, 1))
    return f'''<section class="section fit s s-egg" id="nutzen">
  <div class="wrap split split-4-7">
    <div class="stack stack-26 reveal"><p class="kicker"><span>{num}</span><span class="line"></span><span>Was du davon hast</span></p>
      <h2 class="h2">Warum sich deine Zeit <i>für den Guide lohnt.</i></h2>
      <div class="actions"><a class="btn" href="#anmelden" data-jump>Guide holen</a></div></div>
    <ol class="mirror" data-stagger>{li}</ol>
  </div>
  <div class="wrap"><div class="proof-para reveal"><p class="proof-para-a">Statt ins Blaue zu posten, weißt du, warum jemand bleibt.</p><p class="proof-para-b">Und du baust dein Profil genau darauf, damit aus Followern Menschen werden, die dir schreiben.</p></div></div>
</section>'''


def middle(v):
    """Abschnitte nach 03. J hat zusätzlich „Was du davon hast“."""
    if v != 'j':
        return f'{check()}\n\n{why(v)}'
    return f"{check('04')}\n\n{gains('05')}\n\n{why(v, '06')}"


# ================================================================ Seite
MARQ = ['Dein Beitrag', 'Dein Profilfoto', 'Deine Bio', 'Dein About-me-Post', 'Dein Reel', 'Dein Karussell', 'Deine Stories', 'Dein Angebot', 'Dein Link']


def signup(pfx, heading=True):
    h = '<h2 class="gd-form-title">Hol dir deinen Guide</h2>' if heading else ''
    return f'''<div class="gd-signup" data-signup>
      {h}
      <form class="gd-form" action="#" method="post">
        <div class="gd-field"><label for="{pfx}-vorname">Vorname*</label><input id="{pfx}-vorname" name="vorname" type="text" autocomplete="given-name" required></div>
        <div class="gd-field"><label for="{pfx}-mail">E-Mail-Adresse*</label><input id="{pfx}-mail" name="email" type="email" autocomplete="email" required></div>
        <label class="gd-consent"><input type="checkbox" name="einwilligung" required><span class="gd-box" aria-hidden="true"></span>Ich möchte den Guide und deinen Newsletter mit Impulsen, Podcastfolgen und Terminen per Mail bekommen. Abmelden kann ich mich jederzeit. Mehr dazu in der <a href="#">Datenschutzerklärung</a>.*</label>
        <button class="btn" type="submit">Guide per Mail holen</button>
      </form>
      <div class="gd-done" hidden aria-live="polite"><p data-hello>Fast geschafft.</p><p>Schau in dein Postfach und bestätige deine Anmeldung. Dann kommt dein Guide.</p><p class="gd-note">Keine Mail da? Schau auch im Spam-Ordner nach.</p></div>
    </div>'''


HERO = 'Ich schlüpfe in die Rolle deiner Wunschkunden und gehe dein Instagram Station für Station durch. Du siehst, wo sie bleiben und wo sie weiterscrollen.'
HERO_J = ('Du steckst so viel Effort in deinen Content und trotzdem geht es nur schleppend voran, während andere täglich über Instagram neue Kunden und Follower gewinnen. '
          '<b>Damit ist jetzt Schluss.</b> Denn ich nehme dein Profil genau unter die Lupe und zeige dir, was du noch heute ändern kannst, damit die Leute bleiben und nicht weiterscrollen.')
# Platzhalter, bis es das Mockup vom neu gebrandeten Guide gibt (Laptop, Tablet, Handy)
MOCK = '<div class="gd-mock" role="img" aria-label="Platzhalter für das Bild vom Guide"><span class="tag">Hier kommt das Bild vom neuen Guide</span><span>Laptop, Tablet und Handy</span></div>'
# Was im Guide steckt, steht jetzt unten im Abschluss
GET_J = ('<div class="gd-get"><p class="tag">Das bekommst du</p><ul class="gd-points">'
         '<li>9 Stationen, an denen du dein Profil mit den Augen deiner Wunschkunden checkst</li>'
         '<li>Felder, in denen du direkt an deinem Profil arbeitest</li>'
         '<li>Zum Ausfüllen am Laptop oder ausgedruckt</li></ul></div>')
PAIN_LEAD = '<p class="lead">Egal, ob du schon lange sichtbar bist oder gerade erst loslegst. Du steckst so viel rein und weißt nicht, warum so wenig zurückkommt.</p>'
POINTS = '<li>9 Stationen vom ersten Beitrag bis zum Link in deiner Bio</li><li>Selbstcheck und Felder, in denen du direkt an deinem Profil arbeitest</li><li>Zum Ausfüllen am Laptop oder zum Ausdrucken</li>'
POINTS_J = ('<li>Du siehst, wo deine Wunschkunden abspringen und was du als Erstes änderst</li>'
            '<li>9 Stationen zum Selbstcheck, in etwa einer Stunde gemacht</li>'
            '<li>Egal, ob dein Profil schon läuft oder gerade erst entsteht</li>')
PAIN_LISA = '<li>Oder du fängst gerade erst an und willst dein Profil von Anfang an richtig aufbauen, statt später alles umzuwerfen.</li>'
PROMISE_J = '<span>Kostenlos und in etwa einer Stunde gemacht.</span><span>Nicht noch ein Kurs und kein Video-Marathon.</span>'
BIG = 'Mit dem Guide schaust du auf dein Profil <i class="accent">und siehst endlich, was deine Wunschkunden sehen.</i>'
BIG_J = 'Mit dem Guide erkennst du sofort, was du ändern musst, <i class="accent">damit potenzielle Kunden bei dir bleiben und dir folgen.</i>'
PSY = '''
      <li><b>0,1 Sek.</b><p>So schnell entscheiden wir, ob uns ein Gesicht sympathisch ist und ob wir ihm trauen. Dein Profilbild wirkt, bevor jemand ein Wort liest.</p></li>
      <li><b>95 Mio.</b><p>Fotos und Videos am Tag hat Instagram schon 2016 gemeldet, bei 500 Millionen Nutzern. Heute sind es 3 Milliarden. Wer nicht immer wieder auftaucht, geht unter.</p></li>
      <li><b>3 von 120</b><p>In einem Experiment klopften Leute bekannte Lieder auf den Tisch und dachten, jedes zweite wird erraten. Es waren 3 von 120. So ist es oft mit deinem Profil. Du weißt genau, wofür du stehst. Andere brauchen viele Posts aus vielen Blickwinkeln, bis es klick macht.</p></li>
      <li><b>5x</b><p>So viel mehr Likes, Kommentare und Shares pro Post bekommt, wer ein halbes Jahr fast jede Woche postet statt nur ab und zu. Und mit 3 bis 5 Posts pro Woche wächst deine Community doppelt so schnell wie mit 1 bis 2.</p></li>
'''
SRC = 'Zahlen und Studien von Willis und Todorov 2006, Instagram 2016, Meta 2025, Elizabeth Newton 1990, Buffer 2025 und Robert Zajonc 1968'
PSY_J = '''
      <li><b>0,1 Sek.</b><p>So schnell entscheiden wir, ob uns ein Gesicht sympathisch ist. Dein Profilbild wirkt, bevor jemand ein Wort liest.</p></li>
      <li><b>95 Mio.</b><p>Fotos und Videos am Tag hat Instagram schon 2016 gemeldet. Heute gibt es sechsmal so viele Nutzer. Wer nicht immer wieder auftaucht, geht unter.</p></li>
      <li><b>7 Mal</b><p>So oft muss dich jemand sehen, bevor er handelt. Beim ersten Post bleibt kaum jemand hängen.</p></li>
      <li><b>5x</b><p>So viel mehr Likes, Kommentare und Shares pro Post, wenn du ein halbes Jahr fast jede Woche postest statt nur ab und zu.</p></li>
    '''
SRC_J = 'Zahlen von Willis und Todorov 2006, Instagram 2016, Meta 2025 und Buffer 2025. Die 7 ist eine bekannte Faustregel aus dem Marketing, keine Studie.'
CTA3 = '<div class="actions reveal gd-cta3"><a class="btn" href="#anmelden" data-jump>Guide holen</a></div>'


def page(v, name):
    marq = ''.join(f'<span>{w}</span>' for w in MARQ) * 4
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Free Guide · Konzept {v.upper()} · {name} · Katharina Niesche</title>
<meta name="description" content="Kostenloser Guide „Warum ich dir folge und buche“. Dein Instagram aus Sicht deiner Wunschkunden.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:wght@300;400;600&display=swap">
<link rel="stylesheet" href="../../website/assets/tokens.css">
<link rel="stylesheet" href="../../website/assets/website.css">
<link rel="stylesheet" href="handy.css">
<script src="../../website/assets/website.js" defer></script>
<script src="handy.js" defer></script>
</head>
<body>
<!-- Konzept {v.upper()} der Free-Guide-Seite. Erzeugt von build.py, nicht von Hand ändern. -->
<header class="header">
  <div class="wrap">
    <a class="logo" href="../../website/index.html">Katharina Niesche</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav"><span aria-hidden="true"></span>Menü</button>
    <nav class="nav" id="nav" aria-label="Hauptnavigation"><div class="nav-drop"><button class="nav-drop-btn" type="button" aria-expanded="false" aria-controls="nav-angebote">1:1 Mentoring</button><div class="nav-drop-panel" id="nav-angebote"><a href="../../website/neubau.html">Business is Calling Neubau<small>Ready, dein Coaching-Business zu starten?</small></a><a href="../../website/umbau.html">Business is Calling Umbau<small>Ready, dein bestehendes Business zu schärfen?</small></a></div></div><a href="#start" aria-current="page">Free Guide</a><a href="../../website/ueber-mich.html">Über mich</a><a href="#">Veranstaltungen</a><a class="cta" href="#">Strategie-Infocall</a></nav>
  </div>
</header>

<main>

<section class="gd-hero s s-aub" id="start">
  <div class="wrap gd-hero-grid">
    <div class="hero-text" data-enter>
      <p class="kicker"><span class="line"></span><span>Free Guide · kostenlos</span></p>
      <h1 class="h-hero"><span class="ln"><span>Warum ich dir</span></span><span class="ln"><span>folge und</span></span><span class="ln"><span><i>buche.</i></span></span></h1>
      <p class="lead">{HERO_J if v == "j" else HERO}</p>
      {MOCK if v == "j" else f'<ul class="gd-points">{POINTS}</ul>'}
    </div>
    <div class="reveal">{signup('oben')}</div>
  </div>
</section>

<div class="marquee s s-bur" id="laufband" aria-label="Die 9 Stationen des Guides: {', '.join(MARQ)}">
  <div class="marquee-track" aria-hidden="true">{marq}</div>
  <button class="marquee-btn" type="button" data-marquee-toggle aria-controls="laufband" aria-pressed="false">Pause</button>
</div>

<section class="section fit s s-egg" id="jetzt">
  <div class="wrap split split-5-6 pain-split">
    <div class="stack reveal"><p class="kicker"><span>01</span><span class="line"></span><span>Wo du gerade stehst</span></p>
      <h2 class="h2">Du postest und postest. <i>Und irgendwie passiert nichts.</i></h2>
      {"" if v == "j" else PAIN_LEAD}</div>
    <div>
      <ul class="pain{' gd-pain' if v == 'j' else ''}" data-stagger><li>Du füllst dein Profil mit Coaching-Content, zeigst dich, dein Wissen und dein Thema. Und trotzdem folgt dir kaum jemand neu.</li><li>Die Likes kommen von denselben paar Leuten. Anfragen bleiben aus.</li><li>Du schaust bei anderen Coaches vorbei, rutschst in die Vergleichsspirale und überlegst, ob du einfach kopieren sollst.</li><li>Abends liegst du wach mit tausend Fragezeichen. Liegt es an deiner Bio, an deinem Content oder an dir?</li></ul>
      <p class="gd-honest reveal"><b>Nicht für dich, wenn du Hashtag-Tricks oder Reichweite-Hacks suchst.</b> Hier geht es darum, ob dir jemand vertraut.</p>
    </div>
  </div>
  <div class="wrap"><p class="pain-turn reveal"><span class="pain-turn-line" aria-hidden="true"></span><span>Was dir fehlt, ist nicht noch ein Post. <i>Sondern der Blick von außen.</i></span><a class="pain-turn-arrow" href="#weg" data-jump aria-label="Weiter zu: Der Weg deiner Wunschkunden"><span aria-hidden="true">↓</span></a></p></div>
</section>

{section(v)}

<section class="section fit s s-egg" id="warum">
  <div class="wrap">
    <div class="stack section-head reveal"><p class="kicker"><span>03</span><span class="line"></span><span>Warum das so wichtig ist</span></p>
      <h2 class="h2 measure">Ob jemand bleibt, entscheidet sich schnell. <i>Und fast nie bewusst.</i></h2></div>
    <ol class="results gd-results gd-psy" data-stagger>{PSY_J if v == "j" else PSY}</ol>
    <p class="gd-src reveal">{SRC_J if v == "j" else SRC}</p>
    <p class="big gd-big reveal">{BIG_J if v == "j" else BIG}</p>{CTA3 if v == "j" else ""}
  </div>
</section>

{middle(v)}

<section class="section fit s s-but" id="anmelden">
  <div class="wrap closing gd-closing reveal">
    <h2>Dein Profil, <i>mit den Augen deiner Wunschkunden.</i></h2>
    <p class="promise{' promise-lines' if v == 'j' else ''}">{PROMISE_J if v == "j" else "Kostenlos, zum Ausfüllen am Laptop oder zum Ausdrucken."}</p>
    {GET_J if v == "j" else ""}
    {signup('unten', heading=False)}
  </div>
</section>

</main>

<footer class="footer s s-nacht">
  <div class="wrap">
    <div class="footer-top"><span class="footer-name">Katharina <i>Niesche</i></span><span class="tag">Business-Mentorin für Coaches</span></div>
    <div class="footer-cols">
      <div><p class="tag">Seiten</p><a href="../../website/ueber-mich.html">Über mich</a><a href="../../website/neubau.html">1:1 Mentoring</a><a href="#start">Kostenfreier Guide</a><a href="#">Veranstaltungen</a><a href="#">Mein Podcast</a></div>
      <div><p class="tag">Social Media</p><a href="https://www.instagram.com/katharinaniesche">Instagram</a><a href="https://open.spotify.com/show/3E35kanFLtbwVKBiv0YYSd">Spotify</a><a href="#">YouTube</a></div>
      <div><p class="tag">Rechtliches</p><a href="#">Datenschutzerklärung</a><a href="#">Impressum</a><span class="muted footer-copy">© 2026 Katharina Niesche</span></div>
    </div>
  </div>
</footer>

<div class="hd-review s s-nacht"><span>Konzept {v.upper()}</span><a href="index.html">Alle Konzepte</a></div>

</body>
</html>
'''


VARIANTS = {
    'c': ('Notizen am Rand', 'Wie in Runde 2, die feine Linie zeigt genau auf die Stelle. Neu ist der Spotlight, der Rest des Bildschirms wird dunkel und die Stelle leuchtet.', '05 heißt „Warum von mir“.'),
    'h': ('Gedankenblasen am Rand', 'Gleicher Aufbau wie C, nur stehen die Gedanken in Gedankenblasen. Kleine Kreise führen zur Stelle im Handy.', '05 heißt „Warum es diesen Guide gibt“.'),
    'j': ('C mit neuem Inhaltsaufbau', 'Wie C, mit deinem Hero-Text, 01 ohne Lead und deinen Sätzen in 02. Statt Inhalt des Guides zeigt 05, was du davon hast. Mehr Buttons zum Guide.', 'Neu: 05 Was du davon hast.'),
    'i': ('Deine Wunschkundin denkt mit', 'Neben dem Handy sitzt deine Wunschkundin als kleines Porträt. Ihre Gedanken steigen als Blasen über ihr auf, im Handy leuchtet die Stelle.', '05 heißt „Warum von mir“.'),
}

for v, (name, *_) in VARIANTS.items():
    (HERE / f'guide-{v}.html').write_text(page(v, name), encoding='utf-8')

HEADLINKS = '''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:wght@300;400;600&display=swap">
<link rel="stylesheet" href="../../website/assets/tokens.css">
<link rel="stylesheet" href="../../website/assets/website.css">
<link rel="stylesheet" href="handy.css">'''

cards = ''.join(
    f'<li><a href="guide-{v}.html"><span class="num">{v.upper()}</span><strong>{name}</strong><p>{desc} <span class="muted">{extra}</span></p><span class="link">Ansehen</span></a></li>'
    for v, (name, desc, extra) in VARIANTS.items())
(HERE / 'index.html').write_text(f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Free Guide · Konzepte Runde 3 · Katharina Niesche</title>
{HEADLINKS}
</head>
<body>
<main>
<section class="section s s-aub">
  <div class="wrap">
    <div class="stack section-head-lg">
      <p class="kicker"><span class="line"></span><span>Free Guide · Vergleich, Runde 3</span></p>
      <h1 class="h2">Vier Konzepte. <i>Neu ist J, C mit neuem Inhaltsaufbau.</i></h1>
      <p class="lead measure">Jede Seite startet oben. 01, 03 und 04 sind überall gleich und schon nach deinem Feedback überarbeitet. Anders sind nur Abschnitt 02 und die Überschrift von 05.</p>
      <div class="actions"><a class="btn" href="nebeneinander.html">Zwei nebeneinander ansehen</a></div>
    </div>
    <ol class="hd-compare">{cards}</ol>
  </div>
</section>
</main>
</body>
</html>
''', encoding='utf-8')

opts = ''.join(f'<option value="guide-{v}.html">{v.upper()} · {name}</option>' for v, (name, *_) in VARIANTS.items())
(HERE / 'nebeneinander.html').write_text(f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Free Guide · Zwei Konzepte nebeneinander · Katharina Niesche</title>
{HEADLINKS}
</head>
<body class="hd-side-by-side s s-nacht">
<div class="hd-sbs-bar"><a class="link link-quiet" href="index.html">Alle Konzepte</a><label>Links <select data-frame="0">{opts}</select></label><label>Rechts <select data-frame="1">{opts}</select></label></div>
<div class="hd-sbs"><iframe title="Konzept links" src="guide-c.html"></iframe><iframe title="Konzept rechts" src="guide-j.html"></iframe></div>
<script>
const frames = document.querySelectorAll('.hd-sbs iframe');
document.querySelectorAll('select[data-frame]').forEach((s, i) => {{
  s.value = frames[i].getAttribute('src');
  s.addEventListener('change', () => {{ frames[i].src = s.value; }});
}});
</script>
</body>
</html>
''', encoding='utf-8')
print('fertig')
