#!/usr/bin/env python3
"""Erzeugt die drei Varianten der Runde 6 (Gespräch, Reise, Spiegel).
1-bewegung ist der Stand aus Runde 5 und bleibt als Vergleich unverändert. Der Generator von Runde 5 liegt in archiv-runde-5.

Aufruf aus design/konzepte:  python3 shared/build.py
Inhalt und Reihenfolge sind in allen drei Varianten gleich. Sie unterscheiden sich nur darin,
wie Selbstcheck und Wege-Spalten aussehen. Die Logik des Selbstchecks steht in shared/selbstcheck.js.
Mit „Entwurf“ markierte Texte sind noch nicht von Katharina freigegeben.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from bausteine import *  # noqa: F401,F403

OUT = pathlib.Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------ Texte (in Runde 6 abgestimmt)
ERKENNEN_H = 'Coaching ist deine Berufung. <i>Jetzt soll es auch dein Beruf werden.</i>'
ERKENNEN = [
    "Du hast deine Ausbildung gemacht und brennst dafür, Menschen weiterzubringen.",
    "Du willst davon leben können und irgendwann raus aus dem Job, der dich gerade noch absichert.",
    "Du bist bereit, sichtbar zu werden und in dein Business zu investieren.",
    "Und trotzdem fühlen sich Pitch, Positionierung und Content gerade noch zu groß oder zu unklar an.",
]
GARANTIE = ('Garantien gibt es nicht. Aber Gewissheit: <i>Wer nicht anfängt, kommt nie an.</i> '
            'Wer dranbleibt, sichtbar wird und die Extrameile geht, hat einen klaren Weg vor sich. Er beginnt da, wo du gerade stehst.')

CHECK_H = 'Sieben Fragen. <i>Zwei Minuten. Ein klares Bild.</i>'
CHECK_P = 'Ehrlich beantwortet, weißt du danach, wo du stehst, was dich gerade bremst und welcher Weg zu dir passt.'

COLS = [
    dict(num="I", tag="Free Guide · kostenlos", cls="egg",
         h='Wenn du schon coachst und wissen willst, <i>woran es hakt.</i>',
         who=["du dir etwas aufgebaut hast und es vertiefen willst,",
              "du nicht weißt, ob es an Zielgruppe, Positionierung oder Sichtbarkeit liegt,",
              "du erst mal selbst ran willst, mit einer klaren Vorlage."],
         after="Ich schlüpfe in die Rolle deiner Wunschkundin und nehme dein Instagram von A bis Z auseinander: Bio, Fotos, Storytelling, Angebot und Content. Am Ende entscheide ich, ob ich dir folge. Und ob ich bei dir buchen würde.",
         btn="Guide holen"),
    dict(num="II", tag="Business is Calling · Umbau · 4 Monate", cls="but",
         h='Wenn du sichtbar bist, <i>aber nicht gebucht wirst.</i>',
         who=["du seit einer Weile postest, aber Views und Anfragen ausbleiben,",
              "du dich fragst, ob dein Angebot wirklich zu dir passt,",
              "du klar auftreten willst und dafür Begleitung möchtest."],
         after="Danach bist du klar positioniert, und dein Auftritt verkauft.",
         btn="Zum Umbau"),
    dict(num="III", tag="Business is Calling · Neubau · 6 Monate", cls="aub",
         h='Wenn aus deiner Leidenschaft <i>ein Business werden soll.</i>',
         who=["du Bücher gelesen, Weiterbildungen gemacht und vielleicht selbst einen Coach hattest,",
              "Coaching dir selbst geholfen hat und du genau das weitergeben willst,",
              "dir aber noch Zielgruppe, Angebot, Pitch und Sichtbarkeit fehlen."],
         after="Danach steht dein Business, gebaut auf deiner eigenen Geschichte.",
         btn="Zum Neubau"),
]
CALL_H = 'Du willst nicht allein herausfinden, <i>wo du stehst?</i>'
CALL_P = 'Im Strategie-Infocall schauen wir gemeinsam drauf: wo du stehst, wo du hin willst und was dich gerade abhält. Und du merkst, ob wir miteinander können.'

ABOUT6_H = 'Ich habe fast jeden Fehler gemacht. <i>Deshalb weiß ich, was bucht.</i>'  # Entwurf
ABOUT6 = [
    "Vor drei Jahren habe ich mein erstes Coaching-Business aufgebaut. Mit fast jedem Fehler, den man machen kann. Ich habe getestet, verworfen, neu gebaut und dabei gelernt, was wirklich bucht: eine glasklare Positionierung, eine Zielgruppe so spezifisch wie möglich und Verkaufsgespräche, die sich nicht nach Verkauf anfühlen.",
    "Verkaufen kenne ich aus vielen Jahren Vertrieb und Mitarbeiterführung in der Bank. Einmal verkaufst du ein Angebot. Einmal ein Ziel, für das ein ganzes Team losläuft.",
]
ABOUT6_Q = "Auch mein eigenes Business habe ich komplett umgebaut. Heute weiß ich glasklar, für wen ich da bin. Und ich lerne weiter, weil Businessaufbau für mich eine kleine Obsession ist. Das Ergebnis siehst du hier. Spüren wirst du es spätestens, wenn wir zusammenarbeiten."

ANDERS_TEXT = ("Die meisten Coaches lernen weiter, statt gebucht zu werden. Ich glaube nicht an noch mehr Wissen. "
               "Ich glaube daran, dass deine Story längst deine Positionierung ist. Deshalb bauen wir dein Business "
               "von innen nach außen. Wie ein Haus. Ob Neubau oder Umbau.")
SPIEGEL_H = 'Klar in der Struktur. <i>Ehrlich im Feedback.</i>'
SPIEGEL_INTRO = 'Was Kundinnen mir über die Zusammenarbeit immer wieder zurückmelden:'
SPIEGEL = [
    ("Ein klarer Leitfaden", "Ich arbeite strukturiert und gut organisiert. Du weißt jederzeit, wo wir stehen und was als Nächstes kommt."),
    ("Feedback, das weiterbringt", "Ausführlich, wertschätzend und ehrlich. Ich rede nichts schön, sondern zeige dir genau, wo noch Potenzial steckt."),
    ("Die richtigen Fragen", "Ich hinterfrage viel. Mit meinen Fragen wirst du klarer in Zielgruppe, Positionierung und in dem, was du postest."),
    ("Ein hoher Anspruch", "Manche nennen es einen Hauch Perfektionismus. Für dein Business heißt das: Wir geben uns nicht mit „ganz okay“ zufrieden."),
]

# ------------------------------------------------------------------ Abschnitte
H1_LINES = '<h1 class="h-hero"><span class="ln"><span>Niemand bucht ein</span></span><span class="ln"><span>Coaching-Angebot.</span></span><span class="ln"><span><i>Sie buchen dich.</i></span></span></h1>'

def marquee():
    return ('<div class="marquee s s-bur" id="laufband" aria-label="Deine Story, deine Haltung, dein Vibe, deine Personal Brand">\n'
            '  <div class="marquee-track" aria-hidden="true">' + "".join(f"<span>{w}</span>" for w in WORDS * 4) + '</div>\n'
            '  <button class="marquee-btn" type="button" data-marquee-toggle aria-controls="laufband" aria-pressed="false">Pause</button>\n</div>\n')

def erkennen():
    items = "".join(f"<li>{t}</li>" for t in ERKENNEN)
    return f"""<section class="section full s s-egg" id="wo">
  <div class="wrap">
    <div class="split split-5-6">
      <div class="stack reveal">{kicker('01', 'Kennst du das?')}<h2 class="h2">{ERKENNEN_H}</h2></div>
      <ul class="pain" data-stagger>{items}</ul>
    </div>
    <div class="guarantee reveal"><p>{GARANTIE}</p><a class="link" href="#check">Zum Selbstcheck</a></div>
  </div>
</section>
"""

def selbstcheck(variant):
    return f"""<section class="section full s s-aub" id="check">
  <div class="wrap">
    <div class="stack reveal" style="margin-bottom:48px;max-width:860px">{kicker('02', 'Selbstcheck')}<h2 class="h2">{CHECK_H}</h2><p class="lead">{CHECK_P}</p></div>
    <div class="sc reveal" data-selbstcheck data-variant="{variant}"><noscript><p>Der Selbstcheck braucht JavaScript. Die drei Wege findest du direkt darunter.</p></noscript></div>
  </div>
</section>
"""

def wege(style):
    cols = ""
    for i, c in enumerate(COLS):
        who = "".join(f"<li>{t}</li>" for t in c["who"])
        surface = "" if style == "b" else f" s s-{c['cls']}"
        cols += f"""<article class="col c-{c['cls']}{surface}" data-way="{i}" tabindex="-1">
      <span class="num" aria-hidden="true">{c['num']}</span><span class="tag">{c['tag']}</span><h3>{c['h']}</h3>
      <div class="more"><div><p class="who">Du erkennst dich, wenn</p><ul>{who}</ul><p class="after">{c['after']}</p><a class="btn" href="#">{c['btn']}</a></div></div>
    </article>
    """
    return f"""<section class="s s-bur" id="wege">
  <div class="wrap section" style="padding-bottom:56px">
    <div class="stack reveal">{kicker('03', 'Dein Weg')}<h2 class="h2" style="max-width:20ch">Drei Wege. <i>Einer passt zu dir.</i></h2></div>
  </div>
  <div class="cols cols-{style}">
    {cols}</div>
  <div class="wrap">
    <div class="callline reveal">
      <div><h3>{CALL_H}</h3><p>{CALL_P}</p><span class="tag">Kostenlos · 45 Minuten · per Zoom</span></div>
      <a class="btn" href="#">Strategie-Infocall buchen</a>
    </div>
  </div>
</section>
"""

def anders(no="04"):
    return f"""<section class="section full s s-aub" id="anders">
  <div class="wrap">
    <div class="split split-6-5 reveal"><div class="stack">{kicker(no, 'Das mache ich anders')}<h2 class="h2">{H_VILLA}</h2></div><p class="lead">{ANDERS_TEXT}</p></div>
    <div class="plan" data-watch><div class="plan-line" aria-hidden="true"></div>
      <ol aria-label="Dein Weg durch die Brand-Villa, Schritt für Schritt">""" + "".join(f'<li style="--i:{i}"><span class="tag">{a}</span><strong>{b}</strong><em>{c}</em></li>' for i, (a, b, c) in enumerate(FLOORS)) + """</ol>
    </div>
  </div>
</section>
"""

def results_full(no="05"):
    return results("s-egg", no).replace('<section class="section s s-egg">', '<section class="section full s s-egg" id="ende">', 1)

def about(no="06"):
    ps = "".join(f'<p class="lead">{p}</p>' for p in ABOUT6)
    return f"""<section class="section full s s-aub" id="ich">
  <div class="wrap about">
    <div class="stack reveal" style="gap:28px">
      {kicker(no, 'Über mich')}
      <p class="big">{ABOUT6_H.replace('<i>', '<i class="accent">')}</p>
      <div class="copy">{ps}</div>
      <p class="accent" style="font:var(--hw) clamp(20px,1.8vw,24px)/1.42 var(--serif)">{ABOUT6_Q}</p>
      <a class="link" href="#">Meine ganze Story</a>
    </div>
    <div class="pic reveal">{KAFFEE}</div>
  </div>
</section>
"""

def spiegel(no="07"):
    items = "".join(f'<li><span aria-hidden="true">{i+1}</span><strong>{t}</strong><p>{p}</p></li>' for i, (t, p) in enumerate(SPIEGEL))
    return f"""<section class="section full s s-egg" id="spiegel">
  <div class="wrap split split-4-7">
    <div class="stack reveal" style="gap:26px">{kicker(no, 'Zusammenarbeit')}<h2 class="h2">{SPIEGEL_H}</h2><p class="lead">{SPIEGEL_INTRO}</p></div>
    <ol class="mirror" data-stagger>{items}</ol>
  </div>
</section>
"""

def build(folder, title, variant, cols_style, note):
    hero_html = hero(h1=H1_LINES).replace('href="#wo">Wo stehst du?', 'href="#check">Zum Selbstcheck', 1)
    body = (hero_html + marquee() + erkennen() + selbstcheck(variant) + wege(cols_style) + anders() + results_full()
            + about() + spiegel() + events("bur", "08") + podcast("s-aub", "09") + closing())
    style = f"  /* {note} */"
    tail = '\n<script src="../shared/selbstcheck.js" defer></script>'
    page(OUT, folder, title, "E", style, body, body_class="no-italic", tail=tail)


# Runde 6 (Gespräch, Reise, Spiegel) liegt in archiv-runde-6; 2-spiegel ist der Stand von Runde 6 zum Vergleich.


# ================================================================== Runde 7 · Spiegel 2
RESULTS_H = 'Ein Business, das gebucht wird. <i>Und der Skill, mit dem du weiter wächst.</i>'
CALL2_H = 'Du willst eine persönliche Analyse, <i>wo du gerade stehst?</i>'
CALL2_P = '45 Minuten, 1:1 mit mir, kostenlos per Zoom. Wir schauen gemeinsam drauf: wo du stehst, wo du hin willst und was dich gerade abhält. Und du merkst, ob unser Vibe matcht.'
SPIEGEL2 = [SPIEGEL[0],
    ("Feedback, das weiterbringt", "Ausführlich, wertschätzend und ehrlich. Ich rede nichts schön, sondern zeige dir genau, was schon funktioniert und was du ändern musst, damit du gebucht wirst."),
    SPIEGEL[2], SPIEGEL[3]]

def erkennen2():
    items = "".join(f"<li>{t}</li>" for t in ERKENNEN)
    return f"""<section class="section full s s-egg" id="wo">
  <div class="wrap split split-5-6">
    <div class="stack reveal">{kicker('01', 'Kennst du das?')}<h2 class="h2">{ERKENNEN_H}</h2></div>
    <ul class="pain pain-sans" data-stagger>{items}</ul>
  </div>
</section>
"""

def selbstcheck2():
    return f"""<section class="section full s s-aub" id="check">
  <div class="wrap">
    <div class="stack reveal" style="margin-bottom:48px;max-width:860px">{kicker('02', 'Selbstcheck')}<h2 class="h2">{CHECK_H}</h2><p class="lead">{CHECK_P}</p></div>
    <div class="sc sc2 reveal" data-selbstcheck2><noscript><p>Der Selbstcheck braucht JavaScript. Die drei Wege findest du direkt darunter.</p></noscript></div>
  </div>
</section>
"""

def wege2():
    cards = ""
    for i, (c, surface) in enumerate(zip(COLS, ("s-egg", "s-but", "s-aub"))):
        who = "".join(f"<li>{t}</li>" for t in c["who"])
        cards += f"""<article class="card2 s {surface}" data-way="{i}" tabindex="-1">
        <span class="rec">✦ Deine Empfehlung</span>
        <span class="num" aria-hidden="true">{c['num']}.</span><span class="tag">{c['tag']}</span><h3>{c['h']}</h3>
        <div class="fold pts"><div><p class="who">Du erkennst dich, wenn</p><ul>{who}</ul></div></div>
        <div class="fold full"><div><p class="after">{c['after']}</p><a class="btn" href="#">{c['btn']}</a></div></div>
      </article>
      """
    return f"""<section class="section full s s-bur" id="wege">
  <div class="wrap">
    <div class="stack reveal" style="margin-bottom:48px">{kicker('03', 'Dein Weg')}<h2 class="h2" style="max-width:20ch">Drei Wege. <i>Einer passt zu dir.</i></h2></div>
    <div class="wege2">
      {cards}</div>
    <div class="call2 reveal">
      <div><h3>{CALL2_H}</h3><p>{CALL2_P}</p></div>
      <a class="btn" href="#">Strategie-Infocall buchen</a>
    </div>
  </div>
</section>
"""

def results2(no="05"):
    return results_full(no).replace('Kein gutes Gefühl. <i>Ein Business, das gebucht wird.</i>', RESULTS_H, 1)

def spiegel2(no="07"):
    items = "".join(f'<li><span aria-hidden="true">{i+1}</span><strong>{t}</strong><p>{p}</p></li>' for i, (t, p) in enumerate(SPIEGEL2))
    return spiegel(no).split('<ol class="mirror"')[0] + f'<ol class="mirror" data-stagger>{items}</ol>\n  </div>\n</section>\n'

def closing2():
    return f"""<section class="section s s-but">
  <div class="wrap closing reveal">
    <h2>Aus „irgendwann kann ich davon leben“ <i>wird ein Datum.</i></h2>
    <p class="promise">{GARANTIE.replace('<i>', '').replace('</i>', '')}</p>
    <a class="btn" href="#">Strategie-Infocall buchen</a>
  </div>
</section>
"""

# ------------------------------------------------------------------ Runde 7b: Durchsicht Aufbau und Aussagen (02.12.2026)
HERO_LEAD_OLD = 'Für Coaches, die noch nicht vom Coaching leben können. Egal ob du gerade erst startest oder längst sichtbar bist und trotzdem nicht gebucht wirst.'
HERO_LEAD = 'Für Coaches, die ihr Business neben dem 9-to-5 aufbauen. Damit du gebucht statt verglichen wirst und aus „irgendwann kündige ich“ ein Datum wird.'
H1_7 = H1_LINES.replace('<i>Sie buchen dich.</i>', '<i>Gebucht wirst du.</i>')
CHECK_H = 'Acht Fragen. <i>Drei Minuten. Ein klares Bild.</i>'
ERKENNEN = [
    "Du hast deine Ausbildung gemacht und brennst dafür, Menschen weiterzubringen.",
    "Du willst davon leben können und irgendwann raus aus dem Job, der dich gerade noch absichert.",
    "Nach Feierabend sitzt du noch an Posts und fragst dich, ob sich das je auszahlt.",
    "Du bist bereit, sichtbar zu werden und in dein Business zu investieren.",
    "Und trotzdem fühlen sich Pitch, Positionierung und Content gerade noch zu groß oder zu unklar an.",
]
COLS[0]["after"] = "Ich schlüpfe in die Rolle deiner Wunschkundin und nehme dein Instagram von A bis Z auseinander, von der Bio bis zum Content. Am Ende entscheide ich: Würde ich dir folgen? Und würde ich bei dir buchen?"
COLS[0]["h"] = 'Wenn du erst mal selbst checken willst, <i>woran es hakt.</i>'
COLS[1]["h"] = 'Wenn du mit deinem Coaching schon sichtbar bist, <i>aber noch nicht gebucht wirst.</i>'
COLS[1]["after"] = "Danach weißt du genau, wen du ansprichst, dein Angebot passt zu dir, und deine Posts bringen Anfragen statt nur Likes."
WEGE_INTRO = 'Umbau und Neubau sind die zwei Varianten von <b>Business is Calling</b>, meinem 1:1-Mentoring. Den Free Guide kannst du sofort und kostenlos nutzen.'
ANDERS_TEXT = ("Die meisten Coaches lernen weiter, statt gebucht zu werden. Ich glaube nicht an noch mehr Wissen. "
               "Du hast selbst erlebt, wobei du heute anderen hilfst. Genau diese Geschichte macht dich unverwechselbar, "
               "und genau damit positionieren wir dich. Deshalb fangen wir nicht bei Instagram an, sondern bei dir. "
               "Wir bauen dein Business von innen nach außen. Wie ein Haus. Ob Neubau oder Umbau.")
RESULT6_OLD = "Du hast eine Sichtbarkeitsstrategie, die die Richtigen zu dir bringt."
RESULT6 = "Du weißt, wo und wie du dich zeigst, damit genau die Richtigen zu dir finden."
# Entwurf: Startjahr 2023 aus „vor drei Jahren“ abgeleitet, von Katharina zu bestätigen
ABOUT6 = [
    "Ich habe mein Business genau da aufgebaut, wo du gerade stehst: neben einem Vollzeitjob. Tagsüber in der Bank, wo ich heute ein Team führe. Abends und am Wochenende mein Coaching-Business.",
    "Ich habe Personal- und Business-Coaching studiert. Und trotzdem habe ich seit meinem Start 2023 beim Aufbau meines ersten Business fast jeden Fehler gemacht, den man machen kann. Ich habe getestet, verworfen, neu gebaut und dabei gelernt, was wirklich bucht: eine Positionierung, die sofort verstanden wird, eine Zielgruppe so spezifisch wie möglich und Verkaufsgespräche, die sich nicht nach Verkauf anfühlen.",
]
ABOUT6_Q = "Mein eigenes Business habe ich inzwischen komplett umgebaut. Heute weiß ich glasklar, für wen ich da bin. Und ich lerne weiter, weil Businessaufbau für mich eine Obsession ist."
EVENT_LEAD_OLD = 'Live arbeiten wir an deinem Business, mit Frauen, die genauso viel Bock haben wie du.'
EVENT_LEAD = 'Live und vor Ort, mit Frauen, die genauso viel Bock haben wie du.</p>\n    <p class="next"><span class="tag">Als Nächstes</span><b>We Are Worthy Retreat</b> 7. bis 10. März 2027 · Reichenbach · 6 Plätze · gemeinsam mit Saskia'
PODCAST_OLD = 'Dein Podcast für Selbstliebe, persönliches Wachstum und ein erfülltes Leben. Für unterwegs, mit Gästinnen und solo.'
PODCAST_NEW = 'Gespräche über Selbstwert, Sales und Sichtbarkeit. Für unterwegs, mit Gästinnen und solo.'

def swap(html, old, new):
    assert old in html, old[:50]
    return html.replace(old, new, 1)

hero2 = hero(h1=H1_7)
hero2 = swap(hero2, HERO_LEAD_OLD, HERO_LEAD)
hero2 = swap(hero2, '<a class="btn" href="#">Strategie-Infocall buchen</a><a class="link link-quiet" href="#wo">Wo stehst du?</a>',
             '<a class="btn" href="#check">Selbstcheck machen · 3 Minuten</a><a class="link link-quiet" href="#">Strategie-Infocall buchen</a>')
wege7 = wege2()  # Satz zu Business is Calling auf Wunsch raus, damit der Abschnitt kompakter wird
results7 = swap(results2(), RESULT6_OLD, RESULT6)
events7 = swap(swap(events("bur", "08"), EVENT_LEAD_OLD, EVENT_LEAD), '>Zu den Terminen<', '>Zum Retreat<')
podcast7 = swap(podcast("s-aub", "09"), PODCAST_OLD, PODCAST_NEW)
closing7 = swap(closing2(), 'Aus „irgendwann kann ich davon leben“', 'Aus „irgendwann kündige ich“')
body2 = (hero2 + marquee() + erkennen2() + selbstcheck2() + wege7 + anders() + results7 + about() + spiegel2()
         + events7 + podcast7 + closing7)
page(OUT, "3-spiegel-2", "Spiegel 2", "E",
     "  /* Spiegel 2: Rückmeldung pro Antwort, Wege im roten Rahmen wie bei Bewegung, Garantie im Abschluss.\n     Runde 7b: 9-to-5-Satz im Hero, Selbstcheck als Hauptbutton, Zeit-Frage, Über mich mit Job und Studium, Retreat. */",
     body2, body_class="no-italic", tail='\n<script src="../shared/selbstcheck2.js" defer></script>')
print("ok")
