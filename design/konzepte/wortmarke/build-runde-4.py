"""Baut index.html (Wortmarke, Runde 4). Aufruf: python3 build.py

Runde 4: Unterzeile nur noch BUSINESS MENTORIN, dafür größer. Neue Monogramme
nach den Beispielen von Katharina, gebaut aus den Formen von Gloock.
Alle Kanten werden an der sichtbaren Tinte ausgerichtet, nicht an der
Laufweite der Buchstaben. Die Werte in W und INK wurden im Browser gemessen
(bei Schriftgröße 1): W ist die Laufweite eines Wortes, INK je Buchstabe
(linke Tintenkante, rechte Tintenkante, Laufweite).
"""
from pathlib import Path

W = {
    'g': {'KATHARINA': 5.845, 'NIESCHE': 4.311, 'KATHARINA NIESCHE': 10.371, 'KN': 1.482},
    'p4': {'SUB': 9.739},
    'ni': {'Katharina': 4.4370},
}
INK = {
    'g': {'K': (0, .76, .733), 'N': (-.005, .758, .749), 'E': (.008, .593, .606), 'A': (-.024, .711, .684)},
    'ni': {'K': (-.014, .738, .679), 'a': (.033, .52, .536)},
    'p4': {'B': (.077, .564, .613), 'S': (.057, .53, .587), 'N': (.077, .625, .703)},
}
CAP = {'g': .75, 'p4': .70, 'ni': .714}
SUB = 'BUSINESS MENTORIN'
CSS = {'g': 'g', 'p4': 'p', 'ni': 'ni'}


class T:
    """Ein Textstück mit fester Sperrung. Kennt seine sichtbaren Kanten."""

    def __init__(self, font, s, size, ls=0.0):
        self.font, self.s, self.size, self.ls = font, s, size, ls
        key = 'SUB' if s == SUB else s
        self.adv = W[font][key] * size + (len(s) - 1) * ls
        self.l_in = INK[font][s[0]][0] * size                       # Tinte beginnt so weit rechts vom Ursprung
        last = INK[font][s[-1]]
        self.r_in = (last[2] - last[1]) * size                      # Tinte endet so weit vor dem Laufweiten-Ende
        self.ink = self.adv - self.l_in - self.r_in
        self.cap = CAP[font] * size

    def at_ink(self, left, y, cls=''):
        """Setzt den Text so, dass die sichtbare linke Kante bei left liegt."""
        x = left - self.l_in
        tl = f' textLength="{self.adv:.2f}" lengthAdjust="spacing"' if self.ls else ''
        klass = f'{CSS[self.font]} {cls}'.strip()
        return f'<text class="{klass}" x="{x:.2f}" y="{y:.2f}" font-size="{self.size}"{tl}>{self.s}</text>'

    def center(self, cx, y, cls=''):
        return self.at_ink(cx - self.ink / 2, y, cls)

    def right(self, right, y, cls=''):
        return self.at_ink(right - self.ink, y, cls)


def line(x1, y1, x2, y2, w=1.5, cls='ls'):
    return f'<line class="{cls}" x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke-width="{w}"/>'


MARKS = {}


def mark(key, w, h, body, k=.6, hh=40, head=None, label='Katharina Niesche, Business Mentorin'):
    hd = f' data-head="{head}"' if head else ''
    MARKS[key] = (f'<template id="m-{key}"><svg class="wm" viewBox="0 0 {w:.2f} {h:.2f}"{hd} style="--k:{k};--hh:{hh}px" '
                  f'role="img" aria-label="{label}">{body}</svg></template>')


# ---------- 1 · Eine Zeile ----------
name = T('g', 'KATHARINA NIESCHE', 100, 6)
sub = T('p4', SUB, 32, 10)
y_name = name.cap                        # Oberkante der Großbuchstaben genau bei 0
y_sub = y_name + 36 + sub.cap            # 36 Luft zwischen Name und Unterzeile
mid = y_sub - sub.cap / 2
cx = name.ink / 2
sx = cx - sub.ink / 2
mark('1', name.ink, y_sub + 2,
     name.at_ink(0, y_name)
     + '<g class="sub">' + line(0, mid, sx - 24, mid) + sub.center(cx, y_sub) + line(sx + sub.ink + 24, mid, name.ink, mid) + '</g>',
     k=.8, hh=20, head=f'0 0 {name.ink:.2f} {y_name + 2:.2f}')

# ---------- 2d · Gestapelt mit Unterzeile in der Mitte ----------
kat = T('g', 'KATHARINA', 100, 14)
nie = T('g', 'NIESCHE', 100, 14)
sub2 = T('p4', SUB, 28, 8)
gap = 30                                  # Runde 2: 41
cx2 = kat.ink / 2
y1 = kat.cap
y_s = y1 + gap + sub2.cap
y2 = y_s + gap + nie.cap
mid2 = y_s - sub2.cap / 2
s2x = cx2 - sub2.ink / 2
mark('2d', kat.ink, y2 + 2,
     kat.at_ink(0, y1)
     + line(0, mid2, s2x - 20, mid2, 1.2) + sub2.center(cx2, y_s) + line(s2x + sub2.ink + 20, mid2, kat.ink, mid2, 1.2)
     + nie.center(cx2, y2),
     k=.5, hh=50)

# ---------- 8a · Kursiv und gerade ----------
kati = T('ni', 'Katharina', 150)
nie8 = T('g', 'NIESCHE', 52, 15)
sub8_size = 21
y_k = 118
y_n = 179.5
R = kati.ink                               # rechte Kante: Ende vom a in Katharina
n_left = R - nie8.ink
line_end = n_left - 22
probe = T('p4', SUB, sub8_size)
ls8 = (line_end + probe.l_in + probe.r_in - probe.adv) / (len(SUB) - 1)
sub8 = T('p4', SUB, sub8_size, ls8)
y_l8 = y_n - nie8.cap / 2 - 3.5           # optische Mitte von NIESCHE, knapp über der geometrischen
mark('8a', R, y_n + 3,
     kati.at_ink(0, y_k) + line(0, y_l8, line_end, y_l8) + nie8.at_ink(n_left, y_n)
     + sub8.at_ink(0, y_n, 'sub'),
     k=.58, hh=46, head=f'0 0 {R:.2f} {y_n + 3:.2f}')

# ---------- Monogramme ----------
# Gebaut aus den echten Buchstaben von Gloock in Schriftgröße 1000: Großbuchstaben
# reichen von y=0 bis zur Grundlinie y=750. Teile eines Buchstabens werden mit einer
# Maske ausgeblendet. Gemessene Formen (x ab Ursprung des Buchstabens):
#   K: Stamm 84–223, Serifen 0–307, Arm dünn (oben 473–685), Bein dick (unten 464–760)
#   N: linker Stamm dünn 91–108, Diagonale dick, rechter Stamm dünn 646–663
MONO = {}


def mono(key, w, h, body, label, k=.5):
    MONO[key] = (w, h, body, label, k)


def glyph(ch, x, y=750, mask=None, cls='g'):
    m = f' mask="url(#{mask})"' if mask else ''
    return f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" font-size="1000"{m}>{ch}</text>'


def hide(mid, rects=(), polys=()):
    """Maske: alles sichtbar außer den Rechtecken (x1, y1, x2, y2) und Vielecken."""
    r = ''.join(f'<rect x="{x1:.1f}" y="{y1:.1f}" width="{x2 - x1:.1f}" height="{y2 - y1:.1f}" fill="#000"/>'
                for x1, y1, x2, y2 in rects)
    r += ''.join('<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + '" fill="#000"/>' for pts in polys)
    return (f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="-2000" y="-2000" width="6000" height="6000">'
            f'<rect x="-2000" y="-2000" width="6000" height="6000" fill="#fff"/>{r}</mask>')


def n_ohne_stamm(dx, y0=-30, y1=770):
    """Blendet beim N alles links der Diagonale aus: linken Stamm und beide linken Serifen.
    Die linke Kante der Diagonale verläuft bei x = 64 + 0,786 · y (gemessen)."""
    e = lambda y: dx + 61 + .786 * y
    return [(dx - 40, y0), (e(y0), y0), (e(y1), y1), (dx - 40, y1)]


P = 60   # Rand um jedes Monogramm

# A · Spitze (nach Beispiel 1): Der dünne Arm des K und die dicke Diagonale des N
# treffen sich oben unter einer gemeinsamen Serife. Das N verliert seinen linken Stamm.
# dx so gewählt, dass die Oberkante des N (497–690) genau über der Armserife des K (473–685) liegt.
dx = 436
mono('spitze', dx + 758 + 2 * P, 750 + 2 * P,
     '<defs>' + hide('m-sp', polys=[n_ohne_stamm(dx)]) + '</defs>'
     f'<g transform="translate({P},{P})">' + glyph('K', 0) + glyph('N', dx, mask='m-sp') + '</g>',
     'Monogramm KN, Arm und Diagonale bilden eine Spitze')

# B · Rücken an Rücken (nach Beispiel 3): N und K teilen sich einen Stamm.
# Der rechte Stamm des N wird zum Stamm des K, das K verliert seinen eigenen.
dk = 437
mono('ruecken', 1197 + 2 * P, 750 + 2 * P,
     '<defs>' + hide('m-rk', [(dk - 20, -20, dk + 226, 780), (dk - 20, -20, dk + 312, 62), (dk - 20, 688, dk + 312, 780)]) + '</defs>'
     f'<g transform="translate({P},{P})">' + glyph('N', 0) + glyph('K', dk, mask='m-rk') + '</g>',
     'Monogramm NK, die Buchstaben teilen sich den Stamm')

# C · Haarlinie (nach Beispiel 2): A mit einer feinen geschwungenen Linie, die etwa
# in Richtung des K-Arms diagonal durch beide Buchstaben läuft und sich an den Enden einrollt.
hair = ('<g class="lf" stroke-width="15">'
        '<path d="M 140 990 C 330 860, 480 560, 600 380 S 880 -60, 1060 -190"/>'
        '<path d="M 140 990 c -40 26 -84 30 -104 2"/>'
        '<path d="M 1060 -190 c 40 -26 84 -30 104 -2"/></g>'
        '<circle cx="40" cy="984" r="25"/><circle cx="1160" cy="-196" r="25"/>')
ox, oy = P + 20, P + 230
mono('haar', dx + 758 + 2 * P + 40, 750 + 2 * P + 460,
     '<defs>' + hide('m-hr', polys=[n_ohne_stamm(dx)]) + '</defs>'
     f'<g transform="translate({ox},{oy})">' + glyph('K', 0) + glyph('N', dx, mask='m-hr') + hair + '</g>',
     'Monogramm KN mit feiner geschwungener Linie', k=.5)

# ---------- Seite ----------
def fav_svg(key):
    w, h, body, _, _ = MONO[key]
    s = max(w, h) * 1.22
    fx, fy = w / 2 - s / 2, h / 2 - s / 2
    return (f'<template id="f-{key}"><svg class="fv" viewBox="{fx:.1f} {fy:.1f} {s:.1f} {s:.1f}">'
            f'<rect x="{fx:.1f}" y="{fy:.1f}" width="{s:.1f}" height="{s:.1f}" rx="{s * .12:.1f}" fill="#2D1330"/>{body}</svg></template>')


mono_templates = ''.join(
    f'<template id="mo-{k}"><svg class="wm" viewBox="0 0 {w} {h}" style="--k:{kk}" role="img" aria-label="{lab}">{body}</svg></template>'
    for k, (w, h, body, lab, kk) in MONO.items()) + ''.join(fav_svg(k) for k in MONO)


def fav_block(key, letter, title, text):
    return f'''
      <div class="m">
        <div class="st s-aub big" data-mono="{key}"></div>
        <h3><span>{letter}</span>{title}</h3>
        <p class="muted">{text}</p>
        <div class="fav" data-fav="{key}"></div>
        <div class="duo"><div class="st card s-bur" data-mono="{key}"></div><div class="st card s-egg" data-mono="{key}"></div></div>
      </div>'''


def fav_section(key, num, title, changes, use):
    lis = ''.join(f'<li>{c}</li>' for c in changes)
    return f'''
  <article class="fv-sec" id="v-{key}">
    <div class="c">
      <div class="c-text">
        <span class="num">{num}</span>
        <h2>{title}</h2>
        <p class="cap">Was sich geändert hat</p>
        <ul class="changes">{lis}</ul>
        <p class="muted">{use}</p>
      </div>
      <div class="c-vis">
        <div class="st big s-aub" data-m="{key}"></div>
        <div class="duo"><div class="st s-egg" data-m="{key}"></div><div class="st s-bur" data-m="{key}"></div></div>
      </div>
    </div>
    <p class="cap">Im Einsatz</p>
    <div class="use">
      <figure><div class="bar" data-bar="{key}"></div><figcaption>Kopfzeile der Website, echte Größe</figcaption></figure>
      <div class="use-row">
        <figure><div class="st card s-aub" data-m="{key}"></div><figcaption>Visitenkarte, Vorderseite</figcaption></figure>
        <figure><div class="st card s-egg" data-m="{key}"></div><figcaption>Visitenkarte auf Eierschale</figcaption></figure>
        <figure><div class="flyer" data-flyer="{key}"></div><figcaption>Flyer A5</figcaption></figure>
      </div>
      <figure><div class="sizes" data-sizes="{key}"></div><figcaption>Klein: 320, 200 und 120 Pixel breit</figcaption></figure>
    </div>
  </article>'''


FAVS = [
    ('1', '1', 'Eine Zeile', [
        'Die Unterzeile heißt nur noch BUSINESS MENTORIN, ohne Bindestrich.',
        'Sie ist dadurch um die Hälfte größer geworden (32 statt 21), bei gleich feiner Sperrung.',
        'Die Linien links und rechts sind entsprechend kürzer und enden weiter genau an der Kante von K und E.',
    ], 'Für Website, E-Mail und überall, wo es breit ist. Mit 2d zusammen ein Paar: gleiche Schrift, gleiche Unterzeile.'),
    ('2d', '2d', 'Gestapelt, Unterzeile in der Mitte', [
        'Die Unterzeile heißt nur noch BUSINESS MENTORIN, ohne Bindestrich.',
        'Sie ist um zwei Drittel größer geworden (28 statt 17) und steht weiter genau mittig zwischen den Namen.',
        'Die engeren Zeilenabstände aus Runde 3 bleiben.',
    ], 'Für Visitenkarte, Flyer, Instagram und Vorschaubilder. Auf der Website lieber die 1.'),
    ('8a', '8a', 'Kursiv und gerade', [
        'Die Unterzeile heißt nur noch BUSINESS MENTORIN, ohne Bindestrich.',
        'Sie ist um zwei Drittel größer geworden (21 statt 12,5) und weiter genau so lang wie die Linie darüber.',
        'Damit sie unter die Linie passt, sitzt die Linie jetzt auf der optischen Mitte von NIESCHE, einen Hauch über der rechnerischen. So machen es Schriftgestalter auch beim Gedankenstrich.',
    ], 'Die femininere Variante. Funktioniert breit und auf der Visitenkarte. In der Kopfzeile lasse ich die Unterzeile weg.'),
]

MONO_TILES = [
    ('spitze', 'A', 'Spitze', 'Nach deinem ersten Beispiel. Der feine Arm des K und die kräftige Diagonale des N treffen sich oben unter einer gemeinsamen Serife. Das N braucht seinen linken Stamm nicht mehr, das K übernimmt ihn.'),
    ('ruecken', 'B', 'Rücken an Rücken', 'Nach deinem dritten Beispiel. N und K lehnen mit dem Rücken aneinander und teilen sich einen Stamm. Aus zwei Buchstaben wird ein Zeichen.'),
    ('haar', 'C', 'Mit Haarlinie', 'Nach deinem zweiten Beispiel. Wie A, dazu eine feine geschwungene Linie, die beide Buchstaben verbindet und sich an den Enden einrollt wie ein Federstrich.'),
]

html = Path(__file__).with_name('page-runde-4.tpl.html').read_text()
html = (html.replace('{{TEMPLATES}}', '\n'.join(MARKS.values()) + '\n' + mono_templates)
        .replace('{{FAVS}}', ''.join(fav_section(*f) for f in FAVS))
        .replace('{{MONO}}', ''.join(fav_block(*m) for m in MONO_TILES)))
Path(__file__).with_name('runde-4.html').write_text(html)
print('index.html geschrieben:', len(MARKS), 'Wortmarken,', len(MONO), 'Monogramme')
