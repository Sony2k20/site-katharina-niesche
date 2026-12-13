"""Gezeichnetes Handy für den Guide (Instagram im Dunkelmodus in unseren Farben, Stil „Fein“ der Guide-Seite).

Der Bildschirm hat das Raster 276 x 598, der Rahmen 300 x 622. Ein Punkt (x, y) auf dem Bildschirm liegt im
Rahmen bei (x + 12, y + 12). spot() legt das Spotlight auf eine Stelle, point_on_page() rechnet für die Linie
zum Gedanken eine Bildschirmstelle in Seitenkoordinaten um.
"""
from html import escape


def wrap(text, n):
    words, lines, cur = [w for w in text.replace("\n", " ").split(" ") if w], [], ""  # geschütztes Leerzeichen trennt nicht
    for w in words:
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def t(x, y, s, size, cls="", anchor="start", weight=None):
    w = f' font-weight="{weight}"' if weight else ""
    return f'<text class="{cls}" x="{x}" y="{y}" font-size="{size}"{w} text-anchor="{anchor}">{escape(s)}</text>'


def face(tx, ty, sc, uid):
    return (f'<g transform="translate({tx} {ty}) scale({sc})">'
            '<path class="hair" d="M50 12C31 12 22 27 23 47C24 62 19 75 14 88C24 90 31 86 35 79L36 54C36 40 42 31 50 31C58 31 64 40 64 54L65 79C69 86 76 90 86 88C81 75 76 62 77 47C78 27 69 12 50 12Z"/>'
            '<path class="skin" d="M44 64V84H56V64Z"/>'
            '<path class="cloth" d="M4 112C8 91 27 81 50 81C73 81 92 91 96 112L99 230H1Z"/>'
            '<path class="skin" d="M50 31C42 31 36 39 36 50C36 61 42 69 50 69C58 69 64 61 64 50C64 39 58 31 50 31Z"/>'
            '<path class="fln" d="M37 45C42 36 53 33 63 42"/>'
            '<path class="feat" d="M42 51q3 2.2 6 0M52 51q3 2.2 6 0M45 59q5 4 10 0"/></g>')


def avatar(cx, cy, r, uid, ring=True):
    sc = r / 50 * 1.06
    out = ""
    if ring:
        out += f'<circle class="o ring" cx="{cx}" cy="{cy}" r="{r + 4}"/>'
    out += (f'<clipPath id="av-{uid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
            f'<circle class="plum" cx="{cx}" cy="{cy}" r="{r}"/>'
            f'<g clip-path="url(#av-{uid})">{face(cx - 50 * sc, cy - 40 * sc, sc, uid)}</g>')
    return out


STATUS = ('<text class="b" x="30" y="28" font-size="11.5">9:41</text>'
          '<path class="o" stroke-width="2.2" d="M204 28v-3M208.5 28v-5M213 28v-7M217.5 28v-9"/>'
          '<path class="o" d="M224 22a9 9 0 0 1 12 0M227 25a5 5 0 0 1 6 0"/><path class="o" stroke-width="2.6" d="M230 28h.01"/>'
          '<rect class="o thin" x="242" y="19" width="21" height="10.5" rx="3"/><rect class="crem" x="244" y="21" width="14" height="6.5" rx="1.5"/>')

NAV = ('<rect class="o pill" x="46" y="546" width="184" height="38" rx="19"/>'
       '<path class="o" d="M59 570v-7l7-6 7 6v7h-5v-5h-4v5z"/>'
       '<rect class="o" x="95" y="558" width="14" height="14" rx="4"/><path class="o thin" d="M100 562l5 3-5 3z"/>'
       '<path class="o" transform="translate(138 565) scale(0.82)" d="M-8-7L9 0-8 7-5 0Z"/>'
       '<circle class="o" cx="172" cy="564" r="5.5"/><path class="o" d="M176 568l4 4"/>'
       '<circle class="o ring" cx="210" cy="565" r="8"/><circle class="plum" cx="210" cy="565" r="6"/>')

ICONS = ('<path class="o" transform="translate({x} {y})" d="M0 3.2C0-1.5 6-3 8 1.3C10-3 16-1.5 16 3.2C16 8 8 13 8 13S0 8 0 3.2Z"/>'
         '<path class="o" transform="translate({x2} {y})" d="M7.5 13A6.5 6.5 0 1 1 13.2 9.8L14.5 14 10.4 12.4A6.5 6.5 0 0 1 7.5 13Z"/>'
         '<path class="o" transform="translate({x3} {y})" d="M0 1L15 0 7.5 13 6 6.5ZM6 6.5L15 0"/>'
         '<path class="o" transform="translate({x4} {y})" d="M0 0H11V14L5.5 10 0 14Z"/>')


def icons(y, x=14):
    return ICONS.format(x=x, x2=x + 28, x3=x + 56, x4=262 - 11, y=y)


def tile_text(x, y, w, h, lines, size, cls="on-but"):
    lh = size * 1.12
    y0 = y + h / 2 - (len(lines) - 1) * lh / 2 + size * .35
    return "".join(t(x + w / 2, round(y0 + i * lh, 1), ln, size, f"sf {cls}", "middle") for i, ln in enumerate(lines))


def face_tile(y0, w, h, hook, uid, size=17, chars=22, value=None):
    """Starker Beitrag mit Gesicht: Einstieg oben, die Coach darunter. So erkennt man die Person wieder."""
    lines = wrap(hook, chars)
    lh = size * 1.12
    s = [f'<clipPath id="ft-{uid}"><rect x="0" y="{y0}" width="{w}" height="{h}"/></clipPath>',
         f'<rect class="but" x="0" y="{y0}" width="{w}" height="{h}"/>',
         f'<g clip-path="url(#ft-{uid})">']
    top = y0 + 22 + size * .8
    for i, ln in enumerate(lines):
        s.append(t(w / 2, round(top + i * lh, 1), ln, size, "sf on-but", "middle"))
    fy = top + (len(lines) - 1) * lh + 14
    sc = 1.55
    s.append(f'<circle class="plum" cx="{w / 2}" cy="{fy + 150}" r="{w * .42:.0f}"/>')
    s.append(face(w / 2 - 50 * sc, fy - 10, sc, uid))
    if value:  # Nutzen des Beitrags als Text-Sticker auf der Brust, damit man ihn ohne Bildunterschrift sieht
        vs = 12.5
        pw = min(w - 24, len(value) * vs * .5 + 28)
        py = y0 + h - 40
        s.append(f'<rect class="aub" x="{(w - pw) / 2:.1f}" y="{py}" width="{pw:.1f}" height="26" rx="13"/>')
        s.append(f'<text class="sf" x="{w / 2}" y="{py + 17.5}" font-size="{vs}" text-anchor="middle" style="fill:var(--butter)">{value}</text>')
    s.append("</g>")
    return "".join(s)


def profile(c):
    """Profilansicht der Beispiel-Coach."""
    s = [STATUS]
    s.append('<path class="o" d="M17 55l-6 6 6 6"/>' + t(28, 65, c["handle"], 12.5, "b"))
    s.append('<path class="o" stroke-width="2.6" d="M248 62h.01M253 62h.01M258 62h.01"/>')
    s.append(avatar(52, 128, 34, "p" + c["id"]))
    for x, n, lab in [(102, c["posts"], "Beiträge"), (156, c["followers"], "Follower"), (214, c["following"], "Gefolgt")]:
        s.append(t(x, 127, n, 12, "b") + t(x, 141, lab, 9, "m"))
    s.append(t(14, 186, c["name"], 10.5, "b"))
    s.append(t(14, 199, c["role"], 9.2, "m"))
    for i, ln in enumerate(wrap(c["bio"], 44)[:2]):
        s.append(t(14, 213 + i * 13, ln, 9.6))
    s.append('<path class="o" style="stroke:var(--butter)" d="M14 248l6-6M16 242h4v4"/>' + t(25, 248, c["link"], 9.6, "a"))
    s.append('<rect class="but" x="12" y="258" width="124" height="24" rx="7"/>' + t(74, 273.5, "Folgen", 10, "b on-but", "middle"))
    s.append('<rect class="plum" x="140" y="258" width="124" height="24" rx="7"/>' + t(202, 273.5, "Nachricht", 10, "b", "middle"))
    for i, lab in enumerate(c["highlights"]):
        cx = 34 + i * 52
        s.append(f'<circle class="o" cx="{cx}" cy="314" r="20"/><circle class="o thin plum" cx="{cx}" cy="314" r="17"/>' + t(cx, 348, lab, 8.3, "", "middle"))
    s.append('<path class="o thin" d="M39 365h14v14h-14zM39 369.7h14M39 374.3h14M43.7 365v14M48.3 365v14"/>'
             '<rect class="o thin" x="131" y="365" width="14" height="14" rx="3"/><path class="o thin" d="M136 369l5 3-5 3z"/>'
             '<rect class="o thin" x="223" y="365" width="14" height="14" rx="3"/><circle class="o thin" cx="230" cy="370.5" r="2.5"/>')
    s.append('<path class="f" d="M0 388.5h276"/><path class="o ring" d="M0 388.5h92"/>')
    fills = ["but", "plum", "bur", "aub", "but", "plum"]
    for i in range(6):
        x, y = (i % 3) * 92.5, 390 + (i // 3) * 123
        f = fills[i]
        s.append(f'<rect class="{f}" x="{x}" y="{y}" width="91" height="121"/>')
        if f == "plum":
            s.append(f'<clipPath id="tl{i}{c["id"]}"><rect x="{x}" y="{y}" width="91" height="121"/></clipPath><g clip-path="url(#tl{i}{c["id"]})">{face(x + 4, y + 18, .85, "t")}</g>')
            s.append(f'<path class="o" d="M{x + 78} {y + 8}l5 3-5 3z"/>')
        else:
            words = c["tiles"][i % len(c["tiles"])]
            s.append(tile_text(x, y, 91, 121, wrap(words, 11), 12.5, "on-but" if f == "but" else "b"))
        if i < c.get("pins", 1):  # fixierte Beiträge tragen oben rechts eine Stecknadel
            col = "var(--aubergine)" if f == "but" else "var(--butter)"
            px = x + 80 if f != "plum" else x + 66
            s.append(f'<g style="fill:none;stroke:{col};stroke-width:1.1"><circle cx="{px}" cy="{y + 10}" r="2.8"/><path d="M{px} {y + 12.8}v5"/></g>')
    s.append(NAV)
    return "".join(s)


def feed(c, version="strong"):
    """Startseite mit einem Beitrag der Beispiel-Coach, der jemandem vorgeschlagen wird."""
    s = [STATUS]
    s.append(t(16, 66, "Für dich", 15, "sf b", weight=400))
    s.append('<path class="o" transform="translate(214 54)" d="M0 3.2C0-1.5 6-3 8 1.3C10-3 16-1.5 16 3.2C16 8 8 13 8 13S0 8 0 3.2Z"/>'
             '<path class="o" transform="translate(242 54)" d="M0 1L15 0 7.5 13 6 6.5ZM6 6.5L15 0"/>')
    for i, lab in enumerate(["Deine Story", "lisa.lebt", "jule.k", "mareike", "tina.w"]):
        cx = 34 + i * 56
        s.append(f'<circle class="o {"ring" if i else ""}" cx="{cx}" cy="104" r="23"/><circle class="plum" cx="{cx}" cy="104" r="20"/>' + t(cx, 140, lab, 8, "", "middle"))
    s.append('<path class="f" d="M0 152h276"/>')
    s.append(avatar(26, 174, 13, "f" + c["id"] + version, ring=True))
    s.append(t(48, 171, c["handle"], 10.2, "b") + t(48, 183, "Vorgeschlagen für dich", 8.4, "m"))
    s.append(t(262, 177, "Folgen", 9.5, "a", "end"))
    hook = c["hook"] if version == "strong" else c["weak_hook"]
    fill = "but" if version == "strong" else "plum"
    if version == "strong" and c.get("face_post", True):
        s.append(face_tile(196, 276, 276, hook, "fd" + c["id"], value=c.get("value")))
    else:
        s.append(f'<rect class="{fill}" x="0" y="196" width="276" height="276"/>')
        s.append(tile_text(0, 196, 276, 276, wrap(hook, 18), 23, "on-but" if version == "strong" else "b"))
    s.append(f'<rect class="aub" x="230" y="206" width="36" height="18" rx="9"/>' + t(248, 218.5, "1/7", 8.5, "b", "middle"))
    s.append(icons(486))
    cap = c["caption"] if version == "strong" else c["weak_caption"]
    lines = wrap(cap, 50)[:2]
    s.append(t(14, 520, c["handle"], 9.4, "b"))
    for i, ln in enumerate(lines):
        s.append(t(14, 533 + i * 12.5, ln, 9.2))
    s.append(NAV)
    return "".join(s)


def spot(kind, *a):
    """Spotlight: dunkle Fläche mit Loch und leuchtender Rand. kind 'rect' (x, y, w, h, r) oder 'circle' (cx, cy, r)."""
    if kind == "rect":
        x, y, w, h, r = a
        hole = f"M{x + r} {y}H{x + w - r}A{r} {r} 0 0 1 {x + w} {y + r}V{y + h - r}A{r} {r} 0 0 1 {x + w - r} {y + h}H{x + r}A{r} {r} 0 0 1 {x} {y + h - r}V{y + r}A{r} {r} 0 0 1 {x + r} {y}Z"
    else:
        cx, cy, r = a
        hole = f"M{cx - r} {cy}a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 {-2 * r} 0Z"
    glow = "".join(f'<path class="glow" d="{hole}" stroke-width="{sw}" stroke-opacity="{op}"/>' for sw, op in [(14, .07), (8, .14), (4, .3), (1.8, 1)])
    return f'<path class="dim" fill-rule="evenodd" d="M0 0H276V598H0Z{hole}"/>{glow}'


FRAME = ('<svg class="ph-frame" viewBox="0 0 300 622" aria-hidden="true">'
         '<defs><linearGradient id="phb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:var(--pflaume)"/><stop offset=".55" style="stop-color:var(--aubergine)"/><stop offset="1" style="stop-color:var(--nacht)"/></linearGradient></defs>'
         '<path class="body" fill="url(#phb)" d="M48 2H252A46 46 0 0 1 298 48V574A46 46 0 0 1 252 620H48A46 46 0 0 1 2 574V48A46 46 0 0 1 48 2ZM48 12H252A36 36 0 0 1 288 48V574A36 36 0 0 1 252 610H48A36 36 0 0 1 12 574V48A36 36 0 0 1 48 12Z"/>'
         '<path class="o" d="M48 2H252A46 46 0 0 1 298 48V574A46 46 0 0 1 252 620H48A46 46 0 0 1 2 574V48A46 46 0 0 1 48 2Z"/>'
         '<path class="o fine" d="M48 12H252A36 36 0 0 1 288 48V574A36 36 0 0 1 252 610H48A36 36 0 0 1 12 574V48A36 36 0 0 1 48 12Z"/>'
         '<path class="o island" d="M123 22H177A11 11 0 0 1 177 44H123A11 11 0 0 1 123 22Z"/>'
         '<path class="o btns" d="M.8 118v22M.8 160v36M.8 206v36M299.2 176v70"/></svg>')


def phone(screen, x, y, w, spotlight="", halo=True, extra_style=""):
    return (f'<div class="ph" style="left:{x}px;top:{y}px;width:{w}px;{extra_style}">'
            + ('<div class="ph-halo"></div>' if halo else "")
            + f'<div class="ph-screen"><svg viewBox="0 0 276 598" aria-hidden="true">{screen}{spotlight}</svg></div>{FRAME}</div>')


def point_on_page(x, y, w, sx, sy):
    k = w / 300
    return x + (sx + 12) * k, y + (sy + 12) * k


def mini_post(c, version):
    """Ausschnitt eines Beitrags (Kopf, Kachel, Bildunterschrift) für „So kann es aussehen“."""
    strong = version == "strong"
    hook = c["hook"] if strong else c["weak_hook"]
    cap = c["caption"] if strong else c["weak_caption"]
    s = ['<rect width="276" height="404" style="fill:var(--nacht)"/>']
    s.append(avatar(24, 24, 12, "m" + c["id"] + version, ring=strong))
    s.append(t(44, 22, c["handle"], 10, "b") + t(44, 34, "Vorgeschlagen für dich", 8.2, "m"))
    if strong and c.get("face_post", True):
        s.append(face_tile(48, 276, 250, hook, "mp" + c["id"], 18, 22, value=c.get("value")))
    else:
        s.append(f'<rect style="fill:var(--{"butter" if strong else "pflaume"})" x="0" y="48" width="276" height="250"/>')
        s.append(tile_text(0, 48, 276, 250, wrap(hook, 18), 22, "on-but" if strong else "b"))
    s.append(icons(310))
    s.append(t(14, 344, c["handle"], 9.4, "b"))
    for i, ln in enumerate(wrap(cap, 50)[:3]):
        s.append(t(14, 358 + i * 13, ln, 9.2))
    return f'<svg viewBox="0 0 276 404" aria-hidden="true">{"".join(s)}</svg>'
