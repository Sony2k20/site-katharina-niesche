"""Der ganze Guide im Konzept Rot (Leitfaden aus Runde 3), durchgehend mit Beispiel-Coach Lena.

Cover, Inhalt, Hi ich bin Katharina, So arbeitest du, 9 Stationen mit je Eröffnung, Wissen und Probier es aus,
dann Und dann entscheide ich, Wiedererkennung, Selbstcheck, Nächste Schritte, Überleitung, So arbeiten wir zusammen, Schluss.
Aufruf: python3 build.py  → rot.html. Danach render.py für PDF und Vorschaubilder.
Seite ist 794 x 1123 px (A4 bei 96 dpi), alle Positionen in px. Inhalte der Stationen stehen in stations.py.
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from phone import phone, profile, spot, point_on_page  # noqa: E402
from screens import slide  # noqa: E402
from stations import LENA, STATIONS, HL_WEAK, HL_STRONG, spot_of, highlights, fld, cell, cols, notes  # noqa: E402

W, H = 794, 1123
LX = 44  # Reise-Linie links

LABEL = "Der kostenlose Social-Media-Guide für Coaches"
TITLE = 'Warum ich dir folge <i>und buche.</i>'
SUB = "Dein Instagram aus Sicht deiner Wunschkunden."
SEAL = "Zum Ausfüllen<br>am Laptop<br>oder zum<br>Ausdrucken"

# Inhalt: Nummer, Titel, Satz darunter. Die Seitenzahl kommt aus der echten Seitenfolge (Schlüssel = Anker).
TOC = [("✦", "Hi, ich bin Katharina", "Wer ich bin und warum es diesen Guide gibt", "hi"),
       ("✦", "So arbeitest du mit dem Guide", "Drei Schritte und Lena, dein Beispiel für den ganzen Guide", "how"),
       ("01", "Dein Beitrag erreicht mich", "Wie ich überhaupt auf dich aufmerksam werde", "s1"),
       ("02", "Dein Profilfoto", "Bist du mir sympathisch?", "s2"),
       ("03", "Deine Bio", "Check ich sofort, was du machst?", "s3"),
       ("04", "Dein About-me-Post", "Wer bist du eigentlich?", "s4"),
       ("05", "Dein erstes Talking-Head-Reel", "Ich will dich sehen und hören", "s5"),
       ("06", "Dein Karussell", "Zeig mir, dass du es drauf hast", "s6"),
       ("07", "Deine Stories", "Dein Alltag macht dich nahbar", "s7"),
       ("08", "Dein Angebot", "Was kann ich bei dir buchen?", "s8"),
       ("09", "Dein Link in der Bio", "Mein nächster Schritt ist ein Klick", "s9"),
       ("✦", "Und dann entscheide ich", "Warum ich dir folge und wann ich buche", "end"),
       ("✦", "Und jetzt?", "Dein Selbstcheck, deine nächsten Schritte und wie wir zusammenarbeiten können", "now")]

# Hi, ich bin Katharina
HI_POS = 'Ich bin Business-Mentorin für Coaches, die mit ihrer Personal Brand <i>sichtbar und gebucht werden wollen.</i>'
HI_STORY = [
    "Instagram ist für dich als Coach eine der stärksten Möglichkeiten, die es gibt. Und sie ist kostenlos. Du kannst dich zeigen, dein Thema rüberbringen und aus Followern echte Kunden machen.",
    "Trotzdem ist das Social-Media-Game richtig schwer. Jeden Tag laufen unfassbar viele Beiträge durch den Feed. Mit deinem Angebot allein fällst du da nicht auf. Sondern mit dir, deiner Personality und deiner Geschichte.",
    "Ich hab selbst viel ausprobiert und jede Menge Profile auseinandergenommen. Ich wollte wissen, warum ich jemandem folge. Und warum ich bei manchen sogar buche. Meine Ergebnisse stecken in diesem Guide. Wir schauen mit meinem Blick von außen auf dein Profil, und du kannst direkt nachbessern.",
]

# So arbeitest du
HOW = [("1", "Ich hol dich ab", "Du siehst den Moment aus Sicht deiner Wunschkunden. Was sie sehen und was sie dabei denken.", "dk"),
       ("2", "Ich geb dir Input", "Was ich bei dir sehen will und was nicht. Mit Beispiel und den Zahlen dazu.", "txt"),
       ("3", "Du legst los", "Du arbeitest direkt an deinem Profil. Am Ende checkst du, wo du gerade stehst.", "fld")]

BOOKING = "https://www.katharinaniesche.de/booking-calendar/kostenloser-strategie-infocall"
AV_SPOT = ("circle", 52, 128, 45)


# ---------------------------------------------------------------- Helfer
def head(title):
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:ital,wght@0,300;0,400;0,600;1,300&display=swap">
<link rel="stylesheet" href="../../website/assets/tokens.css">
<link rel="stylesheet" href="../guide.css">
<link rel="stylesheet" href="runde3.css">
</head><body>
"""


def line_svg(points, dot):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    return f'<svg class="lines" viewBox="0 0 {W} {H}" aria-hidden="true"><path d="{d}"/><circle cx="{dot[0]:.1f}" cy="{dot[1]:.1f}" r="3.2"/></svg>'


def foot(n):
    return f'<div class="foot"><span>@katharinaniesche</span><span>{n}</span></div>'


def src(*items):
    return '<p class="src">' + "".join(f"<span><b>{i + 1}</b>{s}</span>" for i, s in enumerate(items)) + "</p>"


def journey(num, label):
    """Linie links über die ganze Seite. Es leuchtet nur der Punkt der Seite, auf der man gerade ist."""
    n = f"<b>{num}</b><span class=\"line\"></span>" if num else ""
    return (f'<div class="jl"></div><span class="jdot" style="left:{LX - 6.5}px;top:58px"></span>'
            f'<p class="kick jlab" style="left:84px;top:57px">{n}<span>{label}</span></p>')


# ---------------------------------------------------------------- 1 Cover (Konzept 1)
def cover(surface, pno=1):
    c = LENA
    px, py, pw = 452, 476, 288
    tx, ty = point_on_page(px, py, pw, 52 - 45, 128)
    return f"""<section class="pg {surface} cov">
  <div style="position:absolute;left:60px;top:64px;width:660px"><p class="kick"><span class="line"></span><span>{LABEL}</span></p>
  <h1 style="margin-top:40px;font-size:88px;line-height:.95">{TITLE}</h1>
  <p style="margin-top:26px;font:400 24px/1.3 var(--serif);color:var(--fg)">{SUB}</p></div>
  {phone(profile(c), px, py, pw, spot(*AV_SPOT))}
  <div class="note" style="left:60px;top:604px;width:250px"><p class="tag">Ich lande auf deinem Profil.</p><p class="thought">Bist du mir sympathisch?</p></div>
  {line_svg([(300, 632), (340, 632), (tx - 6, ty)], (tx - 6, ty))}
  <div class="seal" style="left:64px;top:800px;width:120px;height:120px">{SEAL}</div>
  <div style="position:absolute;left:60px;bottom:60px"><p class="serif" style="font-size:24px">Katharina Niesche</p><p class="txt muted" style="font-size:11px">Business-Mentorin für Coaches · @katharinaniesche</p></div>
</section>"""


# ---------------------------------------------------------------- 2 Inhalt
def toc_page(surface, pno, anchors):
    items = "".join(
        f'<li style="height:53px"><span class="jdot hollow"></span><span class="n">{n}</span><span class="t">{t}<span class="s">{s}</span></span><span class="p">{anchors[k]}</span></li>'
        for n, t, s, k in TOC)
    return f"""<section class="pg {surface} toc-pg"><div class="jl"></div>
  <p class="kick" style="position:absolute;left:84px;top:62px"><span>Inhalt</span><span class="line"></span></p>
  <h1 style="position:absolute;left:84px;top:96px;width:600px;font-size:62px;line-height:1">Deine Reise <i>durch dein Profil.</i></h1>
  <p class="lead" style="position:absolute;left:84px;top:242px;width:600px">Du gehst den Weg, den deine Wunschkunden gehen.<br>Vom ersten Beitrag, der bei ihnen auftaucht, bis zur Buchung.</p>
  <ol class="toc" style="top:326px">{items}</ol>{foot(pno)}</section>"""


# ---------------------------------------------------------------- 3 Hi, ich bin Katharina
def hi_page(pno):
    story = "".join(f"<p>{p}</p>" for p in HI_STORY)
    return f"""<section class="pg s-egg in jleft hi-pg">{journey("✦", "Hi, ich bin Katharina")}
  <div class="pad"><div class="hi-grid">
    <div><h2 style="font-size:66px;line-height:1">Hi, ich bin <i>Katharina.</i></h2>
      <p class="pos">{HI_POS}</p>
      <div class="story one">{story}</div>
      <p class="txt" style="font-size:13.5px;line-height:1.78;margin-top:6px">In diesen Guide habe ich mein Herzblut und mein ganzes Wissen gesteckt. Ich wünsch dir ganz viel Spaß damit. Und dass du dir daraus ein starkes Instagram-Profil baust, das dir Kunden bringt, die wirklich buchen.</p>
      <p class="from">Von Herzen,</p><p class="sign">Deine Katharina</p></div>
    <div><div class="photo"><img src="../../website/img/portrait-kaffee.jpg" alt=""></div>
      <div class="hi-facts"><p class="kick"><span>Instagram in Zahlen</span><span class="line"></span></p>
        <div><span class="num" style="font-size:60px">40 %<sup>1</sup></span><p>der Menschen in Deutschland ab 14 sind jede Woche auf Instagram. Facebook schafft 28 %, TikTok 18 %.</p></div>
        <div><span class="num" style="font-size:40px">3 Mrd.<sup>2</sup></span><p>Menschen nutzen Instagram jeden Monat.</p></div></div></div>
  </div></div>
  {src("ARD/ZDF-Medienstudie 2026", "Meta, September 2025")}{foot(pno)}</section>"""


# ---------------------------------------------------------------- 4 So arbeitest du mit dem Guide
def how_page(opbg, pno):
    how = "".join(f'<li><b><span>{n}</span>{t}</b>{x}</li>' for n, t, x, k in HOW)
    px, py, pw = 422, 0, 228
    return f"""<section class="pg s-egg in jleft" style="--opbg:var(--{opbg})">{journey("✦", "So arbeitest du mit dem Guide")}
  <div class="pad">
    <h2 style="font-size:46px;line-height:1.02;margin-top:30px">So arbeitest du <i>mit dem Guide.</i></h2>
    <p class="lead" style="margin:16px 0 30px;max-width:560px">Wir gehen in 9 Stationen durch dein Profil, genau so, wie deine Wunschkunden es erleben. Und jede Station ist gleich aufgebaut.</p>
    <ol class="how">{how}</ol>
    <div class="time" style="margin:44px 0 40px"><p class="num">1 Stunde</p><p>brauchst du für den ganzen Guide, wenn du richtig tief in dein Profil reingehst. Nimm dir die Zeit und hol alles aus deinem Profil raus.</p></div>
    <div class="lena">
      <p class="kick"><span>Dein Beispiel für den ganzen Guide</span><span class="line"></span></p>
      <h3>Das ist <i>Lena.</i></h3>
      <p class="txt">Lena ist Coach für Frauen in ihrer ersten Führungsrolle. Teamrunden, Delegieren, Mitarbeitergespräche, der ganze neue Alltag als Chefin.</p>
      <p class="txt">Damit du die Unterschiede sofort siehst, gehen wir den ganzen Guide an ihrem Profil entlang. Bei jeder Station siehst du Lena zweimal. Einmal so, dass sie untergeht. Und einmal so, dass du hängen bleibst.</p>
      <p class="txt">Führung ist nicht dein Thema? Macht nichts. Egal, wie du positioniert bist, an Lenas Beispiel erkennst du die Unterschiede ganz klar und kannst sie direkt auf dich übertragen.</p>
      <p class="aside" style="margin-top:14px">Lena gibt es nicht wirklich. Aber vielleicht erkennst du dich in ihr wieder.</p>
      {phone(profile(LENA), px, py, pw)}
    </div>
  </div>{foot(pno)}</section>"""


# ---------------------------------------------------------------- Station: Eröffnung (wie Konzept B)
def num(n):
    return f"{n:02d}"


OP_MODE = "nah"  # gewählt: Lead direkt unter der Überschrift. "mitte" (mittig zwischen Überschrift und Handy) war die Vergleichsvariante
OP_PHONE_TOP = 326


def op_head(title, lead, title_top=112):
    """Überschrift und Lead über dem Handy.
    nah: beide als ein Block, mittig im Raum über dem Handy, Lead mit festem Abstand direkt unter der Überschrift.
    mitte: Überschrift oben fest, Lead mittig im Raum zwischen Überschrift und Handy."""
    h2 = f'<h2 style="text-align:center;font-size:56px;line-height:1.02">{title}</h2>'
    p = f'<p class="lead" style="text-align:center;margin:0 66px 0 66px">{lead}</p>'
    if OP_MODE == "nah":
        return (f'<div class="op-head" style="position:absolute;left:84px;right:60px;top:84px;height:{OP_PHONE_TOP - 84}px;'
                f'display:flex;flex-direction:column;justify-content:center;gap:24px">{h2}{p}</div>')
    return (f'<div class="op-head" style="position:absolute;left:84px;right:60px;top:{title_top}px;height:{OP_PHONE_TOP - title_top}px;'
            f'display:flex;flex-direction:column">{h2}<div style="flex:1;display:flex;align-items:center">{p}</div></div>')


def opener(st, surface, pno):
    px, py, pw = 237, 330, 360
    sx, sy = st.get("target") or spot_of(st["spot"])
    tx, ty = point_on_page(px, py, pw, sx, sy)
    start = (226, min(max(ty, 600), 700)) if "target" not in st else (200, 712)
    return f"""<section class="pg {surface} op jleft">{journey(num(st["n"]), st["short"])}
  {op_head(st["title"], st["lead"], st.get("title_top", 112))}
  {phone(st["screen"](), px, py, pw, spot(*st["spot"]))}
  <div class="note" style="left:70px;top:520px;width:150px"><p class="tag">{st["do"]}</p><p class="thought" style="font-size:19px">{st["think"]}</p><p class="thought" style="font-size:19px;color:var(--fg);margin-top:10px">{st["then"]}</p></div>
  {line_svg([start, (tx - 6, ty)], (tx - 4, ty))}
  {foot(pno)}</section>"""


# ---------------------------------------------------------------- Station: Wissen
def place_notes(notes):
    """Notizen rechts neben dem starken Beispiel, gleichmäßig verteilt, jede mit feiner Linie zu ihrer Stelle."""
    if all(len(n) > 3 for n in notes):
        tops = [n[3] for n in notes]
    else:
        notes = sorted(notes, key=lambda n: n[2][1])  # von oben nach unten, damit sich keine Linien kreuzen
        k = len(notes)
        tops = [470 + i * (300 / (k - 1) if k > 1 else 0) for i in range(k)]
    out, lines = [], []
    for (tag, text, p, *_), top in zip(notes, tops):
        out.append(f'<div class="ann" style="left:566px;top:{top:.0f}px"><p class="tag">{tag}</p><p>{text}</p></div>')
        lines.append(line_svg([(558, top + 7), (p[0] + 5, p[1])], (p[0] + 3, p[1])))
    return "".join(out) + "".join(lines)


def wissen(st, pno):
    ja = "".join(f"<li>{x}</li>" for x in st["ja"])
    nein = "".join(f"<li>{x}</li>" for x in st["nein"])
    ex_html, ex_notes, sx = st["ex"]()
    if st["fact"]:
        n, text = st["fact"]
        bottom = f'<div class="wfact" style="top:826px"><p class="num">{n}</p><p>{text}</p></div>'
    else:  # Station 7: statt einer Zahl die Highlights vorher und nachher
        bottom = (f'<div class="wfact hl" style="top:826px"><p class="tag">Deine Highlights</p>'
                  f'<div class="post">{highlights(HL_WEAK, False, "hw")}</div><div class="post">{highlights(HL_STRONG, True, "hs")}</div></div>')
    return f"""<section class="pg s-egg wi jleft">{journey(num(st["n"]), st["short"])}
  <div class="pad" style="bottom:auto">
    <h2 style="font-size:38px;line-height:1.06;margin:30px 0 26px">Was ich sehen will. <i>Und was nicht.</i></h2>
    <div class="yn"><div class="ja"><h3>Das will ich sehen</h3><ul>{ja}</ul></div><div class="nein"><h3>Das will ich nicht sehen</h3><ul>{nein}</ul></div></div>
  </div>
  <p class="kick" style="position:absolute;left:84px;top:404px"><span>So kann es aussehen</span><span class="line"></span><span class="muted">Lena vorher und nachher</span></p>
  <p class="tag" style="position:absolute;left:84px;top:442px;color:var(--muted)">✕ Geht unter</p>
  <p class="tag" style="position:absolute;left:{sx}px;top:442px">✦ Hier bleibe ich hängen</p>
  {ex_html}{place_notes(ex_notes)}
  {bottom}
  <div class="erk-abs"><p class="tag">Erkenntnis</p><p class="erk">{st["erk"]}</p></div>
  {src(*st["src"]) if st["src"] else ""}{foot(pno)}</section>"""


# ---------------------------------------------------------------- Station: Probier es aus
def arbeiten(st, pno):
    body = (f'<h2 style="font-size:36px;line-height:1.06;margin:30px 0 22px">Jetzt bist du dran. <i>Direkt an deinem Profil.</i></h2>' + st["ar"]())
    return f'<section class="pg s-egg ar f-butter jleft">{journey(num(st["n"]), st["short"] + " · Probier es aus")}<div class="pad">{body}</div>{foot(pno)}</section>'


# ---------------------------------------------------------------- Und dann entscheide ich
def decide(surface, pno):
    px, py, pw = 237, 330, 360
    sp = ("rect", 10, 255, 128, 30, 9)
    tx, ty = point_on_page(px, py, pw, *spot_of(sp))
    return f"""<section class="pg {surface} op jleft">{journey("✦", "Und dann entscheide ich")}
  {op_head("Und dann <i>entscheide ich.</i>", "Ich bin einmal durch dein ganzes Profil gegangen. Wenn alles passt, folge ich dir. Gebucht wird meistens erst später.")}
  {phone(profile(LENA), px, py, pw, spot(*sp))}
  <div class="note" style="left:70px;top:520px;width:150px"><p class="tag">Ich bin am Ende deines Profils.</p><p class="thought" style="font-size:19px">Ich folge dir. Und irgendwann buche ich.</p><p class="thought" style="font-size:19px;color:var(--fg);margin-top:10px">Wenn du mir im Kopf bleibst.</p></div>
  {line_svg([(226, 600), (tx - 6, ty)], (tx - 4, ty))}
  {foot(pno)}</section>"""


def format_page(pno):
    covers = "".join(f'<div class="post">{slide(["Führung in 60 Sekunden"], f"fm{i}", "aub", 24, face_sc=1.25, pill_text=f"Folge {n} · {t}", top=46, chars=16)}</div>'
                     for i, (n, t) in enumerate([(12, "Delegieren"), (13, "Feedback"), (14, "Nein sagen")]))
    return f"""<section class="pg s-egg ar f-butter jleft fm">{journey("✦", "Und dann entscheide ich")}<div class="pad">
    <h2 style="font-size:40px;line-height:1.04;margin:30px 0 18px">Damit ich dich <i>wiedererkenne.</i></h2>
    <div class="fm-top"><div><p class="lead">Zwischen Folgen und Buchen liegt oft eine ganze Weile. In der Zeit sehe ich deinen Content. Nicht jeden Beitrag, aber immer wieder.</p>
      <p class="lead" style="margin-top:10px">Was mich am Ende zum Buchen bringt, ist keine Nachricht mit Kaufdruck. Sondern ein Profil, das mir immer wieder zeigt, bei der bin ich richtig.</p></div>
      <div class="time" style="border-bottom:0"><p class="num">3 bis 4<br>Monate</p><p>schauen deine Wunschkunden oft deinen Content, bevor sie buchen. Das erlebe ich bei mir und bei meinen Kunden immer wieder.</p></div></div>
    <p class="kick" style="margin:18px 0 12px"><span>Ein festes Format</span><span class="line"></span><span class="muted">Lena, jeden Dienstag</span></p>
    <div class="fm-row">{covers}<p class="txt">Gleicher Titel, gleiches Design, gleicher erster Satz. Ich erkenne Lena, bevor ich ihren Namen lese.</p></div>
    {cols(cell("Mein festes Format", "e_format", "Zum Beispiel jeden Dienstag ein Reel mit einer Meinung", "tall"), cell("Woran erkennt man es wieder?", "e_erkennen", "Titel, Design, Ablauf oder ein Satz, der immer gleich beginnt", "tall"), gap=26)}
    {notes("e").replace("s" + "e_notizen", "e_notizen")}
    <div class="erkb" style="margin-top:0"><p class="tag">Erkenntnis</p><p class="erk">Sichtbar wirst du nicht durch den einen perfekten Beitrag. <i>Sondern durch Beiträge, die ich immer wieder als deine erkenne.</i></p></div>
  </div>{foot(pno)}</section>"""


# ---------------------------------------------------------------- Und jetzt?
CHECK = ["Ich poste regelmäßig, und mein Beitrag macht klar, was ich mache.",
         "Mein Profilfoto zeigt mein Gesicht nah, mit Blick in die Kamera.",
         "Meine Bio zeigt klar, wem ich wobei helfe, und hat einen Link.",
         "Mein fixierter About-me-Post erzählt meine Geschichte mit Schmerzpunkt und Mission.",
         "Ich habe Talking-Head-Reels, in denen man meine Persönlichkeit spürt.",
         "Meine Karussells sind kurz, zeigen meine Perspektive und klingen nach mir.",
         "In meinen Stories sieht man meinen Alltag, und ich spreche mit meiner Community.",
         "Auf meiner Website oder in einem Angebotspost sieht man, wie man mit mir arbeitet.",
         "Mein Link führt zu meinem Angebot und zu meinen anderen Kanälen."]
RESULT = [("0 bis 3", "Hier steckt richtig viel Potenzial. Meistens fehlt noch Klarheit bei Wunschkunden, Positionierung oder deiner Geschichte. Fang dort an, dann wird alles andere leichter."),
          ("4 bis 6", "Du bist auf einem guten Weg. Einzelne Teile stehen schon. Jetzt geht es darum, dass alles zusammen ein stimmiges Bild ergibt."),
          ("7 bis 9", "Stark. Dein Profil trägt. Jetzt lohnt sich der Feinschliff bei Angebot und Verkauf, damit aus Followern Kunden werden.")]


def selfcheck(pno):
    rows = "".join(f'<li><span class="n">{num(i + 1)}</span><span class="t">{x}</span><span class="cbox" data-field="check_{i + 1}" data-type="check"></span></li>' for i, x in enumerate(CHECK))
    res = "".join(f'<div><p class="num">{a}</p><p class="tag">Haken</p><p>{b}</p></div>' for a, b in RESULT)
    return f"""<section class="pg s-egg f-butter jleft sc">{journey("✦", "Und jetzt?")}<div class="pad">
    <h2 style="font-size:44px;line-height:1.04;margin:30px 0 14px">Dein <i>Selbstcheck.</i></h2>
    <p class="lead" style="max-width:600px">Geh noch einmal alle 9 Stationen durch. Setz nur dort einen Haken, wo es heute wirklich schon steht. Halb zählt noch nicht.</p>
    <ol class="sclist">{rows}</ol>
    <div class="total"><p class="q">Meine Haken heute</p>{fld("check_summe")}<p class="q">von 9</p></div>
    <p class="kick" style="margin:26px 0 14px"><span>Deine Auswertung</span><span class="line"></span></p>
    <div class="res">{res}</div>
    <p class="aside">Wenn du bei Bio, Geschichte oder Wunschkunden hängst, ist das ganz normal. Genau dort setze ich im 1:1 Mentoring an.</p>
  </div>{foot(pno)}</section>"""


def next_steps(pno):
    steps = "".join(f'<div class="ns"><span class="big">{i}</span><div>{cell("Was genau?", f"next{i}_was", None, "tall")}{cell("Bis wann?", f"next{i}_wann")}</div></div>' for i in (1, 2, 3))
    return f"""<section class="pg s-egg ar f-butter jleft">{journey("✦", "Und jetzt?")}<div class="pad">
    <h2 style="font-size:44px;line-height:1.04;margin:30px 0 14px">Deine nächsten <i>drei Schritte.</i></h2>
    <p class="lead" style="max-width:600px;margin-bottom:26px">Was nimmst du aus diesem Guide mit? Schreib auf, was du als Erstes an deinem Profil änderst. Mit Datum, sonst bleibt es ein Vorsatz.</p>
    {steps}
    <div class="blk grow" style="margin-top:8px"><p class="q">Was ich über meine Wunschkunden gelernt habe</p>{fld("next_gelernt", "grow")}</div>
  </div>{foot(pno)}</section>"""


HARD = ["dich klar und spezifisch zu positionieren,", "deine Wunschkunden konkret in ihrer Situation abzuholen,",
        "deine eigene Geschichte einzubauen", "oder dein Angebot so zu zeigen, dass man es buchen will."]


def bridge(pno):
    """Überleitung: den Guide abschließen, nach Feedback fragen und zur Zusammenarbeit führen."""
    hard = "".join(f"<li>{x}</li>" for x in HARD)
    return f"""<section class="pg s-egg ar f-butter jleft br-pg">{journey("✦", "Und jetzt?")}<div class="pad">
    <h2 style="font-size:44px;line-height:1.04;margin:30px 0 16px">Du kannst richtig <i>stolz auf dich sein.</i></h2>
    <p class="lead">Du hast dir die Zeit genommen, dich bewusst hinzusetzen und jede Station durchzugehen. Wir sind einmal durch dein komplettes Profil gegangen, mit den Augen deiner Wunschkunden. Und du hast für dich gesehen, wo gerade dein größter Hebel liegt.</p>
    <p class="kick" style="margin:26px 0 12px"><span>Erzähl mir davon</span><span class="line"></span></p>
    <p class="txt" style="margin-bottom:16px">Ich freu mich unfassbar, wenn du mir erzählst, was der Guide bei dir verändert hat. Schreib es hier auf und schick es mir per DM an <b>@katharinaniesche</b>.</p>
    {cols(cell("Mein größter Hebel war", "fb_hebel", None, "xtall"), cell("Am schwersten fiel mir", "fb_schwer", None, "xtall"), gap=26)}
    <div class="br-turn">
      <h3>Und wenn es dir an vielen Stellen <i>schwergefallen ist?</i></h3>
      <p class="txt">Dann kann das ganz verschiedene Gründe haben. Vielleicht fällt es dir noch schwer,</p>
      <ul class="br-list">{hard}</ul>
      <p class="txt">Dann geht es dir wie vielen anderen. Und genau da setze ich an. Mit Coaches wie dir baue ich ihr Business so auf, dass sie sichtbar werden und gebucht werden.</p>
      <p class="br-next">Wie genau ich das mache, zeig ich dir jetzt.<span>↓</span></p>
    </div>
  </div>{foot(pno)}</section>"""


FLOORS = [("Basis", "Fundament", "Wer bin ich?"), ("01", "Empfang", "Wen empfange ich?"), ("02", "Wohnzimmer", "Was biete ich an?"),
          ("03", "Salon", "Wie verkaufe ich?"), ("04", "Balkon", "Wo zeige ich mich?"), ("Krone", "Dach", "Wofür stehe ich?")]


def together(surface, pno):
    villa = (HERE.parent / "villa.svg").read_text()
    floors = "".join(f'<li><span class="tg">{a}</span><b>{b}</b><span>{c}</span></li>' for a, b, c in reversed(FLOORS))
    return f"""<section class="pg {surface} jleft tg-pg">{journey("✦", "Und jetzt?")}<div class="pad">
    <h2 style="font-size:46px;line-height:1.02;margin:30px 0 16px">So arbeiten wir <i>zusammen.</i></h2>
    <p class="lead" style="max-width:600px">In meinem 1:1 Mentoring Business is Calling bauen wir dein Business als Personal Brand. Von innen nach außen, Stockwerk für Stockwerk, wie eine Villa. Ich nenne sie deine Brand-Villa.</p>
    <div class="villa-row">{villa}<ol class="floors">{floors}</ol></div>
    <div class="ways">
      <div><p class="tag">Für dich, wenn du gerade mit deinem Coaching-Business startest und es als Personal Brand aufbauen willst</p><h3>Neubau</h3><p class="num">6 Monate, 12 Sessions</p><p class="txt">Wir fangen ganz vorne an und bauen jedes Stockwerk deiner Brand-Villa. Von deiner Geschichte bis zu deinem ersten Angebot mit Preis.</p></div>
      <div><p class="tag">Für dich, wenn dein Business schon steht und dein nächstes Ziel zahlende Kunden sind</p><h3>Umbau</h3><p class="num">4 Monate, 8 Sessions</p><p class="txt">Wir nehmen, was du schon aufgebaut hast, und bauen genau da um, wo es am meisten bringt.</p></div>
    </div>
    <div class="call"><p class="txt">Welcher Weg zu dir passt, klären wir im Strategie-Infocall. Kostenlos, 45 Minuten, 1:1 per Zoom.</p><a class="btn" href="{BOOKING}">Strategie-Infocall buchen</a></div>
  </div>{foot(pno)}</section>"""


def last_page(pno):
    return f"""<section class="pg s-but jleft last">{journey("✦", "Und jetzt?")}<div class="pad">
    <div class="last-grid"><div>
      <h2 style="font-size:58px;line-height:1">Wir haben nur <i>dieses eine Leben.</i></h2>
      <p class="pos">Nutze es für deine Passion.</p>
      <p class="txt">Meine Mission ist es, so vielen Frauen wie möglich zu helfen, mit ihrer Passion sichtbar zu werden, Kunden zu gewinnen und finanziell unabhängig zu sein.</p>
      <p class="txt">Wenn du beim Durchgehen gemerkt hast, dass du an manchen Stellen unsicher bist, lass uns sprechen. Im Strategie-Infocall schauen wir gemeinsam auf deine aktuelle Situation und auf dein Ziel, wo du mit deinem Business hinwillst. Daraus klären wir deine konkreten nächsten Schritte.</p>
      <a class="btn big" href="{BOOKING}">Strategie-Infocall buchen<span>Kostenlos · 45 Minuten · 1:1 per Zoom</span></a>
      <p class="from">Von Herzen,</p><p class="sign">Deine Katharina</p>
    </div><div class="photo"><img src="../../website/img/portrait-garten.jpg" alt=""></div></div>
    <p class="sm">@katharinaniesche · katharinaniesche.de</p>
  </div>{foot(pno)}</section>"""


# ---------------------------------------------------------------- Ganzer Guide
SETUP = dict(name="Rot", start="s-bur", op1="s-aub", op2="s-bur", opbg="aubergine")


def build():
    s = SETUP
    seq = [("cover", lambda p: cover(s["start"], p)), ("toc", None), ("hi", hi_page), ("how", lambda p: how_page(s["opbg"], p))]
    for st in STATIONS:
        surf = s["op1"] if st["n"] % 2 else s["op2"]  # 01 Aubergine, 02 Burgundy, 03 Aubergine …
        seq += [(f"s{st['n']}", lambda p, st=st, surf=surf: opener(st, surf, p)), (None, lambda p, st=st: wissen(st, p)), (None, lambda p, st=st: arbeiten(st, p))]
    seq += [("end", lambda p: decide(s["op2"], p)), (None, format_page), ("now", selfcheck), (None, next_steps), (None, bridge),
            (None, lambda p: together(s["op1"], p)), (None, last_page)]
    anchors = {k: i + 1 for i, (k, _f) in enumerate(seq) if k}
    pages = [toc_page(s["start"], i + 1, anchors) if k == "toc" else f(i + 1) for i, (k, f) in enumerate(seq)]
    return head("Warum ich dir folge und buche · Der kostenlose Social-Media-Guide für Coaches") + "\n".join(pages) + "\n</body></html>\n", len(pages)


if __name__ == "__main__":
    # python3 build.py          → rot.html (Lead nah an der Überschrift)
    # python3 build.py mitte    → rot-mitte.html (Lead mittig), nur falls man den Vergleich noch einmal braucht
    if len(sys.argv) > 1 and sys.argv[1] == "mitte":
        OP_MODE = "mitte"
    out = "rot.html" if OP_MODE == "nah" else "rot-mitte.html"
    html, n = build()
    (HERE / out).write_text(html, encoding="utf-8")
    print("geschrieben", out + ",", n, "Seiten")
