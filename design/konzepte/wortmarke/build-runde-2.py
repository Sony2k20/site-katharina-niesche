"""Baut runde-2.html (Wortmarke, Runde 2). Aufruf: python3 build-runde-2.py

Alle Maße sind in Einheiten der jeweiligen viewBox. Breiten der Schriften
wurden im Browser gemessen (Breite bei Schriftgröße 1) und stehen in W.
"""
from pathlib import Path

W = {
    'g': {'KATHARINA': 5.845, 'NIESCHE': 4.311, 'KATHARINA NIESCHE': 10.371, 'K': .733, 'N': .749,
          'ATHARINA': 5.112, 'IESCHE': 3.562, ' ': .215},
    'p4': {'SUB': 17.14},
    'p3': {'KATHARINA': 5.225},
    'ni': {'Katharina': 4.437},
}
SUB = 'BUSINESS-MENTORIN FÜR COACHES'


def width(font, s, size, ls):
    key = 'SUB' if s == SUB else s
    return W[font][key] * size + (len(s) - 1) * ls


def t(font, s, x, y, size, ls=0, cls='', anchor_center=None):
    """Text mit fester Länge, damit die Sperrung überall gleich ist.
    anchor_center: x-Mitte statt linker Kante."""
    w = width(font, s, size, ls)
    if anchor_center is not None:
        x = anchor_center - w / 2
    css = {'g': 'g', 'p4': 'p', 'p3': 'p3', 'ni': 'ni'}[font]
    tl = f' textLength="{w:.1f}" lengthAdjust="spacing"' if ls else ''
    klass = f'{css} {cls}'.strip()
    return f'<text class="{klass}" x="{x:.1f}" y="{y:.1f}" font-size="{size}"{tl}>{s}</text>'


def line(x1, y1, x2, y2, w=1.5, cls='ls'):
    return f'<line class="{cls}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke-width="{w}"/>'


def sub_between_lines(cx, y, size, ls, x0, x1, gap=22, lw=1.5):
    """Unterzeile mittig mit Linien links und rechts bis x0 und x1."""
    w = width('p4', SUB, size, ls)
    mid = y - size * .35
    return (line(x0, mid, cx - w / 2 - gap, mid, lw)
            + t('p4', SUB, 0, y, size, ls, anchor_center=cx)
            + line(cx + w / 2 + gap, mid, x1, mid, lw))


MARKS = {}


def mark(key, vb, body, k=.6, hh=40, head=None, label='Katharina Niesche, Business-Mentorin für Coaches'):
    h = f' data-head="{head}"' if head else ''
    MARKS[key] = (f'<template id="m-{key}"><svg class="wm" viewBox="{vb}"{h} style="--k:{k};--hh:{hh}px" '
                  f'role="img" aria-label="{label}">{body}</svg></template>')


# ---------- A · Klassisch ----------
NAME_W = width('g', 'KATHARINA NIESCHE', 100, 6)  # 1133.1

mark('a1', f'0 0 {NAME_W:.1f} 145', t('g', 'KATHARINA NIESCHE', 0, 76, 100, 6)
     + f'<g class="sub">{sub_between_lines(NAME_W / 2, 136, 21, 7, 0, NAME_W)}</g>',
     k=.8, hh=20, head=f'0 0 {NAME_W:.1f} 80')

# 2a gleich groß, gleich gesperrt, mittig
wa = width('g', 'KATHARINA', 100, 14)
mark('2a', f'0 0 {wa:.1f} 240', t('g', 'KATHARINA', 0, 75, 100, 14)
     + t('g', 'NIESCHE', 0, 185, 100, 14, anchor_center=wa / 2)
     + f'<g class="sub">{t("p4", SUB, 0, 235, 17, 5.5, anchor_center=wa / 2)}</g>',
     k=.5, hh=46, head=f'0 0 {wa:.1f} 190')

# 2b gleiche Sperrung in px, Größe macht die gleiche Breite
wb = width('g', 'NIESCHE', 100, 10)
mark('2b', f'0 0 {wb:.1f} 200', t('g', 'KATHARINA', 0, 52.5, 70, 10, anchor_center=wb / 2)
     + t('g', 'NIESCHE', 0, 155.5, 100, 10)
     + f'<g class="sub">{t("p4", SUB, 0, 195.5, 15, 5.1, anchor_center=wb / 2)}</g>',
     k=.42, hh=46, head=f'0 0 {wb:.1f} 160')

# 2c linksbündig wie ein Buchtitel
mark('2c', f'0 0 {wa:.1f} 240', t('g', 'KATHARINA', 0, 75, 100, 14)
     + t('g', 'NIESCHE', 0, 185, 100, 14)
     + f'<g class="sub">{line(0, 225, 60, 225)}{t("p4", SUB, 82, 231, 17, 5.5)}</g>',
     k=.5, hh=46, head=f'0 0 {wa:.1f} 190')

# 2d Unterzeile zwischen den Namen
mark('2d', f'0 0 {wa:.1f} 250', t('g', 'KATHARINA', 0, 75, 100, 14)
     + sub_between_lines(wa / 2, 128, 17, 5.5, 0, wa, gap=20, lw=1.2)
     + t('g', 'NIESCHE', 0, 244, 100, 14, anchor_center=wa / 2),
     k=.5, hh=50)

# 2e Vorname klein, Nachname groß, ohne erzwungene Breite
we = width('g', 'NIESCHE', 110, 6.6)
mark('2e', f'0 0 {we:.1f} 180', t('g', 'KATHARINA', 0, 30, 40, 12, anchor_center=we / 2)
     + t('g', 'NIESCHE', 0, 136.5, 110, 6.6)
     + f'<g class="sub">{t("p4", SUB, 0, 174.5, 14, 4.5, anchor_center=we / 2)}</g>',
     k=.44, hh=46, head=f'0 0 {we:.1f} 142')

# ---------- B · Kursiv und gerade ----------
KAT = '<text class="ni" x="{x}" y="118" font-size="150">Katharina</text>'
NI_W = width('g', 'NIESCHE', 52, 15)  # 314.2


def b_base(line_to=360, kat_x=4):
    return KAT.format(x=kat_x) + (line(4, 160, line_to, 160) if line_to else '') + t('g', 'NIESCHE', 382, 179.5, 52, 15)


LB = 'Katharina Niesche, Business-Mentorin für Coaches'
mark('8a', '0 0 700 190', b_base() + t('p4', SUB, 4, 179.5, 12.5, 5.06), k=.58, hh=46, label=LB)
mark('8b', '0 0 700 190', b_base(line_to=None) + t('p4', SUB, 4, 164.9, 14, 4.14), k=.58, hh=46, label=LB)
mark('8c', '0 0 700 232', b_base() + t('p4', SUB, 0, 224, 14, 6, anchor_center=350), k=.58, hh=50, label=LB)
mark('8d', '0 0 700 212', b_base() + t('p4', SUB, 382, 205, 11.5, 4.18), k=.58, hh=48, label=LB)
kx = (700 - W['ni']['Katharina'] * 150) / 2
nx = (700 - NI_W) / 2
mark('8e', '0 0 700 232', KAT.format(x=f'{kx:.1f}') + line(kx, 160, nx - 22, 160)
     + t('g', 'NIESCHE', nx, 179.5, 52, 15) + line(nx + NI_W + 22, 160, 700 - kx, 160)
     + t('p4', SUB, 0, 224, 13, 5, anchor_center=350), k=.54, hh=52, label=LB)

# ---------- C · Monogramme ----------
MONO = {}


def mono(key, vb, body, label):
    MONO[key] = (vb, body, label)


def kmirror(a, y, size, cls='g'):
    return f'<g transform="translate({a:.1f} 0) scale(-1 1)"><text class="{cls}" x="0" y="{y}" font-size="{size}">K</text></g>'


# ma: Rücken an Rücken, gemeinsamer Strich. Gespiegeltes K endet bei a, N-Stamm liegt im K-Stamm.
a = 171.8
mono('ma', '0 0 305 200', kmirror(a, 175, 200) + f'<text class="g" x="{a - .191 * 200:.1f}" y="175" font-size="200">N</text>',
     'Monogramm KN, Rücken an Rücken mit gemeinsamem Strich')
# mb: Rücken an Rücken mit Luft und feiner Linie
mono('mb', '0 0 380 200', kmirror(a, 175, 200) + line(a + 18, 22, a + 18, 178, 1.5)
     + f'<text class="g" x="{a + 37:.1f}" y="175" font-size="200">N</text>',
     'Monogramm KN, Rücken an Rücken mit Linie')
# mc: Linienzeichnung, normale Reihenfolge
mono('mc', '0 0 345 200', '<g class="ol"><text class="g" x="20" y="175" font-size="200">K</text>'
     '<text class="g" x="177" y="175" font-size="200">N</text></g>', 'Monogramm KN als Linienzeichnung')
# md: Rücken an Rücken als Linienzeichnung
mono('md', '0 0 330 200', f'<g class="ol">{kmirror(a, 175, 200)}<text class="g" x="{a + 4:.1f}" y="175" font-size="200">N</text></g>',
     'Monogramm KN, Rücken an Rücken als Linienzeichnung')
# me: übereinander wie ein Stempel
mono('me', '0 0 180 272', '<text class="g" x="35" y="125" font-size="150">K</text>' + line(40, 141, 140, 141, 1.2)
     + '<text class="g" x="33.8" y="270" font-size="150">N</text>', 'Monogramm K über N')
# mf: kursiv, ineinander laufend
mono('mf', '0 0 330 200', '<text class="ni" x="10" y="178.5" font-size="220">K</text>'
     '<text class="ni" x="133.2" y="178.5" font-size="220">N</text>', 'Monogramm KN kursiv')

# ---------- D · Fünf neue Ideen ----------
cx = NAME_W / 2
mark('n1', f'0 -3 {NAME_W:.1f} 208',
     line(0, 0, NAME_W, 0, 2.4) + line(0, 7, NAME_W, 7, .9) + t('g', 'KATHARINA NIESCHE', 0, 120, 100, 6)
     + line(0, 157, NAME_W, 157, .9) + line(0, 164, NAME_W, 164, 2.4)
     + f'<g class="sub">{t("p4", SUB, 0, 202, 19, 7, anchor_center=cx)}</g>',
     k=.8, hh=28, head=f'0 -3 {NAME_W:.1f} 171')

w2 = width('g', 'NIESCHE', 110, 6)
mark('n2', f'0 0 {w2:.1f} 178',
     t('p3', 'KATHARINA', 0, 27, 38, (w2 - W['p3']['KATHARINA'] * 38) / 8)
     + t('g', 'NIESCHE', 0, 135.5, 110, 6)
     + f'<g class="sub">{t("p4", SUB, 0, 171.5, 14, (w2 - W["p4"]["SUB"] * 14) / 28)}</g>',
     k=.44, hh=48, head=f'0 0 {w2:.1f} 140')

# Kapitälchen: große Initialen, Rest kleiner, eine Grundlinie
big, small, ls3 = 100, 76, 6
w3 = (W['g']['K'] * big + W['g']['ATHARINA'] * small + W['g'][' '] * small + W['g']['N'] * big
      + W['g']['IESCHE'] * small + 16 * ls3)
mark('n3', f'0 0 {w3:.1f} 136',
     f'<text class="g" x="0" y="76" font-size="{small}" letter-spacing="{ls3}"><tspan font-size="{big}">K</tspan>ATHARINA '
     f'<tspan font-size="{big}">N</tspan>IESCHE</text>'
     + f'<g class="sub">{t("p4", SUB, 0, 128, 18, 6, anchor_center=w3 / 2)}</g>',
     k=.74, hh=24, head=f'0 0 {w3:.1f} 82')

# Etikett: Rahmen, die Unterzeile bricht die untere Kante
w4n = width('g', 'KATHARINA NIESCHE', 80, 8)
fw = w4n + 104
sw = width('p4', SUB, 18, 6)
gl, gr = (fw - sw) / 2 - 20, (fw + sw) / 2 + 20
mark('n4', f'-2 -2 {fw + 4:.1f} 164',
     f'<path class="ls" d="M{gl:.1f},150 H0 V0 H{fw:.1f} V150 H{gr:.1f}" stroke-width="1.5"/>'
     + t('g', 'KATHARINA NIESCHE', 52, 105, 80, 8) + t('p4', SUB, 0, 156.3, 18, 6, anchor_center=fw / 2),
     k=.74, hh=36)

# Fundament: gestapelt wie 2b auf einem Sockel in Akzentfarbe
mark('n5', f'0 0 {wb:.1f} 216',
     t('g', 'KATHARINA', 0, 52.5, 70, 10, anchor_center=wb / 2) + t('g', 'NIESCHE', 0, 155.5, 100, 10)
     + f'<rect class="a" x="0" y="173.5" width="{wb:.1f}" height="5"/>'
     + f'<g class="sub">{t("p4", SUB, 0, 208.5, 14, 5, anchor_center=wb / 2)}</g>',
     k=.42, hh=48, head=f'0 0 {wb:.1f} 180')


# ---------- Seite ----------
def variant(key, num, title, text, note):
    return f'''
  <article class="c">
    <div class="c-text">
      <span class="num">{num}</span>
      <h3>{title}</h3>
      <p>{text}</p>
      <p class="muted">{note}</p>
    </div>
    <div class="c-vis">
      <div class="st big s-aub" data-m="{key}"></div>
      <div class="duo"><div class="st s-egg" data-m="{key}"></div><div class="st card s-bur" data-m="{key}"></div></div>
      <div class="bar" data-bar="{key}"></div>
    </div>
  </article>'''


def section(kicker, title, lead, items):
    return f'''
<section class="grp">
  <div class="head">
    <p class="kicker">{kicker}</p>
    <h2>{title}</h2>
    <p class="muted">{lead}</p>
  </div>{''.join(variant(*i) for i in items)}
</section>'''


def mono_tile(key, letter, title, text):
    return f'''
      <div class="m">
        <div class="st s-aub big" data-mono="{key}"></div>
        <h3><span>{letter}</span>{title}</h3>
        <p class="muted">{text}</p>
        <div class="fav" data-fav="{key}"></div>
      </div>'''


A = [
    ('a1', '1', 'Eine Zeile', 'Deine 1 aus Runde 1, kaum verändert. Die Unterzeile ist eine Spur größer, damit sie auf der Visitenkarte lesbar bleibt.', 'Für Website, E-Mail und überall, wo es breit ist.'),
    ('2a', '2a', 'Gleich groß, mittig', 'Beide Namen gleich groß und gleich gesperrt. NIESCHE ist einfach kürzer und steht mittig.', 'Am ruhigsten. Genau die 1, nur umgebrochen.'),
    ('2b', '2b', 'Gleich breit durch Größe', 'Gleicher Abstand zwischen allen Buchstaben, oben und unten. NIESCHE ist dafür etwas größer, so werden beide Zeilen von selbst gleich breit.', 'Die Lösung für das, was dich an der alten 2 gestört hat.'),
    ('2c', '2c', 'Linksbündig', 'Beide Namen links untereinander wie ein Buchtitel. Die Unterzeile beginnt mit einer kurzen Linie.', 'Wirkt moderner und editorialer, aber weniger feierlich als mittig.'),
    ('2d', '2d', 'Unterzeile in der Mitte', 'Die Unterzeile steht zwischen den beiden Namen, mit feinen Linien links und rechts.', 'Eine Einheit, die man nicht auseinandernehmen kann. Für die Kopfzeile zu hoch.'),
    ('2e', '2e', 'Vorname klein', 'KATHARINA klein und gesperrt, NIESCHE groß. Keine Zeile wird auf eine Breite gezwungen.', 'Die alte 2 ohne das Anstrengende.'),
]
B = [
    ('8a', '8a', 'Unterzeile unter der Linie', 'Die Linie bleibt, die Unterzeile steht klein darunter, auf derselben Grundlinie wie NIESCHE.', 'Füllt den leeren Raum unten links.'),
    ('8b', '8b', 'Unterzeile statt Linie', 'Die Unterzeile selbst führt zu NIESCHE hin.', 'Weniger Elemente, aber man liest leicht „Coaches Niesche“ in einem Zug.'),
    ('8c', '8c', 'Unterzeile mittig darunter', 'Die Marke bleibt wie in Runde 1, die Unterzeile steht mittig unter allem.', 'Klar getrennt, dafür etwas höher.'),
    ('8d', '8d', 'Unterzeile unter NIESCHE', 'Rechts unter NIESCHE, genau so breit wie der Nachname.', 'Nachname und Beruf gehören zusammen. Klein wird sie zart.'),
    ('8e', '8e', 'Mittig gestapelt', 'Katharina mittig, NIESCHE zwischen zwei Linien, die Unterzeile darunter.', 'Symmetrisch, gut für Visitenkarte und Instagram.'),
]
D = [
    ('n1', '11', 'Titelseite', 'Dein Name zwischen doppelten Linien wie der Kopf einer Zeitschrift. Die Unterzeile steht darunter.', 'Editorial und selbstbewusst, wie ein Magazin über Personal Brands.'),
    ('n2', '12', 'Zwei Schriften', 'KATHARINA in Poppins, leicht und weit gesperrt, NIESCHE in Gloock. Nur deine beiden Website-Schriften.', 'Modern und klar, die Mischung macht es interessant.'),
    ('n3', '13', 'Kapitälchen', 'Die Anfangsbuchstaben K und N groß, der Rest etwas kleiner auf derselben Linie. Wie in einem schönen Buch.', 'Das KN ist schon im Namen versteckt, ohne extra Monogramm.'),
    ('n4', '14', 'Etikett', 'Dein Name in einem feinen Rahmen, die Unterzeile bricht die untere Kante.', 'Wie ein hochwertiges Etikett. Schön gedruckt, auch als Stempel.'),
    ('n5', '15', 'Fundament', 'Gestapelt wie 2b, darunter ein Sockel in Butter. Das Fundament deiner Brand-Villa.', 'Erzählt deine Arbeit: erst das Fundament, dann der Rest.'),
]

MONO_TILES = [
    ('ma', 'a', 'Rücken an Rücken', 'Das K ist gespiegelt und teilt sich den Strich mit dem N.'),
    ('mb', 'b', 'Rücken an Rücken mit Linie', 'Gespiegeltes K und N mit Luft, dazwischen eine feine Linie in Butter.'),
    ('mc', 'c', 'Als Linie', 'K und N nur als Umriss, gezeichnet wie die Brand-Villa auf deiner Website.'),
    ('md', 'd', 'Rücken an Rücken als Linie', 'Die Idee aus a als Linienzeichnung.'),
    ('me', 'e', 'Übereinander', 'K über N mit einer feinen Linie dazwischen, wie ein Stempel.'),
    ('mf', 'f', 'Kursiv', 'K und N in der Kursive aus 8, sie laufen ineinander.'),
]


def fav_svg(key):
    vb, body, _ = MONO[key]
    x0, y0, w, h = (float(v) for v in vb.split())
    s = max(w, h) * 1.22
    fx, fy = x0 + w / 2 - s / 2, y0 + h / 2 - s / 2
    return (f'<template id="f-{key}"><svg class="fv" viewBox="{fx:.1f} {fy:.1f} {s:.1f} {s:.1f}">'
            f'<rect x="{fx:.1f}" y="{fy:.1f}" width="{s:.1f}" height="{s:.1f}" rx="{s * .12:.1f}" fill="#2D1330"/>{body}</svg></template>')


mono_templates = ''.join(
    f'<template id="mo-{k}"><svg class="wm" viewBox="{vb}" style="--k:.62" role="img" aria-label="{lab}">{body}</svg></template>'
    for k, (vb, body, lab) in MONO.items()) + ''.join(fav_svg(k) for k in MONO)

html = Path(__file__).with_name('page-runde-2.tpl.html').read_text()
html = (html.replace('{{TEMPLATES}}', '\n'.join(MARKS.values()) + '\n' + mono_templates)
        .replace('{{A}}', section('Richtung A', 'Klassisch. <i>Eine Zeile und gestapelt.</i>',
                                  'Die 1 bleibt die Grundlage. Darunter fünf Wege, sie zu stapeln, damit sie auf Visitenkarte und Instagram größer wirkt.', A))
        .replace('{{B}}', section('Richtung B', 'Kursiv und gerade. <i>Jetzt mit Unterzeile.</i>',
                                  'Die 8 mit fünf Möglichkeiten für die Unterzeile. Die Kursive ist Noto Serif Display und steht nur im Logo, auf der Website bleibt es bei Gloock und Poppins.', B))
        .replace('{{C}}', ''.join(mono_tile(*m) for m in MONO_TILES))
        .replace('{{D}}', section('Neu', 'Fünf Ideen, <i>die wir noch nicht hatten.</i>',
                                  'Alle gut lesbar, alle nur aus Gloock und Poppins, keine Schreibschrift.', D)))
Path(__file__).with_name('runde-2.html').write_text(html)
print('runde-2.html geschrieben:', len(MARKS), 'Wortmarken,', len(MONO), 'Monogramme')
