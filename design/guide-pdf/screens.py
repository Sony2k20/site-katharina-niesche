"""Weitere Handy-Bildschirme und Beispielbilder für die Stationen 2 bis 9.

Alles im Stil von phone.py: Instagram im Dunkelmodus in unseren Farben, gezeichnet als SVG.
Bildschirme haben das Raster 276 x 598. Beispielbilder sind eigene SVGs und stehen in einem .post-Rahmen,
damit die Farbklassen aus guide.css greifen (plum, but, aub, hair, skin, cloth …).
"""
from html import escape

from phone import t, wrap, face, avatar, icons, STATUS, NAV, tile_text

HEART = 'M0 3.2C0-1.5 6-3 8 1.3C10-3 16-1.5 16 3.2C16 8 8 13 8 13S0 8 0 3.2Z'
BUBBLE = 'M7.5 13A6.5 6.5 0 1 1 13.2 9.8L14.5 14 10.4 12.4A6.5 6.5 0 0 1 7.5 13Z'
SEND = 'M0 1L15 0 7.5 13 6 6.5ZM6 6.5L15 0'


def svg(w, h, body, vb=None):
    return f'<svg viewBox="{vb or f"0 0 {w} {h}"}" aria-hidden="true">{body}</svg>'


def lines_text(x, y, lines, size, cls, anchor="start", lh=1.18):
    return "".join(t(x, round(y + i * size * lh, 1), ln, size, cls, anchor) for i, ln in enumerate(lines))


def pill(cx, y, text, size=11, fill="aub", tcls="bt sf", h=24, pad=26, maxw=250):
    w = min(maxw, len(text) * size * .5 + pad)
    return (f'<rect class="{fill}" x="{cx - w / 2:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="{h / 2}"/>'
            + t(cx, round(y + h / 2 + size * .36, 1), text, size, tcls, "middle"))


def person(cx, top, sc, uid, clip=None):
    """Die gezeichnete Coach, Kopf oben bei top, Mitte cx."""
    g = face(cx - 50 * sc, top - 12 * sc, sc, uid)
    return f'<g clip-path="url(#{clip})">{g}</g>' if clip else g


# ---------------------------------------------------------------- Bildschirme
def reel_screen(c):
    s = [f'<clipPath id="rl-{c["id"]}"><rect width="276" height="598"/></clipPath>', '<rect class="plum" width="276" height="598"/>',
         '<circle class="aub" cx="138" cy="250" r="150"/>', person(138, 168, 2.5, "rl" + c["id"], "rl-" + c["id"]), STATUS,
         t(16, 66, "Reels", 15, "sf cr")]
    s.append(lines_text(138, 112, wrap(c["reel_hook"], 26), 15, "sf bt", "middle"))
    s.append(pill(138, 404, c["reel_sub"], 11.5, "aub", "cr", 26))
    for i, d in enumerate([HEART, BUBBLE, SEND]):
        s.append(f'<path class="o" transform="translate(244 {300 + i * 38}) scale(1.1)" d="{d}"/>')
    s.append(avatar(26, 466, 12, "rla" + c["id"]) + t(46, 470, c["handle"], 10, "b"))
    s.append('<rect x="128" y="458" width="46" height="18" rx="6" style="fill:none;stroke:rgba(247,235,196,.6)"/>' + t(151, 470.5, "Folgen", 8.5, "b", "middle"))
    s.append(t(14, 498, c["reel_caption"], 9.2) + t(14, 514, "Originalton · " + c["handle"], 8.4, "m"))
    s.append('<path d="M14 530H262" style="stroke:rgba(247,235,196,.2);stroke-width:2"/><path d="M14 530H96" style="stroke:var(--butter);stroke-width:2"/>')
    s.append(NAV)
    return "".join(s)


def story_screen(c):
    s = [f'<clipPath id="st-{c["id"]}"><rect width="276" height="598"/></clipPath>', '<rect class="plum" width="276" height="598"/>',
         '<circle class="bur" cx="138" cy="330" r="160"/>', person(138, 214, 2.3, "st" + c["id"], "st-" + c["id"]), STATUS]
    for i in range(5):
        x = 12 + i * 51.2
        fill = "rgba(247,235,196,.95)" if i < 2 else "rgba(247,235,196,.3)"
        s.append(f'<rect x="{x:.1f}" y="40" width="48" height="2.4" rx="1.2" style="fill:{fill}"/>')
        if i == 2:
            s.append(f'<rect x="{x:.1f}" y="40" width="22" height="2.4" rx="1.2" style="fill:rgba(247,235,196,.95)"/>')
    s.append(avatar(26, 64, 12, "sta" + c["id"]) + t(46, 68, c["handle"], 10, "b") + t(46 + len(c["handle"]) * 5.6, 68, "2 Std.", 9, "m"))
    s.append(pill(138, 112, c["story_text"], 11, "aub", "cr", 26))
    s.append('<rect class="crem" x="48" y="380" width="180" height="92" rx="14"/>')
    s.append(t(138, 406, c["poll_q"], 14, "sf on-but", "middle"))
    s.append('<rect class="but" x="60" y="422" width="74" height="36" rx="10"/><rect class="but" x="142" y="422" width="74" height="36" rx="10"/>')
    s.append(t(97, 444, c["poll_a"][0], 11, "b on-but", "middle") + t(179, 444, c["poll_a"][1], 11, "b on-but", "middle"))
    s.append('<rect x="12" y="548" width="196" height="34" rx="17" style="fill:none;stroke:rgba(247,235,196,.55)"/>' + t(28, 569, "Nachricht senden", 10, "m"))
    s.append(f'<path class="o" transform="translate(220 558) scale(1.05)" d="{HEART}"/><path class="o" transform="translate(246 557)" d="{SEND}"/>')
    return "".join(s)


def link_buttons(c, version, y0):
    s = []
    if version == "strong":
        s.append('<rect class="but" x="24" y="{0}" width="228" height="44" rx="22"/>'.format(y0) + t(138, y0 + 27, c["links"][0], 11, "b on-but", "middle"))
        for i, lab in enumerate(c["links"][1:]):
            y = y0 + 56 + i * 50
            s.append(f'<rect x="24" y="{y}" width="228" height="40" rx="20" style="fill:none;stroke:rgba(247,235,196,.5)"/>' + t(138, y + 24.5, lab, 10, "", "middle"))
    else:
        for i, lab in enumerate(c["weak_links"]):
            y = y0 + i * 33
            s.append(f'<rect x="24" y="{y}" width="228" height="27" rx="6" style="fill:rgba(247,235,196,.12)"/>' + t(138, y + 17.5, lab, 9.4, "", "middle"))
    return "".join(s)


def link_screen(c, version="strong", status=True):
    s = ['<rect class="aub" width="276" height="598"/>']
    if status:
        s.append(STATUS)
    s.append('<rect x="12" y="44" width="252" height="28" rx="14" style="fill:rgba(247,235,196,.1)"/>'
             + t(138, 62, c["link"], 9.6, "m", "middle") + '<path class="o thin" d="M24 54l8 8M32 54l-8 8"/>')
    if version == "strong":
        s.append(avatar(138, 132, 38, "lk" + c["id"] + version))
        s.append(t(138, 198, c["name"], 18, "sf cr", "middle"))
        s.append(lines_text(138, 216, wrap(c["role"], 34), 9.6, "m", "middle", 1.3))
        s.append(link_buttons(c, version, 256))
    else:
        s.append('<circle class="plum" cx="138" cy="114" r="26"/>' + t(138, 121, "LB", 16, "sf bt", "middle"))
        s.append(t(138, 164, c["weak_linktitle"], 10, "b", "middle"))
        s.append(link_buttons(c, version, 182))
    return "".join(s)


# ---------------------------------------------------------------- Beispielbilder
def pfp(kind, uid, size=200):
    """Profilfoto als Kreis. kind: nah, fern, landschaft, logo, seite."""
    r = 96
    s = [f'<clipPath id="pf-{uid}"><circle cx="100" cy="100" r="{r}"/></clipPath>', f'<g clip-path="url(#pf-{uid})">']
    if kind == "nah":
        s.append('<rect class="plum" width="200" height="200"/><circle class="bur" cx="100" cy="190" r="90"/>' + person(100, 34, 2.2, uid))
    elif kind in ("fern", "landschaft"):
        s.append('<rect class="aub" width="200" height="200"/><circle class="but" cx="140" cy="62" r="16" style="fill-opacity:.85"/>'
                 '<path d="M0 132L46 88 80 118 118 72 200 140V200H0Z" style="fill:var(--pflaume)"/>'
                 '<path d="M0 160L60 128 120 150 200 126V200H0Z" style="fill:var(--nacht);fill-opacity:.7"/>')
        if kind == "fern":
            s.append(person(98, 132, .3, uid))
    elif kind == "logo":
        s.append('<rect class="plum" width="200" height="200"/>' + t(100, 122, "LB", 64, "sf bt", "middle")
                 + '<path d="M60 140H140" style="stroke:var(--butter);stroke-opacity:.6"/>')
    else:  # seite: von hinten
        s.append('<rect class="plum" width="200" height="200"/><circle class="bur" cx="100" cy="200" r="90"/>'
                 '<path class="cloth" d="M20 200C26 160 58 146 100 146C142 146 174 160 180 200Z"/>'
                 '<path class="hair" d="M100 40C70 40 56 64 58 96C60 120 54 140 48 156C70 160 130 160 152 156C146 140 140 120 142 96C144 64 130 40 100 40Z"/>')
    s.append("</g>")
    ring = '<circle cx="100" cy="100" r="99" style="fill:none;stroke:var(--butter);stroke-width:1.5"/>' if kind == "nah" else ""
    return svg(200, 200, "".join(s) + ring)


def bio_card(c, version, pos=None):
    """Kopf eines Profils mit Bio. pos (dict) bekommt die y-Werte von Name, Bio-Zeilen und Link."""
    strong = version == "strong"
    pos = {} if pos is None else pos
    s = []
    s.append(avatar(44, 46, 30, "bc" + c["id"] + version, ring=strong))
    for x, n, lab in [(96, c["posts"], "Beiträge"), (152, c["followers"], "Follower"), (212, c["following"], "Gefolgt")]:
        s.append(t(x, 45, n, 12, "b") + t(x, 59, lab, 9, "m"))
    s.append(t(14, 104, c["bio_name"] if strong else c["name"], 12.5, "b"))
    pos["name"] = 100
    y = 121
    if strong:
        s.append(t(14, y, c["bio_cat"], 11, "m"))
        y += 17
    pos["lines"] = []
    for ln in (c["bio_strong"] if strong else c["bio_weak"]):
        first = True
        for part in wrap(ln, 37):
            if first:
                pos["lines"].append(y - 4)
                first = False
            s.append(t(14, y, part, 11.4))
            y += 15.5
    if strong:
        s.append('<path class="o" style="stroke:var(--butter)" d="M14 {0}l6-6M16 {1}h4v4"/>'.format(y + 3, y - 3) + t(25, y + 3, c["link"], 11.4, "a"))
        pos["link"] = y - 1
        y += 16
    h = y + 6
    pos["h"] = h
    return svg(276, h, f'<rect width="276" height="{h}" style="fill:var(--nacht)"/>' + "".join(s))


def slide(lines, uid, bg="but", size=21, w=276, h=345, face_sc=None, small=None, pill_text=None, counter=None, top=None, cls=None, chars=20):
    """Eine Seite aus einem Beitrag oder Karussell."""
    dark = bg not in ("but", "crem")
    tc = cls or ("sf on-but" if not dark else "sf cr")
    s = [f'<clipPath id="sl-{uid}"><rect width="{w}" height="{h}"/></clipPath>', f'<rect class="{bg}" width="{w}" height="{h}"/>', f'<g clip-path="url(#sl-{uid})">']
    wrapped = []
    for ln in lines:
        wrapped += wrap(ln, chars)
    lh = size * 1.14
    if face_sc:
        y = top or 30 + size * .8
        s.append(lines_text(w / 2, y, wrapped, size, tc, "middle", 1.14))
        fy = y + (len(wrapped) - 1) * lh + 22
        s.append(f'<circle class="{"plum" if not dark else "aub"}" cx="{w / 2}" cy="{fy + 70 + 60 * face_sc}" r="{w * .4:.0f}"/>')
        s.append(person(w / 2, fy, face_sc, uid))
    else:
        block = len(wrapped) * lh + (len(small) * 16 + 14 if small else 0)
        y = top or (h - block) / 2 + size * .8
        s.append(lines_text(w / 2, y, wrapped, size, tc, "middle", 1.14))
        if small:
            sy = y + (len(wrapped) - 1) * lh + 24
            s.append(lines_text(w / 2, sy, small, 11, "on-but" if not dark else "", "middle", 1.45))
    if pill_text:
        s.append(pill(w / 2, h - 44, pill_text, 11.5, "aub" if not dark else "but", "bt sf" if not dark else "on-but sf", 26))
    if counter:
        s.append(f'<rect class="aub" x="{w - 48}" y="12" width="36" height="18" rx="9"/>' + t(w - 30, 24.5, counter, 8.5, "b", "middle"))
    s.append("</g>")
    return svg(w, h, "".join(s))


def text_slide(title, body, uid, w=276, h=345, bg="crem"):
    """Textwand: viel kleiner Text, wie man ihn überall lesen könnte."""
    s = [f'<rect class="{bg}" width="{w}" height="{h}"/>', t(18, 40, title, 15, "sf on-but")]
    y = 64
    for ln in body:
        for part in wrap(ln, 44):
            s.append(t(18, y, part, 9.4, "on-but"))
            y += 13.5
        y += 4
    return svg(w, h, "".join(s))


def wall_slide(body, uid, bg="bur", w=276, h=276, title=None):
    """Karussell-Seite als Textwand auf Farbe: kein Gesicht, keine Struktur, nur Text."""
    dark = bg not in ("but", "crem")
    tc = "cr" if dark else "on-but"
    s = [f'<rect class="{bg}" width="{w}" height="{h}"/>']
    y = 30
    if title:
        s.append(t(18, y + 6, title, 17, "sf " + tc))
        y += 34
    for ln in body:
        for part in wrap(ln, 40):
            if y > h - 14:
                break
            s.append(t(18, y, part, 10.5, tc))
            y += 14.5
        y += 4
    return svg(w, h, "".join(s))


def reel_cover(c, version, uid):
    w, h = 276, 490
    if version == "weak":
        s = ['<rect class="plum" width="276" height="490"/>',
             '<path d="M0 360C60 330 120 390 180 350S260 330 276 340V490H0Z" style="fill:var(--aubergine)"/>',
             lines_text(138, 210, wrap(c["reel_weak"], 16), 24, "sf cr", "middle", 1.12),
             t(138, 452, "Trending Sound", 10, "m", "middle"),
             '<path class="o" transform="translate(100 444)" d="M0 8V0l8-2v8"/>']
        return svg(w, h, "".join(s))
    s = [f'<clipPath id="rc-{uid}"><rect width="276" height="490"/></clipPath>', '<rect class="plum" width="276" height="490"/>',
         '<circle class="aub" cx="138" cy="250" r="140"/>', person(138, 160, 2.3, uid, f"rc-{uid}"),
         lines_text(138, 60, wrap(c["reel_hook"], 24), 17, "sf bt", "middle", 1.12),
         pill(138, 398, c["reel_sub"], 11.5, "aub", "cr", 28)]
    return svg(w, h, "".join(s))


def story_frame(c, version, uid):
    w, h = 276, 490
    if version == "weak":
        s = ['<rect class="aub" width="276" height="490"/><circle class="but" cx="190" cy="120" r="34" style="fill-opacity:.9"/>',
             '<path d="M0 300C70 280 140 320 276 290V490H0Z" style="fill:var(--pflaume)"/>',
             '<path d="M0 360C80 340 160 380 276 350" style="fill:none;stroke:rgba(247,235,196,.4)"/><path d="M0 400C90 380 170 420 276 392" style="fill:none;stroke:rgba(247,235,196,.3)"/>',
             t(138, 230, c["story_weak"], 22, "sf cr", "middle")]
        return svg(w, h, "".join(s))
    bars = "".join(f'<rect x="{10 + i * 52:.1f}" y="12" width="48" height="2.4" rx="1.2" style="fill:rgba(247,235,196,{.95 if i < 2 else .32})"/>' for i in range(5))
    s = [f'<clipPath id="sf-{uid}"><rect width="276" height="490"/></clipPath>', '<rect class="plum" width="276" height="490"/>',
         '<circle class="bur" cx="138" cy="300" r="150"/>', person(138, 190, 2.1, uid, f"sf-{uid}"), bars,
         pill(138, 64, c["story_text"], 11, "aub", "cr", 26),
         '<rect class="crem" x="48" y="320" width="180" height="92" rx="14"/>', t(138, 346, c["poll_q"], 14, "sf on-but", "middle"),
         '<rect class="but" x="60" y="362" width="74" height="36" rx="10"/><rect class="but" x="142" y="362" width="74" height="36" rx="10"/>',
         t(97, 384, c["poll_a"][0], 11, "b on-but", "middle"), t(179, 384, c["poll_a"][1], 11, "b on-but", "middle")]
    return svg(w, h, "".join(s))


def highlights(labels, strong, uid):
    s = []
    for i, lab in enumerate(labels):
        cx = 30 + i * 60
        if strong:
            s.append(f'<circle cx="{cx}" cy="28" r="24" style="fill:none;stroke:var(--burgundy);stroke-width:1.2"/><circle class="aub" cx="{cx}" cy="28" r="20.5"/>'
                     + t(cx, 33, lab[0], 14, "sf bt", "middle"))
        else:
            fills = ["var(--pflaume)", "#8a6a55", "#c9a27a", "#6b6b6b", "#a88"]
            s.append(f'<circle cx="{cx}" cy="28" r="24" style="fill:none;stroke:rgba(45,19,48,.3)"/><circle cx="{cx}" cy="28" r="20.5" style="fill:{fills[i % 5]};fill-opacity:.55"/>')
        s.append(f'<text x="{cx}" y="70" font-size="10" text-anchor="middle" style="fill:var(--aubergine);font-family:var(--sans)">{escape(lab)}</text>')
    return svg(300, 78, "".join(s))


def link_card(c, version):
    return svg(276, 470, link_screen(c, version, status=False), vb="0 34 276 470")


def offer_screen(c):
    """Lenas Website im Browser: Angebot, für wen, wie es abläuft, erster Schritt."""
    s = ['<rect class="crem" width="276" height="598"/>', '<rect width="276" height="84" style="fill:var(--nacht)"/>', STATUS,
         '<rect x="12" y="46" width="252" height="28" rx="14" style="fill:rgba(247,235,196,.12)"/>' + t(138, 64, c["offer_url"], 9.6, "m", "middle"),
         t(16, 108, c["name"], 11, "sf on-but"), '<path d="M244 100h16M244 105h16M244 110h16" style="stroke:var(--aubergine);stroke-width:1.2"/>',
         f'<text x="16" y="134" font-size="8" style="fill:var(--burgundy);font-weight:600;letter-spacing:1.6px">{escape(c["offer_kick"])}</text>']
    s.append(lines_text(16, 162, wrap(c["offer_title"], 20), 22, "sf on-but", "start", 1.1))
    y = 162 + (len(wrap(c["offer_title"], 20)) - 1) * 24.2 + 24
    for ln in wrap(c["offer_text"], 44):
        s.append(t(16, y, ln, 9.6, "on-but"))
        y += 13.5
    y += 10
    s.append(f'<rect class="bur" x="16" y="{y}" width="190" height="34" rx="17"/>' + t(111, y + 21.5, c["offer_cta"], 10, "b", "middle"))
    y += 58
    s.append(f'<clipPath id="of-{c["id"]}"><rect x="0" y="{y}" width="276" height="{598 - y}"/></clipPath><rect class="aub" x="0" y="{y}" width="276" height="{598 - y}"/>')
    s.append(f'<g clip-path="url(#of-{c["id"]})"><circle class="plum" cx="200" cy="{y + 150}" r="90"/>{person(200, y + 26, 1.4, "of" + c["id"])}</g>')
    s.append(t(16, y + 30, "So läuft es ab", 13, "sf bt"))
    for i, st in enumerate(c["offer_steps"]):
        s.append(t(16, y + 54 + i * 22, f"{i + 1}", 11, "sf bt") + t(30, y + 54 + i * 22, st, 9.4, "b"))
    return "".join(s)
