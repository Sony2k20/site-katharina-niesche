#!/usr/bin/env python3
"""Erzeugt die Konzepte 2 bis 5 der Runde 5 (Konzept 1 bleibt als Vergleich unverändert).

Aufruf aus design/konzepte:  python3 shared/build.py
Gemeinsame Texte und HTML-Teile stehen in shared/bausteine.py, neue Texte dieser Runde hier oben.
Mit „Entwurf“ markierte Texte sind aus Katharinas Stichworten formuliert und noch nicht freigegeben.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from bausteine import *  # noqa: F401,F403

OUT = pathlib.Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------ neue Texte (Entwurf)
ABHOLEN_H = 'Du hast die Ausbildung, das Wissen und richtig Bock. <i>Und trotzdem bucht kaum jemand.</i>'
ABHOLEN = [
    "Du postest, gehst auf Events, netzwerkst. Und die Anfragen bleiben aus.",
    "Du coachst für lau und nennst es Erfahrung sammeln.",
    "Dein Angebot fühlt sich nicht stimmig an, und beim Preis wirst du leise.",
    "Dein Job zahlt die Miete, und dein Business bleibt im Kopf.",
]
ANDERS_TEXT = ("Die meisten Coaches lernen weiter, statt gebucht zu werden. Ich glaube nicht an noch mehr Wissen. "
               "Ich glaube daran, dass deine Story längst deine Positionierung ist. Deshalb bauen wir dein Business "
               "von innen nach außen. Wie ein Haus. Ob Neubau oder Umbau.")

WEGE = [
    ("I", "Free Guide · kostenlos", "Wenn du erst mal checken willst, <i>wo du stehst.</i>",
     "Mit meinem Guide „Warum ich dir folge und buche“ schaust du dein Instagram mit den Augen deiner Wunschkundin an. Du siehst, wo es bei Positionierung, Bio und Content hakt.",
     "Guide holen"),
    ("II", "Business is Calling · Umbau · 4 Monate", "Wenn dein Business steht <i>und klarer werden soll.</i>",
     "Du bist schon sichtbar, aber zu wenige buchen. Wir schärfen Positionierung, Angebot, Branding und Verkaufsgespräch, damit aus Sichtbarkeit Buchungen werden.",
     "Zum Umbau"),
    ("III", "Business is Calling · Neubau · 6 Monate", "Wenn du <i>ganz von vorne</i> anfängst.",
     "Das Zertifikat ist da, der Plan noch nicht. Wir bauen dein Business Schritt für Schritt auf, von deiner Story bis zum ersten Verkaufsgespräch.",
     "Zum Neubau"),
]
BRIDGE = 'Umbau oder Neubau? Das finden wir gemeinsam heraus: im kostenlosen Strategie-Infocall, 45 Minuten per Zoom.'

SPIEGEL_H = 'Klar in der Struktur. <i>Ehrlich im Feedback.</i>'
SPIEGEL_INTRO = 'Was Kundinnen mir über die Zusammenarbeit immer wieder zurückmelden:'
SPIEGEL = [
    ("Ein klarer Leitfaden", "Ich arbeite strukturiert und gut organisiert. Du weißt jederzeit, wo wir stehen und was als Nächstes kommt."),
    ("Feedback, das weiterbringt", "Ausführlich, wertschätzend und ehrlich. Ich rede nichts schön, sondern zeige dir genau, wo noch Potenzial steckt."),
    ("Die richtigen Fragen", "Ich hinterfrage viel. Mit meinen Fragen wirst du klarer in Zielgruppe, Positionierung und in dem, was du postest."),
    ("Ein hoher Anspruch", "Manche nennen es einen Hauch Perfektionismus. Für dein Business heißt das: Wir geben uns nicht mit „ganz okay“ zufrieden."),
]

# ------------------------------------------------------------------ gemeinsame Teile dieser Runde
H1_LINES = '<h1 class="h-hero"><span class="ln"><span>Niemand bucht ein</span></span><span class="ln"><span>Coaching-Angebot.</span></span><span class="ln"><span><i>Sie buchen dich.</i></span></span></h1>'

def marquee():
    return ('<div class="marquee s s-bur" id="laufband" aria-label="Deine Story, deine Haltung, dein Vibe, deine Personal Brand">\n'
            '  <div class="marquee-track" aria-hidden="true">' + "".join(f"<span>{w}</span>" for w in WORDS * 4) + '</div>\n'
            '  <button class="marquee-btn" type="button" data-marquee-toggle aria-controls="laufband" aria-pressed="false">Pause</button>\n</div>\n')

def anders(bg="s-aub", no="02", highlight=False, extra_cls="full", mark=""):
    p = f'<p class="lead" data-highlight>{ANDERS_TEXT}</p>' if highlight else f'<p class="lead">{ANDERS_TEXT}</p>'
    m = f' id="anders" data-mark="{mark}"' if mark else ' id="anders"'
    return f"""<section class="section {extra_cls} s {bg}"{m}>
  <div class="wrap">
    <div class="split split-6-5 reveal"><div class="stack">{kicker(no, 'Das mache ich anders')}<h2 class="h2">{H_VILLA}</h2></div>{p}</div>
    <div class="plan" data-watch><div class="plan-line" aria-hidden="true"></div>
      <ol aria-label="Dein Weg durch die Brand-Villa, Schritt für Schritt">""" + "".join(f'<li style="--i:{i}"><span class="tag">{a}</span><strong>{b}</strong><em>{c}</em></li>' for i, (a, b, c) in enumerate(FLOORS)) + """</ol>
    </div>
  </div>
</section>
"""

def results_full(bg, no, mark=""):
    m = f' data-mark="{mark}"' if mark else ""
    return results(bg, no).replace(f'<section class="section s {bg}">', f'<section class="section full s {bg}" id="ende"{m}>', 1)

def wege(no="04", colors=("s-egg", "s-but", "s-aub"), heading='Drei Wege. <i>Einer passt zu dir.</i>', mark="", highlight_id=None):
    cards = "".join(f"""<article class="weg s {c}" id="weg-{i}"><span class="num" aria-hidden="true">{n}.</span><span class="tag">{tag}</span><h3>{h}</h3><p>{p}</p><div class="foot"><a class="link" href="#">{btn}</a></div></article>"""
                    for i, (c, (n, tag, h, p, btn)) in enumerate(zip(colors, WEGE)))
    m = f' data-mark="{mark}"' if mark else ""
    return f"""<section class="section full s s-bur" id="wege"{m}>
  <div class="wrap">
    <div class="stack reveal" style="margin-bottom:48px">{kicker(no, 'Dein Weg')}<h2 class="h2" style="max-width:20ch">{heading}</h2></div>
    <div class="wege" data-stagger>{cards}</div>
    <div class="bridge reveal"><p>{BRIDGE}</p><a class="btn" href="#">Strategie-Infocall buchen</a></div>
  </div>
</section>
"""

def about(bg="s-aub", no="05", mark=""):
    m = f' data-mark="{mark}"' if mark else ""
    return f"""<section class="section full s {bg}" id="ich"{m}>
  <div class="wrap about">
    <div class="stack reveal" style="gap:28px">
      {kicker(no, 'Über mich')}
      <p class="big">{ABOUT_H.replace('<i>', '<i class="accent">')}</p>
      <p class="lead">{ABOUT_P}</p>
      <p class="accent" style="font:var(--hw) clamp(20px,1.9vw,24px)/1.4 var(--serif)">{ABOUT_Q}</p>
      <a class="link" href="#">Meine ganze Story</a>
    </div>
    <div class="pic reveal">{KAFFEE}</div>
  </div>
</section>
"""

def spiegel(bg="s-egg", no="", mark=""):
    m = f' data-mark="{mark}"' if mark else ""
    items = "".join(f'<li><span aria-hidden="true">{i+1}</span><strong>{t}</strong><p>{p}</p></li>' for i, (t, p) in enumerate(SPIEGEL))
    return f"""<section class="section full s {bg}" id="spiegel"{m}>
  <div class="wrap split split-4-7">
    <div class="stack reveal" style="gap:26px">{kicker(no, 'Zusammenarbeit')}<h2 class="h2">{SPIEGEL_H}</h2><p class="lead">{SPIEGEL_INTRO}</p></div>
    <ol class="mirror" data-stagger>{items}</ol>
  </div>
</section>
"""

def events_m(shade, no, mark=""):
    s = events(shade, no)
    m = f' id="events" data-mark="{mark}"' if mark else ' id="events"'
    return s.replace('<section class="events s s-bur', f'<section{m} class="events s s-bur', 1)

def podcast_m(bg, no, mark=""):
    s = podcast(bg, no)
    return s.replace('id="podcast">', f'id="podcast" data-mark="{mark}">', 1) if mark else s

def build(folder, title, style, body, tail="", body_class="no-italic"):
    page(OUT, folder, title, "E", style, body, body_class=body_class, tail=tail)


# ================================================================== Konzept 2 · Bewegung (überarbeitet)
k2_style = """  /* Konzept 2 · Bewegung, überarbeitet: Eierschale statt Creme, die drei Wege auf Rot,
     Abschnitte über die ganze Bildschirmhöhe. Aufbau sonst wie in Runde 4. */
  .open { display: flex; flex-direction: column; gap: 12px; }
  .open article { flex: 1; padding: clamp(36px, 4vw, 56px) clamp(24px, 3.4vw, 48px); display: flex; flex-direction: column; gap: 20px; transition: flex-grow .8s var(--ease); }
  .open .more { display: grid; grid-template-rows: 1fr; transition: grid-template-rows .8s var(--ease), opacity .6s; }
  .open .more > div { overflow: hidden; display: flex; flex-direction: column; gap: 20px; }
  .open .btn { align-self: flex-start; }
  @media (min-width: 960px) {
    .open { flex-direction: row; min-height: 520px; }
    .open article:hover, .open article:focus-within { flex-grow: 1.7; }
    .open:hover article:not(:hover):not(:focus-within) .more { grid-template-rows: 0fr; opacity: .2; }
  }"""
def open_card(cls, tag, h, items, btn):
    return f'<article class="s {cls}" tabindex="-1"><span class="tag">{tag}</span><h3 class="h3">{h}</h3><div class="more"><div>{rows(items)}<a class="btn" href="#">{btn}</a></div></div></article>'
k2 = hero(h1=H1_LINES) + marquee() + f"""
<section class="section full s s-egg" id="wo">
  <div class="wrap">
    <div class="stack reveal" style="margin-bottom:56px">{kicker('01', 'Wo stehst du gerade?')}<h2 class="h2" style="max-width:20ch">{H_WO}</h2></div>
    <div class="open">{open_card('s-aub', 'Business is Calling · Neubau', H_NEU, NEUBAU, 'Zum Neubau')}{open_card('s-bur', 'Business is Calling · Umbau', H_UM, UMBAU, 'Zum Umbau')}</div>
  </div>
</section>

""" + anders("s-aub", "02") + results_full("s-egg", "03") + wege("04") + about("s-aub", "05") + spiegel("s-egg", "06") + events_m("bur", "07") + podcast("s-aub", "08") + closing()
build("2-bewegung", "Konzept 2 · Bewegung", k2_style, k2)


# ================================================================== Konzept 3 · Selbstcheck
k3_style = """  /* Konzept 3 · Selbstcheck: erst abholen, dann Methode und Ergebnis, dann ein kurzer Selbstcheck,
     der die passende Stufe empfiehlt. Hell als Eierschale auf ganzen Abschnitten. */
  .pain { list-style: none; margin: 0; padding: 0; }
  .pain li { padding: 22px 0; border-top: 1px solid var(--line); font: var(--hw) clamp(21px, 2vw, 27px)/1.35 var(--serif); color: var(--fg); }
  .pain li:last-child { border-bottom: 1px solid var(--line); }
  .check { padding: clamp(32px, 4vw, 56px); display: grid; gap: 32px; margin-bottom: 20px; }
  .check-q { display: flex; flex-direction: column; gap: 18px; }
  .check-q[hidden] { display: none; }
  .check-q h3 { font-size: clamp(26px, 2.6vw, 36px); line-height: 1.15; }
  .answers { display: flex; flex-wrap: wrap; gap: 12px; }
  .answers button { min-height: 56px; padding: 0 26px; border: 1px solid var(--line); background: transparent; color: var(--fg); font: 400 16px var(--sans); cursor: pointer; text-align: left; transition: background-color .4s, color .4s, border-color .4s; }
  .answers button:hover, .answers button[aria-pressed="true"] { background: var(--butter); color: var(--aubergine); border-color: var(--butter); }
  .check-result { font: var(--hw) clamp(22px, 2.2vw, 30px)/1.3 var(--serif); color: var(--butter); min-height: 1.3em; }
  .restart { background: none; border: 0; padding: 12px 0; color: var(--muted); font: 600 12px var(--sans); letter-spacing: 2px; text-transform: uppercase; cursor: pointer; }
  .weg.is-match { outline: 3px solid var(--butter); outline-offset: -3px; transform: translateY(-6px); }
  .wege.has-match .weg:not(.is-match) { opacity: .55; }
  .weg { transition: transform .45s var(--ease), opacity .45s; }"""
k3_check = """
    <div class="check s s-aub reveal" aria-labelledby="check-title">
      <p class="tag" id="check-title">Selbstcheck · 2 Fragen</p>
      <div class="check-q" data-q="1"><h3>Gibt es dein Coaching-Business schon, mit Angebot und Sichtbarkeit?</h3>
        <div class="answers"><button type="button" data-a="neu">Noch nicht wirklich</button><button type="button" data-a="da">Ja, ich bin schon sichtbar</button></div></div>
      <div class="check-q" data-q="2" hidden><h3 id="q2-title">Was brauchst du gerade am meisten?</h3>
        <div class="answers"><button type="button" data-pick="0">Erst mal einen ehrlichen Blick von außen</button><button type="button" data-pick="x">Jetzt richtig loslegen, mit Begleitung</button></div></div>
      <p class="check-result" aria-live="polite"></p>
      <button class="restart" type="button" hidden>Noch mal von vorne</button>
    </div>"""
k3 = hero(h1=H1_LINES) + marquee() + f"""
<section class="section full s s-egg" id="wo">
  <div class="wrap split split-5-6">
    <div class="stack reveal">{kicker('01', 'Kennst du das?')}<h2 class="h2">{ABHOLEN_H}</h2></div>
    <ul class="pain" data-stagger>""" + "".join(f"<li>{t}</li>" for t in ABHOLEN) + """</ul>
  </div>
</section>

""" + anders("s-aub", "02", highlight=True) + results_full("s-egg", "03") + wege("04", heading='Drei Wege. <i>Finde deinen in zwei Fragen.</i>').replace('<div class="wege" data-stagger>', k3_check + '\n    <div class="wege" data-stagger>', 1) + about("s-aub", "05") + spiegel("s-egg", "06") + events_m("bur", "07") + podcast("s-aub", "08") + closing()
k3_tail = """
<script>
  // Selbstcheck: zwei Fragen, dann wird die passende Stufe hervorgehoben
  {
    const box = document.querySelector('.check');
    const q1 = box.querySelector('[data-q="1"]'), q2 = box.querySelector('[data-q="2"]');
    const out = box.querySelector('.check-result'), again = box.querySelector('.restart');
    const wege = document.querySelector('.wege'), cards = [...wege.querySelectorAll('.weg')];
    const names = ['den Free Guide', 'den Umbau', 'den Neubau'];
    let first = null;
    const show = (i) => {
      cards.forEach((c, k) => c.classList.toggle('is-match', k === i));
      wege.classList.add('has-match');
      out.textContent = `Mein Vorschlag für dich: ${names[i]}. ` + (i === 0 ? 'Starte mit dem Blick auf dein Instagram.' : 'Im Strategie-Infocall prüfen wir das gemeinsam.');
      again.hidden = false;
    };
    q1.querySelectorAll('button').forEach((b) => b.addEventListener('click', () => {
      first = b.dataset.a;
      q1.querySelectorAll('button').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
      q2.hidden = false;
      q2.querySelector('h3').textContent = first === 'neu' ? 'Wie weit bist du mit deinem Plan?' : 'Was brauchst du gerade am meisten?';
      const [a, z] = q2.querySelectorAll('button');
      a.textContent = first === 'neu' ? 'Ich will erst mal einschätzen, wo ich stehe' : 'Erst mal einen ehrlichen Blick von außen';
      z.textContent = first === 'neu' ? 'Ich will jetzt richtig loslegen' : 'Mehr Klarheit, Struktur und Buchungen';
      q2.querySelector('button').focus();
    }));
    q2.querySelectorAll('button').forEach((b) => b.addEventListener('click', () => {
      q2.querySelectorAll('button').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
      show(b.dataset.pick === '0' ? 0 : (first === 'neu' ? 2 : 1));
    }));
    again.addEventListener('click', () => {
      q2.hidden = true; again.hidden = true; out.textContent = '';
      box.querySelectorAll('[aria-pressed]').forEach((x) => x.removeAttribute('aria-pressed'));
      cards.forEach((c) => c.classList.remove('is-match')); wege.classList.remove('has-match');
      q1.querySelector('button').focus();
    });
  }
</script>"""
build("3-selbstcheck", "Konzept 3 · Selbstcheck", k3_style, k3, tail=k3_tail)


# ================================================================== Konzept 4 · Türen
k4_style = """  /* Konzept 4 · Türen: Aufbau wie die Inspiration (erst kurz abholen, dann gleich die drei Wege).
     Die Wege sind drei hohe Türen mit Foto, die beim Darüberfahren aufgehen.
     Hell nur als Kasten auf Lila oder Rot, nie als ganze Fläche. */
  .intro { display: grid; gap: 32px; margin-bottom: 56px; }
  .intro .box { padding: clamp(28px, 3.4vw, 44px); display: flex; flex-direction: column; gap: 14px; }
  .intro .box p { font: var(--hw) clamp(19px, 1.7vw, 23px)/1.45 var(--serif); color: var(--fg); }
  @media (min-width: 900px) { .intro { grid-template-columns: minmax(0, 6fr) minmax(0, 5fr); align-items: end; } }
  .doors { display: flex; flex-direction: column; gap: 10px; }
  .door { position: relative; overflow: hidden; min-height: 300px; display: flex; flex-direction: column; justify-content: flex-end; color: var(--sand); text-decoration: none; transition: flex-grow .9s var(--ease); }
  .door img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transition: transform 1.4s var(--ease), filter .9s; filter: saturate(.7); }
  .door::before { content: ""; position: absolute; inset: 0; z-index: 1; background: linear-gradient(0deg, rgba(var(--shade), .97) 42%, rgba(var(--shade), .78) 68%, rgba(var(--shade), .45)); transition: background .9s; }
  .door.d-aub { --shade: 45, 19, 48; } .door.d-bur { --shade: 94, 19, 40; } .door.d-but { --shade: 244, 227, 161; color: var(--aubergine); }
  .door.d-but h3 { color: var(--aubergine) !important; } .door.d-but h3 i { color: var(--burgundy) !important; } .door.d-but .tag, .door.d-but .num { color: var(--burgundy) !important; }
  .door-in { position: relative; z-index: 2; padding: clamp(28px, 3vw, 40px); display: flex; flex-direction: column; gap: 14px; }
  .door .num { font: var(--hw) 56px/.8 var(--serif); color: var(--butter); }
  .door h3 { font-size: clamp(24px, 2.2vw, 30px); line-height: 1.15; color: var(--creme); }
  .door .more { display: grid; grid-template-rows: 1fr; transition: grid-template-rows .9s var(--ease), opacity .6s; }
  .door .more > div { overflow: hidden; display: flex; flex-direction: column; gap: 16px; }
  .door .link { color: inherit; }
  @media (min-width: 1000px) {
    .doors { flex-direction: row; height: min(78svh, 640px); }
    .door { flex: 1; min-height: 0; }
    .doors:hover .door:not(:hover):not(:focus-within) .more { grid-template-rows: 0fr; opacity: 0; }
    .door:hover, .door:focus-within { flex-grow: 2; }
    .door:hover img { transform: scale(1.04); filter: saturate(1); }
  }
  .about-box { display: grid; gap: 0; align-items: stretch; }
  .about-box .pic { min-height: 480px; }
  .about-box .box { padding: clamp(36px, 4.4vw, 64px); display: flex; flex-direction: column; gap: 24px; justify-content: center; }
  @media (min-width: 900px) { .about-box { grid-template-columns: minmax(0, 5fr) minmax(0, 6fr); } }
  .mirror-box { padding: clamp(32px, 4vw, 56px); }"""
DOOR_PICS = ["portrait-nachdenklich.jpg", "portrait-kaffee.jpg", "portrait-garten.jpg"]
DOOR_CLS = ["d-but", "d-bur", "d-aub"]
doors = "".join(f"""<article class="door {c}"><img src="../img/{img}" alt="" loading="lazy"><div class="door-in"><span class="num" aria-hidden="true">{n}.</span><span class="tag">{tag}</span><h3>{h}</h3><div class="more"><div><p>{p}</p><a class="link" href="#">{btn}</a></div></div></div></article>"""
                for c, img, (n, tag, h, p, btn) in zip(DOOR_CLS, DOOR_PICS, WEGE))
k4 = hero(h1=H1_LINES) + marquee() + f"""
<section class="section full s s-aub" id="wo">
  <div class="wrap">
    <div class="intro reveal">
      <div class="stack">{kicker('01', 'Wo stehst du gerade?')}<h2 class="h2">{ABHOLEN_H}</h2></div>
      <div class="box s s-egg"><p>Egal, ob du ganz am Anfang stehst oder schon sichtbar bist: Es gibt einen Weg, der zu dir passt. Fahr über die Türen und schau, welche sich nach dir anfühlt.</p></div>
    </div>
    <div class="doors">{doors}</div>
    <div class="bridge reveal" style="border-color:rgba(244,227,161,.25)"><p>{BRIDGE}</p><a class="btn" href="#">Strategie-Infocall buchen</a></div>
  </div>
</section>

""" + anders("s-bur", "02", highlight=True) + results_full("s-aub", "03").replace('<ol class="results"', '<div class="s s-egg" style="padding:clamp(28px,3.4vw,48px)"><ol class="results"', 1).replace('</ol>\n  </div>\n</section>', '</ol></div>\n  </div>\n</section>', 1) + f"""
<section class="section full s s-bur" id="ich">
  <div class="wrap about-box">
    <div class="pic reveal">{KAFFEE}</div>
    <div class="box s s-aub reveal">
      {kicker('04', 'Über mich')}
      <h2 class="h3" style="font-size:clamp(30px,3.2vw,46px)">{ABOUT_H}</h2>
      <p>{ABOUT_P}</p>
      <p class="accent" style="font:var(--hw) clamp(20px,1.9vw,24px)/1.4 var(--serif)">{ABOUT_Q}</p>
      <a class="link" href="#">Meine ganze Story</a>
    </div>
  </div>
</section>
""" + f"""
<section class="section full s s-aub" id="spiegel">
  <div class="wrap">
    <div class="mirror-box s s-egg">
      <div class="split split-4-7">
        <div class="stack reveal" style="gap:26px">{kicker('05', 'Zusammenarbeit')}<h2 class="h2">{SPIEGEL_H}</h2><p class="lead">{SPIEGEL_INTRO}</p></div>
        <ol class="mirror" data-stagger>""" + "".join(f'<li><span aria-hidden="true">{i+1}</span><strong>{t}</strong><p>{p}</p></li>' for i, (t, p) in enumerate(SPIEGEL)) + """</ol>
      </div>
    </div>
  </div>
</section>

""" + events_m("bur", "06") + podcast("s-aub", "07") + closing()
build("4-tueren", "Konzept 4 · Türen", k4_style, k4)


# ================================================================== Konzept 5 · Roter Faden
k5_style = """  /* Konzept 5 · Roter Faden: eine feine Linie am linken Rand füllt sich beim Lesen und markiert jede Station.
     Gleich am Anfang Neubau und Umbau als zwei Hälften, die beim Darüberfahren aufgehen. */
  .thread { position: fixed; left: 22px; top: calc(var(--head) + 32px); bottom: 32px; z-index: 30; width: 24px; display: none; }
  .thread-track, .thread-fill { position: absolute; left: 11px; top: 0; bottom: 0; width: 2px; }
  .thread-track { background: rgba(244, 227, 161, .25); }
  .thread-fill { background: var(--butter); transform-origin: top; transform: scaleY(0); }
  .thread-dots { position: absolute; inset: 0; list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; justify-content: space-between; }
  .thread-dots a { position: relative; display: grid; place-items: center; width: 24px; height: 24px; }
  .thread-dots a::before { content: ""; width: 10px; height: 10px; border-radius: 50%; background: var(--aubergine); border: 2px solid var(--butter); transition: background-color .4s, transform .4s; }
  .thread-dots a.is-past::before { background: var(--butter); }
  .thread-dots a.is-active::before { transform: scale(1.5); }
  .thread-dots span { position: absolute; left: 32px; white-space: nowrap; padding: 6px 10px; background: var(--aubergine); color: var(--sand); font: 400 12px var(--sans); opacity: 0; pointer-events: none; transition: opacity .3s; }
  .thread-dots a:hover span, .thread-dots a:focus-visible span, .thread-dots a.is-active span { opacity: 1; }
  @media (min-width: 1200px) { .thread { display: block; } }
  .halves { display: flex; flex-direction: column; }
  .half { flex: 1; padding: var(--pad-y) var(--pad-x); display: flex; flex-direction: column; gap: 22px; transition: flex-grow .9s var(--ease); }
  .half .btn { align-self: flex-start; margin-top: 12px; }
  .half .more { display: grid; grid-template-rows: 1fr; transition: grid-template-rows .9s var(--ease), opacity .6s; }
  .half .more > div { overflow: hidden; display: flex; flex-direction: column; gap: 20px; }
  @media (min-width: 900px) {
    .halves { flex-direction: row; min-height: calc(100svh - var(--head)); }
    .half { justify-content: center; }
    .half:hover, .half:focus-within { flex-grow: 1.5; }
    .halves:hover .half:not(:hover):not(:focus-within) .more { grid-template-rows: 0fr; opacity: .25; }
  }"""
k5 = '<div class="thread" aria-label="Lesefortschritt"><span class="thread-track"></span><span class="thread-fill"></span><ol class="thread-dots"></ol></div>\n' + hero(h1=H1_LINES).replace('id="start"', 'id="start" data-mark="Start"', 1) + marquee() + f"""
<section class="halves" id="wo" data-mark="Wo stehst du?">
  <article class="half s s-egg reveal">{kicker('01', 'Neubau')}<h2 class="h2" style="font-size:clamp(32px,3.6vw,52px)">{H_NEU}</h2><div class="more"><div>{rows(NEUBAU)}<a class="btn" href="#">Zum Neubau</a></div></div></article>
  <article class="half s s-bur reveal">{kicker('', 'Umbau')}<h2 class="h2" style="font-size:clamp(32px,3.6vw,52px)">{H_UM}</h2><div class="more"><div>{rows(UMBAU)}<a class="btn" href="#">Zum Umbau</a></div></div></article>
</section>

""" + anders("s-aub", "02", mark="Das mache ich anders") + results_full("s-egg", "03", mark="Am Ende") + wege("04", colors=("s-egg", "s-but", "s-aub"), mark="Dein Weg") + about("s-aub", "05", mark="Über mich") + spiegel("s-egg", "06", mark="Zusammenarbeit") + events_m("bur", "07", mark="Veranstaltungen") + podcast_m("s-aub", "08", mark="Podcast") + closing()
build("5-roter-faden", "Konzept 5 · Roter Faden", k5_style, k5)
print("ok")
