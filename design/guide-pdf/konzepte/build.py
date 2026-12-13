"""Baut die 5 Konzepte für den neuen Guide (Cover und Station 1 mit Eröffnung, Wissen, Probier es aus).

Aufruf: python3 build.py  → k1.html bis k5.html. Danach render.py für PDF und Vorschaubilder.
Seite ist 794 x 1123 px (A4 bei 96 dpi), alle Positionen in px.
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from phone import phone, profile, feed, spot, point_on_page, mini_post  # noqa: E402

W, H = 794, 1123

COACHES = {
    "k1": dict(id="k1", handle="mira.finanzen", name="Mira Albers", role="Finanzcoach für Frauen",
               bio="Ich helfe dir, Geld zu verstehen und ohne Angst Vermögen aufzubauen.", link="mira-albers.de/guide",
               posts="186", followers="2.940", following="312", highlights=["Über mich", "Stimmen", "Angebot", "Podcast", "Alltag"],
               tiles=["Wer ich bin", "", "3 Fehler beim Sparen", "Geld ist nicht alles", "Mein Weg", ""],
               hook="Du verdienst gut. Und trotzdem ist am Monatsende nichts übrig?",
               caption="Daran liegt es, und so änderst du es ab diesem Monat. Schreib mir GELD per DM, dann schick ich dir meine Checkliste.",
               weak_hook="Montagsgedanken zum Thema Geld", weak_caption="Heute mal ein paar Worte von mir. Was denkt ihr dazu?"),
    "k2": dict(id="k2", handle="lena.fuehrt", name="Lena Berger", role="Coach für Führungskräfte",
               bio="Ich helfe neuen Führungskräften, ihr Team ohne Dauerstress zu führen.", link="lena-berger.de/start",
               posts="241", followers="4.120", following="388", highlights=["Über mich", "Kunden", "Angebot", "Podcast", "Alltag"],
               tiles=["Wer ich bin", "", "Delegieren ohne Drama", "Neu als Chefin", "Mein Weg", ""],
               hook="Du bist neu Chefin und machst die Arbeit deines Teams einfach mit?",
               caption="Drei Sätze, mit denen du ab morgen abgibst. Schreib mir FÜHREN per DM, dann bekommst du sie als Spickzettel.",
               weak_hook="Leadership ist eine Haltung", weak_caption="Was bedeutet Führung eigentlich für euch? Schreibt es in die Kommentare."),
    "k3": dict(id="k3", handle="sarah.gruendet", name="Sarah Kühn", role="Business-Coach für Gründerinnen",
               bio="Ich helfe Frauen, ihr erstes Business neben dem Job sicher zu starten.", link="sarah-kuehn.de/guide",
               posts="158", followers="3.210", following="276", highlights=["Über mich", "Stimmen", "Angebot", "Events", "Alltag"],
               tiles=["Wer ich bin", "", "Gründen mit Kind", "Dein erster Preis", "Mein Weg", ""],
               hook="Du willst gründen und wartest auf den perfekten Moment?",
               caption="Warum er nicht kommt und womit du diese Woche anfängst. Schreib mir START per DM für meinen Fahrplan.",
               weak_hook="Mindset ist alles", weak_caption="Glaubt an euch, ihr schafft das. Einen schönen Tag euch allen."),
    "k4": dict(id="k4", handle="nina.wechselt", name="Nina Brandt", role="Karriere-Coach für Neuorientierung",
               bio="Ich helfe dir, nach Jahren im falschen Job deinen nächsten Schritt zu finden.", link="nina-brandt.de/fragen",
               posts="203", followers="2.580", following="341", highlights=["Über mich", "Stimmen", "Angebot", "Podcast", "Alltag"],
               tiles=["Wer ich bin", "", "Kündigen oder bleiben?", "Dein Sonntags-Blues", "Mein Weg", ""],
               hook="Sonntagabend und dir graut jetzt schon vor Montag?",
               caption="Das sagt dir dein Bauch gerade. Schreib mir MONTAG per DM, dann schick ich dir meine fünf Fragen für den nächsten Schritt.",
               weak_hook="Neue Woche, neue Chancen", weak_caption="Startet gut in die Woche, ihr Lieben. Wie geht es euch heute?"),
    "k5": dict(id="k5", handle="paula.isst", name="Paula Stein", role="Ernährungscoach ohne Diät",
               bio="Ich helfe Frauen, ohne Diät und Kalorienzählen entspannt zu essen.", link="paula-stein.de/guide",
               posts="312", followers="5.060", following="402", highlights=["Über mich", "Stimmen", "Angebot", "Rezepte", "Alltag"],
               tiles=["Wer ich bin", "", "Heißhunger am Abend", "Essen ohne Regeln", "Mein Weg", ""],
               hook="Zehn Diäten probiert und abends isst du trotzdem alles leer?",
               caption="Es liegt nicht an deiner Disziplin. Schreib mir ESSEN per DM, dann zeig ich dir, woran es wirklich liegt.",
               weak_hook="Gesund essen leicht gemacht", weak_caption="Hier ein paar Tipps für euch. Speichert euch den Beitrag ab."),
}

LABELS = {
    "k1": "Der kostenlose Social-Media-Guide für Coaches",
    "k2": "Social Media Business Guide für Coaches · kostenlos",
    "k3": "Der kostenlose Social-Media-Guide für Coaches",
    "k4": "Free Guide · Social Media für Coaches",
    "k5": "Der kostenlose Social-Media-Business-Guide für Coaches",
}

STATIONS = ["Dein Beitrag erreicht mich", "Dein Profilfoto", "Deine Bio", "Dein About-me-Post", "Dein erstes Talking-Head-Reel",
            "Dein Karussell", "Deine Stories", "Dein Angebot", "Dein Link in der Bio"]

TITLE = 'Warum ich dir folge <i>und buche.</i>'
SUB = "Dein Instagram aus Sicht deiner Wunschkunden."
ST_TITLE = 'Dein Beitrag <i>erreicht mich.</i>'
ST_LEAD = "Bevor ich dein Profil sehe, sehe ich einen Beitrag von dir. Wenn du nicht regelmäßig postest, erfahre ich nie, dass es dich gibt."
ST_DO = "Ich scrolle durch meinen Feed. Dein Beitrag taucht auf."
ST_THINK = "Moment. Genau das ist mein Thema. Wer ist das?"
SEAL = "Zum Ausfüllen<br>am Laptop<br>oder zum<br>Ausdrucken"

JA = ["Du postest 3 bis 5 Mal pro Woche. Sonst lande ich gar nicht erst bei dir.",
      "Eine erste Zeile, bei der ich hängen bleibe, weil sie genau mein Problem trifft.",
      "Ein Karussell mit deiner Positionierung. So weiß ich, wofür du stehst.",
      "Einen klaren Call to Action. Dann weiß ich, was ich als Nächstes tun kann."]
NEIN = ["Beiträge, bei denen ich nicht verstehe, was du machst.",
        "Beiträge ohne Hinweis, für wen du da bist.",
        "Einen Einstieg, der zu jedem Thema passen würde.",
        "Lange Pausen zwischen zwei Beiträgen."]
WHY = ["Die erste Zeile trifft ein ganz konkretes Problem.", "Ich erkenne sofort Thema und Wunschkunden.", "Am Ende steht, was ich tun soll."]
ERK = 'Dein erster Eindruck ist nicht dein Profil. <i>Es ist der Beitrag, der bei mir auftaucht.</i>'

# Bildschirmstellen im Handy (Raster 276 x 598)
POST_SPOT = ("rect", 4, 156, 268, 394, 12)
POST_PT = (4, 330)          # linke Kante des Beitrags
POST_PT_R = (272, 330)      # rechte Kante
POST_PT_B = (138, 550)      # Unterkante
AV_SPOT = ("circle", 52, 128, 45)
BIO_SPOT = ("rect", 6, 174, 264, 82, 10)
FOLLOW_SPOT = ("rect", 8, 254, 132, 32, 10)


def head(cid, title):
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:ital,wght@0,300;0,400;0,600;1,300&display=swap">
<link rel="stylesheet" href="../../website/assets/tokens.css">
<link rel="stylesheet" href="../guide.css">
<link rel="stylesheet" href="konzepte.css">
</head><body class="{cid}">
"""


def line_svg(points, dot):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    return f'<svg class="lines" viewBox="0 0 {W} {H}" aria-hidden="true"><path d="{d}"/><circle cx="{dot[0]:.1f}" cy="{dot[1]:.1f}" r="3.2"/></svg>'


def foot(n):
    return f'<div class="foot"><span>@katharinaniesche</span><span>{n}</span></div>'


def prog(active=1):
    return '<div class="prog">' + "".join(f'<span class="{"on" if i < active else ""}"></span>' for i in range(9)) + "</div>"


# ---------------------------------------------------------------- Cover
def cover(cid):
    c = COACHES[cid]
    lab = LABELS[cid]
    if cid == "k1":  # Editorial: Titel oben, Handy unten rechts, Gedanke links mit Linie
        px, py, pw = 452, 476, 288
        tx, ty = point_on_page(px, py, pw, 52 - 45, 128)
        return f"""<section class="pg s-aub cov k1c">
  <div style="position:absolute;left:60px;top:64px;width:640px"><p class="kick"><span class="line"></span><span>{lab}</span></p>
  <h1 style="margin-top:40px;font-size:88px;line-height:.95">{TITLE}</h1>
  <p style="margin-top:26px;font:400 24px/1.3 var(--serif);color:var(--fg)">{SUB}</p></div>
  {phone(profile(c), px, py, pw, spot(*AV_SPOT))}
  <div class="note" style="left:60px;top:604px;width:250px"><p class="tag">Ich lande auf deinem Profil.</p><p class="thought">Bist du mir sympathisch?</p></div>
  {line_svg([(300, 632), (340, 632), (tx - 6, ty)], (tx - 6, ty))}
  <div class="seal" style="left:64px;top:800px;width:120px;height:120px">{SEAL}</div>
  <div style="position:absolute;left:60px;bottom:60px"><p class="serif" style="font-size:24px">Katharina Niesche</p><p class="txt muted" style="font-size:11px">Business-Mentorin für Coaches · @katharinaniesche</p></div>
</section>"""
    if cid == "k2":  # Bühne: alles mittig, großes Handy läuft unten aus der Seite
        px, py, pw = 197, 392, 400
        tx, ty = point_on_page(px, py, pw, 270, 214)
        return f"""<section class="pg s-bur cov k2c">
  <div class="k2-big" aria-hidden="true">?</div>
  <p class="kick" style="position:absolute;left:0;right:0;top:62px;justify-content:center">{lab}</p>
  <h1 style="position:absolute;left:80px;right:80px;top:104px;text-align:center;font-size:76px;line-height:.98">{TITLE}</h1>
  <p class="lead" style="position:absolute;left:0;right:0;top:300px;text-align:center;font-size:15px">{SUB}</p>
  {phone(profile(c), px, py, pw, spot(*BIO_SPOT))}
  <div class="note" style="left:612px;top:560px;width:150px"><p class="tag">Ich lese deine Bio.</p><p class="thought" style="font-size:19px">Check ich sofort, was du machst?</p></div>
  {line_svg([(606, 572), (tx + 6, ty)], (tx + 4, ty))}
  <div class="seal" style="left:52px;top:560px;width:112px;height:112px;font-size:7.5px">{SEAL}</div>
  <div style="position:absolute;left:52px;bottom:56px;width:140px"><p class="serif" style="font-size:20px">Katharina Niesche</p><p class="txt muted" style="font-size:10px;line-height:1.5">Business-Mentorin für Coaches</p></div>
</section>"""
    if cid == "k3":  # Porträt: Foto von Katharina mit Verlauf, kleines Handy davor
        px, py, pw = 70, 560, 240
        tx, ty = point_on_page(px, py, pw, 140, 270)
        return f"""<section class="pg s-aub cov k3c">
  <div class="k3-photo"><img src="../../website/img/portrait-garten.jpg" alt=""></div>
  <p class="kick" style="position:absolute;left:60px;top:64px"><span class="line"></span><span>{lab}</span></p>
  <h1 style="position:absolute;left:60px;top:118px;width:470px;font-size:80px;line-height:.96">{TITLE}</h1>
  <p class="lead" style="position:absolute;left:60px;top:430px;width:330px;font:400 22px/1.3 var(--serif);color:var(--fg)">{SUB}</p>
  {phone(profile(c), px, py, pw, spot(*FOLLOW_SPOT))}
  <div class="note" style="left:350px;top:760px;width:200px"><p class="tag">Ich habe genug gesehen.</p><p class="thought">Folge ich dir?</p></div>
  {line_svg([(344, 790), (tx + 6, ty)], (tx + 4, ty))}
  <div style="position:absolute;right:60px;bottom:60px;text-align:right"><p class="serif" style="font-size:24px">Katharina Niesche</p><p class="txt" style="font-size:11px">Business-Mentorin für Coaches · @katharinaniesche</p></div>
  <div class="seal" style="right:60px;top:62px;width:112px;height:112px;font-size:7.5px">{SEAL}</div>
</section>"""
    if cid == "k4":  # Roter Faden: Linie mit den 9 Stationen links, wie die Über-mich-Seite
        px, py, pw = 470, 420, 272
        dots = "".join(f'<div class="k4-st" style="top:{452 + i * 64}px"><span class="k4-dot"></span><b>{i + 1:02d}</b><span>{s}</span></div>' for i, s in enumerate(STATIONS))
        return f"""<section class="pg s-aub cov k4c">
  <div class="k4-line" style="top:420px;bottom:0"></div>
  <p class="kick" style="position:absolute;left:60px;top:64px"><span class="line"></span><span>{lab}</span></p>
  <h1 style="position:absolute;left:60px;top:116px;width:680px;font-size:86px;line-height:.95">{TITLE}</h1>
  <p class="lead" style="position:absolute;left:60px;top:330px;font-size:15px">{SUB} <span class="muted">In 9 Stationen.</span></p>
  {dots}
  {phone(profile(c), px, py, pw)}
  <div class="seal" style="right:56px;top:300px;width:100px;height:100px;font-size:7px">{SEAL}</div>
  <div style="position:absolute;right:60px;bottom:40px;text-align:right"><p class="serif" style="font-size:20px">Katharina Niesche</p><p class="txt muted" style="font-size:10px">Business-Mentorin für Coaches</p></div>
</section>"""
    # k5: Zwei Flächen, Handy über der Kante
    px, py, pw = 476, 250, 270
    cells = "".join(f'<li><b>{i + 1:02d}</b>{s}</li>' for i, s in enumerate(STATIONS))
    return f"""<section class="pg s-aub cov k5c">
  <div class="s-egg k5-low" style="top:690px"><p class="kick" style="margin-bottom:18px">Die 9 Stationen</p><ol class="k5-grid">{cells}</ol>
    <p class="serif" style="position:absolute;left:60px;bottom:52px;font-size:20px">Katharina Niesche <span class="txt" style="font:300 11px var(--sans);color:var(--muted);margin-left:10px">Business-Mentorin für Coaches · @katharinaniesche</span></p></div>
  <p class="kick" style="position:absolute;left:60px;top:64px"><span class="line"></span><span>{lab}</span></p>
  <h1 style="position:absolute;left:60px;top:118px;width:400px;font-size:76px;line-height:.96">{TITLE}</h1>
  <p class="lead" style="position:absolute;left:60px;top:470px;width:340px;font-size:15px">{SUB}</p>
  <div class="seal" style="left:60px;top:546px;width:100px;height:100px;font-size:7px">{SEAL}</div>
  {phone(profile(c), px, py, pw, spot(*AV_SPOT))}
</section>"""


# ---------------------------------------------------------------- Station 1, Eröffnung
def opener(cid):
    c = COACHES[cid]
    if cid == "k1":
        px, py, pw = 418, 190, 340
        tx, ty = point_on_page(px, py, pw, *POST_PT)
        return f"""<section class="pg s-aub op k1o">
  <p class="kick" style="position:absolute;left:60px;top:64px"><span>Station 1 von 9</span><span class="line"></span></p>
  <div style="position:absolute;right:60px;top:68px">{prog(1)}</div>
  <p class="num" style="position:absolute;left:52px;top:96px;font-size:250px;line-height:1;color:var(--accent)">1</p>
  <div style="position:absolute;left:60px;top:370px;width:330px"><h2 style="font-size:48px;line-height:1.02">{ST_TITLE}</h2>
  <p class="lead" style="margin-top:22px">{ST_LEAD}</p></div>
  {phone(feed(c), px, py, pw, spot(*POST_SPOT))}
  <div class="note" style="left:60px;top:720px;width:300px"><p class="tag">{ST_DO}</p><p class="thought">{ST_THINK}</p></div>
  {line_svg([(312, 806), (360, 806), (tx - 8, ty)], (tx - 6, ty))}
  {foot(6)}
</section>"""
    if cid == "k2":
        px, py, pw = 217, 322, 360
        tx, ty = point_on_page(px, py, pw, *POST_PT)
        return f"""<section class="pg s-bur op k2o">
  <div class="k2-big" aria-hidden="true">1</div>
  <p class="kick" style="position:absolute;left:0;right:0;top:62px;justify-content:center">Station 1 von 9</p>
  <h2 style="position:absolute;left:80px;right:80px;top:100px;text-align:center;font-size:54px;line-height:1.02">{ST_TITLE}</h2>
  <p class="lead" style="position:absolute;left:150px;right:150px;top:226px;text-align:center">{ST_LEAD}</p>
  {phone(feed(c), px, py, pw, spot(*POST_SPOT))}
  <div class="note" style="left:44px;top:540px;width:150px"><p class="tag">{ST_DO}</p><p class="thought" style="font-size:19px">{ST_THINK}</p></div>
  {line_svg([(150, 672), (tx - 6, ty)], (tx - 4, ty))}
  {foot(6)}
</section>"""
    if cid == "k3":
        px, py, pw = 430, 120, 320
        tx, ty = point_on_page(px, py, pw, *POST_PT_B)
        toc = "".join(f'<li class="{"on" if i == 0 else ""}"><b>{i + 1}</b>{s}</li>' for i, s in enumerate(STATIONS))
        return f"""<section class="pg s-aub op k3o">
  <p class="kick" style="position:absolute;left:60px;top:64px"><span>Station 1 von 9</span><span class="line"></span></p>
  <p class="num" style="position:absolute;left:56px;top:100px;font-size:150px;line-height:1;color:var(--accent)">01</p>
  <h2 style="position:absolute;left:60px;top:270px;width:330px;font-size:46px;line-height:1.03">{ST_TITLE}</h2>
  <p class="lead" style="position:absolute;left:60px;top:390px;width:320px">{ST_LEAD}</p>
  <ol class="k3-toc" style="position:absolute;left:60px;top:600px;width:320px">{toc}</ol>
  {phone(feed(c), px, py, pw, spot(*POST_SPOT))}
  <div class="note" style="left:430px;top:850px;width:320px;text-align:center"><p class="tag">{ST_DO}</p><p class="thought">{ST_THINK}</p></div>
  {line_svg([(590, 842), (tx, ty + 6)], (tx, ty + 4))}
  {foot(6)}
</section>"""
    if cid == "k4":
        px, py, pw = 452, 420, 292
        tx, ty = point_on_page(px, py, pw, *POST_PT)
        dots = "".join(f'<span class="k4-dot sm" style="top:{470 + i * 72}px"></span>' for i in range(8))
        return f"""<section class="pg s-aub op k4o">
  <div class="k4-line" style="top:0;bottom:0"></div>
  <div class="k4-line k4-fill" style="top:0;height:150px"></div>
  <span class="k4-dot on" style="top:142px"></span>{dots}
  <p class="kick" style="position:absolute;left:100px;top:138px"><span>Station 1 von 9</span><span class="line"></span></p>
  <h2 style="position:absolute;left:100px;top:180px;width:620px;font-size:60px;line-height:1">{ST_TITLE}</h2>
  <p class="lead" style="position:absolute;left:100px;top:330px;width:560px">{ST_LEAD}</p>
  {phone(feed(c), px, py, pw, spot(*POST_SPOT))}
  <div class="note" style="left:100px;top:600px;width:280px"><p class="tag">{ST_DO}</p><p class="thought">{ST_THINK}</p></div>
  {line_svg([(300, 686), (380, 686), (tx - 8, ty)], (tx - 6, ty))}
  {foot(6)}
</section>"""
    px, py, pw = 462, 120, 300
    tx, ty = point_on_page(px, py, pw, *POST_PT)
    return f"""<section class="pg s-aub op k5o">
  <div class="s-egg k5-low" style="top:640px">
    <div class="note" style="left:60px;top:70px;width:330px"><p class="tag">{ST_DO}</p><p class="thought">{ST_THINK}</p></div>
    <p class="kick" style="position:absolute;left:60px;top:300px">Auf dieser Station</p>
    <ol class="k5-next" style="position:absolute;left:60px;right:60px;top:330px"><li><b>Sehen</b>Was ich bei dir sehen will und was nicht</li><li><b>Beispiel</b>Ein schwacher und ein starker Beitrag</li><li><b>Probier es aus</b>Du arbeitest direkt an deinem Profil</li></ol>
    {foot(6)}
  </div>
  <p class="kick" style="position:absolute;left:60px;top:64px"><span>Station 1 von 9</span><span class="line"></span></p>
  <p class="num" style="position:absolute;left:54px;top:96px;font-size:200px;line-height:1;color:var(--accent)">01</p>
  <h2 style="position:absolute;left:60px;top:330px;width:360px;font-size:48px;line-height:1.02">{ST_TITLE}</h2>
  <p class="lead" style="position:absolute;left:60px;top:450px;width:340px">{ST_LEAD}</p>
  {phone(feed(c), px, py, pw, spot(*POST_SPOT))}
  {line_svg([(300, 734), (tx - 8, ty)], (tx - 6, ty))}
</section>"""


# ---------------------------------------------------------------- Station 1, Wissen
def wissen(cid):
    c = COACHES[cid]
    ja = "".join(f"<li>{x}</li>" for x in JA)
    nein = "".join(f"<li>{x}</li>" for x in NEIN)
    why = "".join(f"<li>{x}</li>" for x in WHY)
    top = f"""<p class="kick"><span>Station 1</span><span class="line"></span><span>Dein Beitrag erreicht mich</span></p>
    <h2 style="font-size:36px;line-height:1.06;margin:14px 0 26px">Was ich sehen will. <i>Und was nicht.</i></h2>"""
    erk = f'<div class="erkb"><p class="tag">Erkenntnis</p><p class="erk">{ERK}</p></div>'
    body = f"""<div class="yn"><div class="ja"><h3>Das will ich sehen</h3><ul>{ja}</ul></div><div class="nein"><h3>Das will ich nicht sehen</h3><ul>{nein}</ul></div></div>
    <p class="kick" style="margin:30px 0 14px"><span>So kann es aussehen</span><span class="line"></span><span class="muted">Beispiel {c['name']}, {c['role']}</span></p>
    <div class="exrow">
      <div class="post"><p class="tag weak">✕ Geht unter</p>{mini_post(c, 'weak')}</div>
      <div class="post"><p class="tag">✦ Hier bleibe ich hängen</p>{mini_post(c, 'strong')}</div>
      <div class="exside"><p class="q" style="margin-bottom:6px">Darum funktioniert der zweite</p><ul class="why">{why}</ul>
        <div class="fact"><p class="num">2x</p><p>So schnell wachsen Accounts mit 3 bis 5 Beiträgen pro Woche im Vergleich zu 1 bis 2.<small>Buffer 2025, 2,1 Millionen Beiträge</small></p></div>
        <div class="fact"><p class="num" style="font-size:40px">DM</p><p>Wird ein Beitrag per DM weitergeschickt, zeigt Instagram ihn eher Menschen, die dir noch nicht folgen.<small>Adam Mosseri, Chef von Instagram, 2025</small></p></div>
      </div>
    </div>"""
    if cid == "k2":
        return f"""<section class="pg s-egg wi w2"><div class="pad" style="bottom:240px">{top}{body}</div>
  <div class="s-bur band"><p class="tag">Erkenntnis</p><p class="erk">{ERK}</p>{foot(7)}</div></section>"""
    if cid == "k5":
        return f"""<section class="pg s-egg wi w5"><div class="s-aub band-top">{top}</div><div class="pad" style="top:200px">{body}{erk}</div>{foot(7)}</section>"""
    extra = '<div class="k4-line on-egg" style="top:0;bottom:0"></div><span class="k4-dot on-egg" style="top:66px"></span>' if cid == "k4" else ""
    return f"""<section class="pg s-egg wi w{cid[1]}">{extra}<div class="pad">{top}{body}{erk}</div>{foot(7)}</section>"""


# ---------------------------------------------------------------- Station 1, Probier es aus
FIELDSTYLE = {"k1": "f-lines", "k2": "f-box", "k3": "f-dots", "k4": "f-tint", "k5": "f-butter"}


def arbeiten(cid):
    rows = "".join(f'<div class="fld" data-field="s1_konto{i}"></div><div class="fld" data-field="s1_oft{i}"></div><div class="fld" data-field="s1_warum{i}"></div>' for i in (1, 2, 3))
    rate = "".join(f'<label><span class="box" data-field="s1_bewertung_{k.lower()}" data-type="check"></span>{k}</label>' for k in ("Steht", "Halb", "Fehlt"))
    body = f"""<p class="kick"><span>Station 1</span><span class="line"></span><span>Probier es aus</span></p>
    <h2 style="font-size:36px;line-height:1.06;margin:14px 0 24px">Jetzt bist du dran. <i>Direkt an deinem Profil.</i></h2>
    <div class="blk"><p class="q">Beobachte dich selbst</p><p class="txt" style="font-size:11.5px;margin:2px 0 10px">Schau dir drei Accounts an, denen du selbst folgst. Wie oft posten sie, und warum bist du ihnen gefolgt?</p>
      <div class="tbl"><span class="th">Account</span><span class="th">Wie oft pro Woche?</span><span class="th">Warum bin ich gefolgt?</span>{rows}</div></div>
    <div class="blk"><p class="q">Wie oft muss ich jemanden sehen, bis ich folge?</p><p class="hint">Meine ehrliche Antwort …</p><div class="fld" data-field="s1_wieoft"></div></div>
    <div class="blk"><p class="q" style="margin-bottom:10px">Drei Einstiege, bei denen man hängen bleibt</p>
      <ol class="hooks"><li><b>Die Frage</b>Du <i>[Situation]</i> und trotzdem <i>[Problem]</i>?</li><li><b>Die klare Meinung</b>Ich finde, <i>[verbreiteter Rat]</i> bringt dir nichts. Und zwar deshalb.</li><li><b>Der Einblick</b>Das hat sich bei meiner Kundin verändert, als sie <i>[eine Sache]</i> gemacht hat.</li></ol>
      <p class="q" style="margin-top:16px">Die erste Zeile meines nächsten Beitrags</p><div class="fld" data-field="s1_einstieg"></div></div>
    <div class="blk"><p class="q">Mein nächster Beitrag soll klarmachen</p><p class="hint">Ich helfe … bei …</p><div class="fld tall" data-field="s1_klar" data-type="multi"></div></div>
    <div class="blk"><p class="q">Mein Call to Action</p><p class="hint">Zum Beispiel „Schreib mir das Wort Story per DM.“</p><div class="fld" data-field="s1_cta"></div></div>
    <div class="blk grow"><p class="q">Platz für Notizen</p><div class="fld" data-field="s1_notizen" data-type="multi"></div></div>
    <div class="rate"><p class="q">So steht Station 1 bei mir heute</p>{rate}</div>"""
    if cid == "k5":
        return f'<section class="pg s-egg ar {FIELDSTYLE[cid]} a5"><div class="s-aub band-top short"></div><div class="pad">{body}</div>{foot(8)}</section>'
    extra = '<div class="k4-line on-egg" style="top:0;bottom:0"></div><span class="k4-dot on-egg" style="top:66px"></span>' if cid == "k4" else ""
    return f'<section class="pg s-egg ar {FIELDSTYLE[cid]} a{cid[1]}">{extra}<div class="pad">{body}</div>{foot(8)}</section>'


NAMES = {"k1": "Editorial", "k2": "Bühne", "k3": "Porträt", "k4": "Roter Faden", "k5": "Zwei Flächen"}

if __name__ == "__main__":
    for cid in COACHES:
        html = head(cid, f"Guide Konzept {cid[1]} · {NAMES[cid]}") + cover(cid) + opener(cid) + wissen(cid) + arbeiten(cid) + "\n</body></html>\n"
        (HERE / f"{cid}.html").write_text(html, encoding="utf-8")
        print("geschrieben", cid)
