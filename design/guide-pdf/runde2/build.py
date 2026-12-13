"""Runde 2: drei Konzepte auf Basis von Konzept 1, je 6 Seiten.

Cover, Inhalt, Bevor du startest, Station 1 Eröffnung, Station 1 Wissen, Station 1 Probier es aus.
Aufruf: python3 build.py  → a.html, b.html, c.html. Danach render.py für PDF und Vorschaubilder.
Seite ist 794 x 1123 px (A4 bei 96 dpi), alle Positionen in px.
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from phone import phone, profile, feed, spot, point_on_page, mini_post  # noqa: E402

W, H = 794, 1123
LX = 44  # Reise-Linie links

COACHES = {
    "a": dict(id="a", handle="mira.finanzen", name="Mira Albers", role="Finanzcoach für Frauen",
              bio="Ich helfe dir, Geld zu verstehen und ohne Angst Vermögen aufzubauen.", link="mira-albers.de/guide",
              posts="186", followers="2.940", following="312", highlights=["Über mich", "Stimmen", "Angebot", "Podcast", "Alltag"],
              tiles=["Wer ich bin", "", "3 Fehler beim Sparen", "Geld ist nicht alles", "Mein Weg", ""],
              hook="Du verdienst gut. Und trotzdem ist am Monatsende nichts übrig?",
              caption="Daran liegt es, und so änderst du es ab diesem Monat. Schreib mir GELD per DM, dann schick ich dir meine Checkliste.",
              weak_hook="Montagsgedanken zum Thema Geld", weak_caption="Heute mal ein paar Worte von mir. Was denkt ihr dazu?"),
    "b": dict(id="b", handle="lena.fuehrt", name="Lena Berger", role="Coach für Führungskräfte",
              bio="Ich helfe neuen Führungskräften, ihr Team ohne Dauerstress zu führen.", link="lena-berger.de/start",
              posts="241", followers="4.120", following="388", highlights=["Über mich", "Kunden", "Angebot", "Podcast", "Alltag"],
              tiles=["Wer ich bin", "", "Delegieren ohne Drama", "Neu als Chefin", "Mein Weg", ""],
              hook="Du bist neu Chefin und machst die Arbeit deines Teams einfach mit?",
              caption="Drei Sätze, mit denen du ab morgen abgibst. Schreib mir FÜHREN per DM, dann bekommst du sie als Spickzettel.",
              weak_hook="Leadership ist eine Haltung", weak_caption="Was bedeutet Führung eigentlich für euch? Schreibt es in die Kommentare."),
    "c": dict(id="c", handle="sarah.gruendet", name="Sarah Kühn", role="Business-Coach für Gründerinnen",
              bio="Ich helfe Frauen, ihr erstes Business neben dem Job sicher zu starten.", link="sarah-kuehn.de/guide",
              posts="158", followers="3.210", following="276", highlights=["Über mich", "Stimmen", "Angebot", "Events", "Alltag"],
              tiles=["Wer ich bin", "", "Gründen mit Kind", "Dein erster Preis", "Mein Weg", ""],
              hook="Du willst gründen und wartest auf den perfekten Moment?",
              caption="Warum er nicht kommt und womit du diese Woche anfängst. Schreib mir START per DM für meinen Fahrplan.",
              weak_hook="Mindset ist alles", weak_caption="Glaubt an euch, ihr schafft das. Einen schönen Tag euch allen."),
}

LABELS = {"a": "Der kostenlose Social-Media-Guide für Coaches",
          "b": "Der kostenlose Social-Media-Business-Guide für Coaches",
          "c": "Free Guide · Social Media für Coaches"}

TITLE = 'Warum ich dir folge <i>und buche.</i>'
SUB = "Dein Instagram aus Sicht deiner Wunschkunden."
SEAL = "Zum Ausfüllen<br>am Laptop<br>oder zum<br>Ausdrucken"

# Inhalt: Nummer, Titel, Satz darunter, Seite
TOC = [("00", "Bevor du startest", "Warum es diesen Guide gibt und wie du mit ihm arbeitest", 3),
       ("01", "Dein Beitrag erreicht mich", "Wie ich überhaupt auf dich aufmerksam werde", 4),
       ("02", "Dein Profilfoto", "Bist du mir sympathisch?", 7),
       ("03", "Deine Bio", "Check ich sofort, was du machst?", 10),
       ("04", "Dein About-me-Post", "Wer bist du eigentlich?", 13),
       ("05", "Dein erstes Talking-Head-Reel", "Ich will dich sehen und hören", 16),
       ("06", "Dein Karussell", "Zeig mir, dass du es drauf hast", 19),
       ("07", "Deine Stories", "Dein Alltag macht dich nahbar", 22),
       ("08", "Dein Angebot", "Was kann ich bei dir buchen?", 25),
       ("09", "Dein Link in der Bio", "Mein nächster Schritt ist ein Klick", 28),
       ("✦", "Und jetzt?", "Dein Selbstcheck, deine nächsten Schritte und wie wir zusammenarbeiten können", 31)]

# Bevor du startest
INTRO_H = 'Du gibst dir so viel Mühe. <i>Und trotzdem bucht keiner?</i>'
STORY = [
    "Du postest, du machst Reels, du zeigst dich. Und trotzdem passiert irgendwie nichts. Ein paar Likes, ab und zu ein neuer Follower, aber kaum Anfragen. Ich kenne das. Und ich sag dir ganz ehrlich, an deinem Angebot liegt es meistens nicht.",
    "Es liegt daran, dass du dein Instagram aus deiner Sicht baust. Deine Wunschkunden sehen es aber aus ihrer. Sie scrollen, bleiben kurz hängen, klicken auf dein Profil. Und in wenigen Sekunden entscheiden sie, ob sie bleiben oder weiterscrollen.",
    "Du willst, dass genau die richtigen Menschen bei dir hängen bleiben, dir folgen und irgendwann buchen. Diesen Weg gehen wir jetzt zusammen. In 9 Stationen, vom ersten Beitrag bis zum Klick auf deinen Link. Bei jeder Station hörst du, was deine Wunschkunden denken. Und dann machst du es direkt an deinem Profil besser.",
]
STEPS = [("1", "Lies dich rein", "Jede Station startet mit dem Blick deiner Wunschkunden. Was sie bei dir sehen wollen und was nicht."),
         ("2", "Öffne dein Profil", "Leg dein Handy daneben und schau dir dein eigenes Instagram genauso an. Ganz ehrlich, als wärst du eine Fremde."),
         ("3", "Schreib es auf", "Füll die Felder direkt am Laptop aus oder druck dir den Guide aus. Am Ende jeder Station siehst du, wo du stehst.")]
TIP = "Nimm dir pro Station eine halbe Stunde. Du musst nicht alles an einem Tag schaffen."
FACTS = [("3 Mrd.", "Menschen nutzen Instagram jeden Monat.", "Meta, September 2025"),
         ("40 %", "der Menschen in Deutschland ab 14 sind jede Woche auf Instagram. Facebook schafft 28 %, TikTok 18 %.", "ARD/ZDF-Medienstudie 2026"),
         ("2x", "so schnell wachsen Accounts, die 3 bis 5 Mal pro Woche posten, im Vergleich zu 1 bis 2 Mal.", "Buffer 2025, 2,1 Millionen Beiträge")]
CLOSE = 'Also, schnapp dir dein Handy. <i>Wir fangen beim ersten Beitrag an.</i>'

# Station 1
ST_TITLE = 'Dein Beitrag <i>erreicht mich.</i>'
ST_LEAD = "Bevor ich dein Profil sehe, sehe ich einen Beitrag von dir. Und wenn du nicht regelmäßig postest, weiß ich gar nicht, dass es dich gibt."
ST_DO = "Ich scrolle durch meinen Feed. Dein Beitrag taucht auf."
ST_THINK = "Moment. Genau das ist mein Thema. Wer ist das?"
NEXT = [("Sehen", "Was ich bei dir sehen will und was nicht"),
        ("Beispiel", "Ein Beitrag, der untergeht, und einer, bei dem ich hängen bleibe"),
        ("Probier es aus", "Du arbeitest direkt an deinem Profil")]

JA = ["Dein Gesicht. So erkenne ich dich wieder, wenn du das nächste Mal bei mir auftauchst.",
      "Du postest 3 bis 5 Mal pro Woche. Sonst lande ich gar nicht erst bei dir.",
      "Eine erste Zeile, die genau mein Problem trifft. Da bleib ich hängen.",
      "Ein Karussell mit deiner Positionierung. So weiß ich, wofür du stehst.",
      "Einen klaren Call to Action. Dann weiß ich, was ich als Nächstes tun kann."]
NEIN = ["Nur Text auf Farbe. Dann sehe ich fünf Beiträge von dir und check nicht, dass sie alle von dir sind.",
        "Beiträge, bei denen ich nicht verstehe, was du machst.",
        "Keinen Hinweis, für wen du da bist.",
        "Einen Einstieg, der zu jedem Thema passen würde.",
        "Wochenlang nichts und dann drei Beiträge an einem Tag."]
WHY = ["Ich sehe ihr Gesicht. Beim nächsten Beitrag weiß ich, das ist wieder sie.",
       "Die erste Zeile trifft genau mein Problem.",
       "Am Ende steht, was ich tun soll."]
ERK = 'Auf dich aufmerksam werde ich nicht durch dein Profil. <i>Sondern durch die Beiträge, die bei mir auftauchen.</i>'

POST_SPOT = ("rect", 4, 156, 268, 394, 12)
POST_PT = (4, 330)
AV_SPOT = ("circle", 52, 128, 45)


# ---------------------------------------------------------------- Helfer
def head(cid, title):
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:ital,wght@0,300;0,400;0,600;1,300&display=swap">
<link rel="stylesheet" href="../../website/assets/tokens.css">
<link rel="stylesheet" href="../guide.css">
<link rel="stylesheet" href="runde2.css">
</head><body class="{cid}">
"""


def line_svg(points, dot):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    return f'<svg class="lines" viewBox="0 0 {W} {H}" aria-hidden="true"><path d="{d}"/><circle cx="{dot[0]:.1f}" cy="{dot[1]:.1f}" r="3.2"/></svg>'


def foot(n):
    return f'<div class="foot"><span>@katharinaniesche</span><span>{n}</span></div>'


def jx(n):
    """Position eines Punkts auf der Reise oben (00 bis Und jetzt)."""
    return 60 + n * 67.4


def journey(kind, n, label):
    """Reise-Linie. Es leuchtet nur der Punkt der Seite, auf der man gerade ist."""
    num = TOC[n][0]
    if kind == "left":
        return (f'<div class="jl"></div><span class="jdot" style="left:{LX - 6.5}px;top:58px"></span>'
                f'<p class="kick jlab" style="left:84px;top:57px"><b>{num}</b><span class="line"></span><span>{label}</span></p>')
    x = jx(n)
    return (f'<div class="jt"></div><span class="jdot" style="left:{x - 6.5}px;top:43.5px"></span>'
            f'<p class="kick jlab" style="left:{x - 4}px;top:66px"><b>{num}</b><span class="line"></span><span>{label}</span></p>')


def surface_cls(kind):
    return "jleft" if kind == "left" else "jtop"


# ---------------------------------------------------------------- 1 Cover (Konzept 1)
def cover(cid, surface):
    c = COACHES[cid]
    px, py, pw = 452, 476, 288
    tx, ty = point_on_page(px, py, pw, 52 - 45, 128)
    return f"""<section class="pg {surface} cov">
  <div style="position:absolute;left:60px;top:64px;width:660px"><p class="kick"><span class="line"></span><span>{LABELS[cid]}</span></p>
  <h1 style="margin-top:40px;font-size:88px;line-height:.95">{TITLE}</h1>
  <p style="margin-top:26px;font:400 24px/1.3 var(--serif);color:var(--fg)">{SUB}</p></div>
  {phone(profile(c), px, py, pw, spot(*AV_SPOT))}
  <div class="note" style="left:60px;top:604px;width:250px"><p class="tag">Ich lande auf deinem Profil.</p><p class="thought">Bist du mir sympathisch?</p></div>
  {line_svg([(300, 632), (340, 632), (tx - 6, ty)], (tx - 6, ty))}
  <div class="seal" style="left:64px;top:800px;width:120px;height:120px">{SEAL}</div>
  <div style="position:absolute;left:60px;bottom:60px"><p class="serif" style="font-size:24px">Katharina Niesche</p><p class="txt muted" style="font-size:11px">Business-Mentorin für Coaches · @katharinaniesche</p></div>
</section>"""


# ---------------------------------------------------------------- 2 Inhalt
def toc_items(dots=True, top=0, step=64, lined=False):
    out = []
    for i, (n, t, s, p) in enumerate(TOC):
        dot = f'<span class="jdot hollow"></span>' if dots else ""
        out.append(f'<li class="{"extra" if n in ("00", "✦") else ""}" style="height:{step}px">{dot}<span class="n">{n}</span><span class="t">{t}<span class="s">{s}</span></span><span class="p">{p}</span></li>')
    cls = "toc" + (" lined" if lined else "") + ("" if dots else " nodots")
    return f'<ol class="{cls}" style="top:{top}px">{"".join(out)}</ol>'


def toc_page(cid, surface, kind):
    head_html = '<p class="kick" style="position:absolute;left:84px;top:62px"><span>Inhalt</span><span class="line"></span></p>'
    title = '<h1 style="position:absolute;left:84px;top:96px;width:600px;font-size:62px;line-height:1">Deine Reise <i>durch dein Profil.</i></h1>'
    lead = '<p class="lead" style="position:absolute;left:84px;top:242px;width:540px">Du gehst den Weg, den deine Wunschkunden gehen. Vom ersten Beitrag, der bei ihnen auftaucht, bis zur Buchung.</p>'
    if kind == "left":
        return f"""<section class="pg {surface} toc-pg"><div class="jl"></div>{head_html}{title}{lead}
  {toc_items(top=334, step=64)}{foot(2)}</section>"""
    # Reise oben: die ganze Strecke als Zeitstrahl, darunter die Liste
    dots = "".join(f'<span class="jdot hollow" style="left:{jx(i) - 6.5}px"></span><span class="lab" style="left:{jx(i)}px">{n}</span>' for i, (n, *_r) in enumerate(TOC))
    return f"""<section class="pg {surface} toc-pg"><div class="jt"></div><div class="jmap">{dots}</div>
  <p class="kick" style="position:absolute;left:60px;top:118px"><span>Inhalt</span><span class="line"></span></p>
  <h1 style="position:absolute;left:60px;top:150px;width:620px;font-size:58px;line-height:1">Deine Reise <i>durch dein Profil.</i></h1>
  <p class="lead" style="position:absolute;left:60px;top:288px;width:560px">Du gehst den Weg, den deine Wunschkunden gehen. Vom ersten Beitrag, der bei ihnen auftaucht, bis zur Buchung.</p>
  {toc_items(dots=False, top=372, step=60, lined=True)}{foot(2)}</section>"""


# ---------------------------------------------------------------- 3 Bevor du startest
def facts_html(col=False):
    items = "".join(f'<div><span class="num">{n}</span><p>{t}<small>{s}</small></p></div>' for n, t, s in FACTS)
    return f'<div class="facts{" col" if col else ""}">{items}</div>'


def steps_html(col=False):
    items = "".join(f'<li><b><span>{n}</span>{t}</b>{x}</li>' for n, t, x in STEPS)
    return f'<ol class="steps{" col" if col else ""}">{items}</ol>'


def intro(cid, surface, kind, variant):
    story = "".join(f"<p>{p}</p>" for p in STORY)
    j = journey(kind, 0, "Bevor du startest")
    if variant == "a":  # hell, Geschichte zweispaltig, Schritte und Zahlen als Reihen
        body = f"""<div><h2 style="font-size:42px;line-height:1.04;margin:30px 0 24px;max-width:600px">{INTRO_H}</h2>
    <div class="story">{story}</div></div>
    <div><p class="kick" style="margin-bottom:14px"><span>So arbeitest du mit dem Guide</span><span class="line"></span></p>
    {steps_html()}<p class="tip" style="margin-top:12px">{TIP}</p></div>
    <div><p class="kick" style="margin-bottom:14px"><span>Warum sich der ehrliche Blick lohnt</span><span class="line"></span></p>
    {facts_html()}</div>
    <div class="close"><p class="erk">{CLOSE}</p></div>"""
        return f'<section class="pg {surface} in {surface_cls(kind)}">{j}<div class="pad spread">{body}</div>{foot(3)}</section>'
    if variant == "b":  # hell, links Geschichte, rechts die Zahlen untereinander
        body = f"""<h2 style="font-size:42px;line-height:1.04;margin:30px 0 0;max-width:620px">{INTRO_H}</h2>
    <div style="display:grid;grid-template-columns:1fr 270px;gap:32px">
      <div class="story one">{story}</div>
      <div><p class="kick" style="margin-bottom:4px"><span>Warum sich der Blick lohnt</span></p>{facts_html(col=True)}</div>
    </div>
    <div><p class="kick" style="margin-bottom:14px"><span>So arbeitest du mit dem Guide</span><span class="line"></span></p>
    {steps_html()}<p class="tip" style="margin-top:12px">{TIP}</p></div>
    <div class="close"><p class="erk">{CLOSE}</p></div>"""
        return f'<section class="pg {surface} in {surface_cls(kind)}">{j}<div class="pad spread">{body}</div>{foot(3)}</section>'
    # c: dunkel, mit Foto von Katharina, persönlicher
    body = f"""<div style="display:grid;grid-template-columns:1fr 210px;gap:34px;margin-top:30px">
      <div><h2 style="font-size:38px;line-height:1.05;margin-bottom:20px">{INTRO_H}</h2><div class="story one"><p>{STORY[0]}</p></div></div>
      <div class="photo" style="position:relative;height:280px"><img src="../../website/img/portrait-kaffee.jpg" alt=""></div></div>
    <div class="story nd" style="margin-top:4px"><p>{STORY[1]}</p><p>{STORY[2]}</p></div>
    <p class="kick" style="margin:14px 0 14px"><span>So arbeitest du mit dem Guide</span><span class="line"></span></p>
    {steps_html()}<p class="tip" style="margin-top:10px">{TIP}</p>
    <p class="kick" style="margin:24px 0 12px"><span>Warum sich der ehrliche Blick lohnt</span><span class="line"></span></p>
    {facts_html()}
    <p class="sign" style="margin-top:auto">Deine Katharina</p>"""
    return f'<section class="pg {surface} in {surface_cls(kind)}">{j}<div class="pad">{body}</div>{foot(3)}</section>'


# ---------------------------------------------------------------- 4 Station 1, Eröffnung
def opener(cid, kind, variant):
    c = COACHES[cid]
    j = journey(kind, 1, "Dein Beitrag erreicht mich")
    nxt = "".join(f"<li><b>{b}</b>{t}</li>" for b, t in NEXT)
    if variant == "a":  # Konzept 1: große Ziffer, Text links, Handy rechts, unten was kommt
        px, py, pw = 418, 140, 330
        tx, ty = point_on_page(px, py, pw, *POST_PT)
        return f"""<section class="pg s-bur op jleft">{j}
  <p class="num" style="position:absolute;left:78px;top:100px;font-size:200px;line-height:1;color:var(--accent)">01</p>
  <div style="position:absolute;left:84px;top:330px;width:310px"><h2 style="font-size:48px;line-height:1.02">{ST_TITLE}</h2>
  <p class="lead" style="margin-top:22px">{ST_LEAD}</p></div>
  {phone(feed(c), px, py, pw, spot(*POST_SPOT))}
  <div class="note" style="left:84px;top:640px;width:290px"><p class="tag">{ST_DO}</p><p class="thought">{ST_THINK}</p></div>
  {line_svg([(300, 724), (352, 724), (tx - 8, ty)], (tx - 6, ty))}
  <p class="kick" style="position:absolute;left:84px;top:870px"><span>Auf dieser Station</span><span class="line"></span></p>
  <ol class="next" style="position:absolute;left:84px;right:60px;top:902px">{nxt}</ol>
  {foot(4)}</section>"""
    if variant == "b":  # Konzept 2 ohne Ziffer im Hintergrund: alles mittig, großes Handy
        px, py, pw = 217, 330, 360
        tx, ty = point_on_page(px, py, pw, *POST_PT)
        return f"""<section class="pg s-bur op jtop">{j}
  <h2 style="position:absolute;left:80px;right:80px;top:112px;text-align:center;font-size:54px;line-height:1.02">{ST_TITLE}</h2>
  <p class="lead" style="position:absolute;left:140px;right:140px;top:240px;text-align:center">{ST_LEAD}</p>
  {phone(feed(c), px, py, pw, spot(*POST_SPOT))}
  <div class="note" style="left:44px;top:560px;width:150px"><p class="tag">{ST_DO}</p><p class="thought" style="font-size:19px">{ST_THINK}</p></div>
  {line_svg([(150, 692), (tx - 6, ty)], (tx - 4, ty))}
  {foot(4)}</section>"""
    # c: Titel oben über die ganze Breite, Handy rechts, links Gedanke und was kommt
    px, py, pw = 452, 352, 292
    tx, ty = point_on_page(px, py, pw, *POST_PT)
    return f"""<section class="pg s-bur op jleft">{j}
  <h2 style="position:absolute;left:84px;top:104px;width:640px;font-size:62px;line-height:1">{ST_TITLE}</h2>
  <p class="lead" style="position:absolute;left:84px;top:252px;width:560px">{ST_LEAD}</p>
  {phone(feed(c), px, py, pw, spot(*POST_SPOT))}
  <div class="note" style="left:84px;top:520px;width:290px"><p class="tag">{ST_DO}</p><p class="thought">{ST_THINK}</p></div>
  {line_svg([(300, 604), (372, 604), (tx - 8, ty)], (tx - 6, ty))}
  <p class="kick" style="position:absolute;left:84px;top:740px"><span>Auf dieser Station</span><span class="line"></span></p>
  <ol class="next col" style="position:absolute;left:84px;width:300px;top:772px">{nxt}</ol>
  {foot(4)}</section>"""


# ---------------------------------------------------------------- 5 Station 1, Wissen
def wissen(cid, kind):
    c = COACHES[cid]
    ja = "".join(f"<li>{x}</li>" for x in JA)
    nein = "".join(f"<li>{x}</li>" for x in NEIN)
    why = "".join(f"<li>{x}</li>" for x in WHY)
    body = f"""<h2 style="font-size:36px;line-height:1.06;margin:30px 0 24px">Was ich sehen will. <i>Und was nicht.</i></h2>
    <div class="yn"><div class="ja"><h3>Das will ich sehen</h3><ul>{ja}</ul></div><div class="nein"><h3>Das will ich nicht sehen</h3><ul>{nein}</ul></div></div>
    <p class="kick" style="margin:44px 0 14px"><span>So kann es aussehen</span><span class="line"></span><span class="muted">Beispiel {c['name']}, {c['role']}</span></p>
    <div class="exrow">
      <div class="post"><p class="tag weak">✕ Geht unter</p>{mini_post(c, 'weak')}</div>
      <div class="post"><p class="tag">✦ Hier bleibe ich hängen</p>{mini_post(c, 'strong')}</div>
      <div class="exside"><p class="q" style="margin-bottom:6px">Darum funktioniert der zweite</p><ul class="why">{why}</ul>
        <div class="fact"><p class="num">38 %</p><p>höher ist die Chance auf Likes, wenn ein Gesicht auf dem Foto ist.<small>Georgia Tech und Yahoo Labs, 1,1 Millionen Instagram-Fotos</small></p></div>
        <div class="fact"><p class="num">DM</p><p>Wird ein Beitrag per DM weitergeschickt, zeigt Instagram ihn eher Menschen, die dir noch nicht folgen.<small>Adam Mosseri, Chef von Instagram, 2025</small></p></div>
      </div>
    </div>
    <div class="erkb"><p class="tag">Erkenntnis</p><p class="erk">{ERK}</p></div>"""
    return f'<section class="pg s-egg wi {surface_cls(kind)}">{journey(kind, 1, "Dein Beitrag erreicht mich")}<div class="pad">{body}</div>{foot(5)}</section>'


# ---------------------------------------------------------------- 6 Station 1, Probier es aus
def arbeiten(cid, kind):
    rows = "".join(f'<div class="fld" data-field="s1_konto{i}"></div><div class="fld" data-field="s1_oft{i}"></div><div class="fld" data-field="s1_warum{i}"></div>' for i in (1, 2, 3))
    rate = "".join(f'<label><span class="box" data-field="s1_bewertung_{k.lower()}" data-type="check"></span>{k}</label>' for k in ("Steht", "Halb", "Fehlt"))
    body = f"""<h2 style="font-size:36px;line-height:1.06;margin:30px 0 22px">Jetzt bist du dran. <i>Direkt an deinem Profil.</i></h2>
    <div class="blk"><p class="q">Beobachte dich selbst</p><p class="txt" style="font-size:11.5px;margin:2px 0 10px">Schau dir drei Accounts an, denen du selbst folgst. Wie oft posten sie, und warum bist du ihnen gefolgt?</p>
      <div class="tbl"><span class="th">Account</span><span class="th">Wie oft pro Woche?</span><span class="th">Warum bin ich gefolgt?</span>{rows}</div></div>
    <div class="blk two"><div><p class="q">Wie oft muss ich jemanden sehen, bis ich folge?</p><p class="hint">Meine ehrliche Antwort …</p><div class="fld" data-field="s1_wieoft"></div></div>
      <div><p class="q">Auf wie vielen meiner letzten 9 Beiträge sieht man mein Gesicht?</p><p class="hint">Zähl einfach nach …</p><div class="fld" data-field="s1_gesicht"></div></div></div>
    <div class="blk"><p class="q" style="margin-bottom:10px">Drei Einstiege, bei denen man hängen bleibt</p>
      <ol class="hooks"><li><b>Die Frage</b>Du <i>[Situation]</i> und trotzdem <i>[Problem]</i>?</li><li><b>Die klare Meinung</b>Ich finde, <i>[verbreiteter Rat]</i> bringt dir nichts. Und zwar deshalb.</li><li><b>Der Einblick</b>Das hat sich bei meiner Kundin verändert, als sie <i>[eine Sache]</i> gemacht hat.</li></ol>
      <p class="q" style="margin-top:16px">Die erste Zeile meines nächsten Beitrags</p><div class="fld" data-field="s1_einstieg"></div></div>
    <div class="blk"><p class="q">Mein nächster Beitrag soll klarmachen</p><p class="hint">Ich helfe … bei …</p><div class="fld tall" data-field="s1_klar" data-type="multi"></div></div>
    <div class="blk"><p class="q">Mein Call to Action</p><p class="hint">Zum Beispiel „Schreib mir das Wort Story per DM.“</p><div class="fld" data-field="s1_cta"></div></div>
    <div class="blk grow"><p class="q">Platz für Notizen</p><div class="fld" data-field="s1_notizen" data-type="multi"></div></div>
    <div class="rate"><p class="q">So steht Station 1 bei mir heute</p>{rate}</div>"""
    return f'<section class="pg s-egg ar f-butter {surface_cls(kind)}">{journey(kind, 1, "Dein Beitrag erreicht mich · Probier es aus")}<div class="pad">{body}</div>{foot(6)}</section>'


# ---------------------------------------------------------------- Konzepte
SETUP = {
    # cover-Fläche, Inhalt-Fläche, Reise, Einleitung (Fläche, Variante), Eröffnung
    "a": dict(name="Faden links", cover="s-aub", toc="s-aub", kind="left", intro=("s-egg", "a"), opener="a"),
    "b": dict(name="Faden oben", cover="s-bur", toc="s-aub", kind="top", intro=("s-egg", "b"), opener="b"),
    "c": dict(name="Persönlich", cover="s-aub", toc="s-egg", kind="left", intro=("s-aub", "c"), opener="c"),
}

if __name__ == "__main__":
    for cid, s in SETUP.items():
        pages = [cover(cid, s["cover"]), toc_page(cid, s["toc"], s["kind"]), intro(cid, s["intro"][0], s["kind"], s["intro"][1]),
                 opener(cid, s["kind"], s["opener"]), wissen(cid, s["kind"]), arbeiten(cid, s["kind"])]
        html = head(cid, f"Guide Runde 2 · Konzept {cid.upper()} · {s['name']}") + "\n".join(pages) + "\n</body></html>\n"
        (HERE / f"{cid}.html").write_text(html, encoding="utf-8")
        print("geschrieben", cid)
