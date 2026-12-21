"""Baut index.html (Wortmarke, Runde 3). Aufruf: python3 build.py

Runde 3 optimiert die Favoriten 1, 2d und 8a und zeigt neue Monogramme.
Alle Kanten werden an der sichtbaren Tinte ausgerichtet, nicht an der
Laufweite der Buchstaben. Die Werte in W und INK wurden im Browser gemessen
(bei Schriftgröße 1): W ist die Laufweite eines Wortes, INK je Buchstabe
(linke Tintenkante, rechte Tintenkante, Laufweite).
"""
from pathlib import Path

W = {
    'g': {'KATHARINA': 5.845, 'NIESCHE': 4.311, 'KATHARINA NIESCHE': 10.371, 'KN': 1.482},
    'p4': {'SUB': 17.14},
    'ni': {'Katharina': 4.4370},
}
INK = {
    'g': {'K': (0, .76, .733), 'N': (-.005, .758, .749), 'E': (.008, .593, .606), 'A': (-.024, .711, .684)},
    'ni': {'K': (-.014, .738, .679), 'a': (.033, .52, .536)},
    'p4': {'B': (.077, .564, .613), 'S': (.057, .53, .587)},
}
CAP = {'g': .75, 'p4': .70, 'ni': .714}
SUB = 'BUSINESS-MENTORIN FÜR COACHES'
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


def mark(key, w, h, body, k=.6, hh=40, head=None, label='Katharina Niesche, Business-Mentorin für Coaches'):
    hd = f' data-head="{head}"' if head else ''
    MARKS[key] = (f'<template id="m-{key}"><svg class="wm" viewBox="0 0 {w:.2f} {h:.2f}"{hd} style="--k:{k};--hh:{hh}px" '
                  f'role="img" aria-label="{label}">{body}</svg></template>')


# ---------- 1 · Eine Zeile ----------
name = T('g', 'KATHARINA NIESCHE', 100, 6)
sub = T('p4', SUB, 21, 7)
y_name = name.cap                        # Oberkante der Großbuchstaben genau bei 0
y_sub = y_name + 38 + sub.cap            # 38 Luft zwischen Name und Unterzeile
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
sub2 = T('p4', SUB, 17, 5.5)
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
sub8_size = 12.5
y_k = 118
y_n = 179.5
R = kati.ink                               # rechte Kante: Ende vom a in Katharina
n_left = R - nie8.ink
line_end = n_left - 22
probe = T('p4', SUB, sub8_size)
ls8 = (line_end + probe.l_in + probe.r_in - probe.adv) / 28
sub8 = T('p4', SUB, sub8_size, ls8)
mark('8a', R, y_n + 3,
     kati.at_ink(0, y_k) + line(0, y_n - nie8.cap / 2, line_end, y_n - nie8.cap / 2) + nie8.at_ink(n_left, y_n)
     + sub8.at_ink(0, y_n, 'sub'),
     k=.58, hh=46, head=f'0 0 {R:.2f} {y_n + 3:.2f}')

# ---------- Monogramme ----------
MONO = {}


def mono(key, w, h, body, label, k=.5):
    MONO[key] = (w, h, body, label, k)


# A · Ligatur: K und N übereinander. Sie teilen den Stamm, das Bein vom K legt sich auf die
# Diagonale vom N, der Arm vom K kreuzt sie. Unter der Grundlinie wird sauber abgeschnitten.
mono('lig', 200, 200,
     '<defs><clipPath id="grund"><rect x="0" y="0" width="200" height="175.6"/></clipPath></defs>'
     '<g clip-path="url(#grund)"><text class="g" x="24" y="175" font-size="200">N</text>'
     '<text class="g" x="28" y="175" font-size="200">K</text></g>',
     'Monogramm KN als Ligatur')

# B · Im Freiraum: großes K, kleines N in der Öffnung zwischen Arm und Bein
mono('frei', 180, 200,
     '<text class="g" x="10" y="175" font-size="200">K</text>'
     '<text class="g a" x="113" y="97" font-size="48">N</text>',
     'Monogramm K mit kleinem N')

# C · Torbogen: KN in einem schmalen Bogen, wie die Tür der Brand-Villa
kn = T('g', 'KN', 72, 4)
mono('bogen', 180, 250,
     '<path class="ls" d="M12,246 V92 A78,78 0 0 1 168,92 V246 Z" stroke-width="1.5"/>'
     + kn.center(90, 188),
     'Monogramm KN im Torbogen', k=.36)

# D · Kursiv und gerade: das K aus 8a, das N klein und gerade daneben
mono('kursiv', 190, 196,
     '<text class="ni" x="4.8" y="160" font-size="200">K</text>'
     '<text class="g" x="140" y="160" font-size="58">N</text>'
     + line(0, 182, 183.4, 182, 1.5),
     'Monogramm K kursiv und N gerade', k=.46)

# E · Schrägstrich: K oben links, N versetzt unten rechts, dazwischen eine feine Linie
mono('slash', 300, 210,
     '<text class="g" x="6" y="128" font-size="160">K</text>'
     + line(122, 206, 176, 4, 1.5)
     + '<text class="g" x="160" y="202" font-size="160">N</text>',
     'Monogramm K Schrägstrich N', k=.5)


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
        'Die feinen Linien enden jetzt genau an der sichtbaren Kante von K und E, nicht an der Laufweite. Vorher standen sie rechts einen Hauch über.',
        'Die Unterzeile sitzt optisch exakt in der Mitte und ist mit dem Namen enger verbunden (38 statt 45 Einheiten Abstand).',
        'Die Linien treffen die Unterzeile auf halber Höhe ihrer Großbuchstaben.',
    ], 'Für Website, E-Mail und überall, wo es breit ist. Mit 2d zusammen ein Paar: gleiche Schrift, gleiche Unterzeile.'),
    ('2d', '2d', 'Gestapelt, Unterzeile in der Mitte', [
        'Die Abstände zwischen den Zeilen sind um ein Viertel kleiner (30 statt 41). Die Marke wirkt dadurch kompakter und mehr wie ein Zeichen.',
        'Die Linien reichen genau von der sichtbaren Kante des K bis zum Ende des A.',
        'NIESCHE und die Unterzeile stehen optisch mittig unter KATHARINA, gemessen an der Tinte.',
    ], 'Für Visitenkarte, Flyer, Instagram und Vorschaubilder. Auf der Website lieber die 1.'),
    ('8a', '8a', 'Kursiv und gerade', [
        'Rechts schließen das letzte a von Katharina und das E von NIESCHE jetzt exakt bündig ab, genau wie links das K, die Linie und die Unterzeile.',
        'Die Unterzeile ist genau so lang wie die Linie darüber, beide enden auf derselben Höhe.',
        'NIESCHE, Linie und Unterzeile stehen auf einer gemeinsamen Achse: Linie auf halber Höhe von NIESCHE, Unterzeile auf derselben Grundlinie.',
    ], 'Die femininere Variante. Funktioniert breit und auf der Visitenkarte, in der Kopfzeile wird die Unterzeile sehr klein.'),
]

MONO_TILES = [
    ('lig', 'A', 'Ligatur', 'K und N teilen sich den Stamm. Der Arm des K kreuzt die Diagonale des N, darunter wird die Diagonale zum Bein des K. Ein Zeichen, zwei Buchstaben.'),
    ('frei', 'B', 'Im Freiraum', 'Großes K, in der Öffnung zwischen Arm und Bein sitzt ein kleines N in Butter. Der Freiraum wird zum zweiten Buchstaben.'),
    ('bogen', 'C', 'Torbogen', 'KN in einem schmalen Bogen, wie die Tür deiner Brand-Villa. Bögen sind gerade beliebt bei Personal Brands, wirken aber ruhiger als ein Oval.'),
    ('kursiv', 'D', 'Kursiv und gerade', 'Das K aus 8a, daneben ein kleines gerades N, darunter die Linie. Die Kurzform zur Wortmarke 8a.'),
    ('slash', 'E', 'Schrägstrich', 'K oben, N versetzt darunter, getrennt durch eine feine Linie. Editorial, wie ein Magazin.'),
]

html = Path(__file__).with_name('page-runde-3.tpl.html').read_text()
html = (html.replace('{{TEMPLATES}}', '\n'.join(MARKS.values()) + '\n' + mono_templates)
        .replace('{{FAVS}}', ''.join(fav_section(*f) for f in FAVS))
        .replace('{{MONO}}', ''.join(fav_block(*m) for m in MONO_TILES)))
Path(__file__).with_name('runde-3.html').write_text(html)
print('index.html geschrieben:', len(MARKS), 'Wortmarken,', len(MONO), 'Monogramme')
