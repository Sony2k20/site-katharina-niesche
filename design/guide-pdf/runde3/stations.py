"""Die 9 Stationen des Guides als Daten.

Jede Station hat drei Seiten: Eröffnung (dunkel), Wissen (hell), Probier es aus (hell, gelbe Felder).
Texte nach den Website-Regeln: Wunschkunden, keine Doppelpunkt-Sätze, keine Gedankenstriche, Katharinas Ton.
Lena Berger (@lena.fuehrt) ist das Beispiel durch den ganzen Guide, schwach und stark sind immer von ihr.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from phone import profile, feed, mini_post  # noqa: E402
from screens import (reel_screen, story_screen, link_screen, offer_screen, pfp, bio_card, slide,  # noqa: E402
                     text_slide, wall_slide, reel_cover, story_frame, highlights, link_card)

LENA = dict(id="lena", handle="lena.fuehrt", name="Lena Berger", role="Coach für Frauen in ihrer ersten Führungsrolle",
            bio="Ich helfe dir, als neue Chefin klar zu führen, ohne alles selbst zu machen.", link="lena-berger.de/start",
            posts="214", followers="3.480", following="352", highlights=["Über mich", "Stimmen", "Angebot", "Podcast", "Alltag"],
            tiles=["Wer ich bin", "", "Delegieren in 3 Sätzen", "Deine erste Teamrunde", "Mein Weg", ""], pins=3,
            hook="Du bist seit 3 Monaten Chefin und machst die fachlichen Themen immer noch selbst?",
            value="3 Sätze, mit denen du ab Montag abgibst",
            caption="Schreib mir FÜHREN per DM, dann schick ich dir die 3 Sätze als Spickzettel.",
            weak_hook="Leadership ist eine Haltung", weak_caption="Was bedeutet Führung eigentlich für euch? Schreibt es mir in die Kommentare.",
            # Station 3
            bio_name="Lena Berger | Führungscoach", bio_cat="Coach",
            bio_strong=["Ich helfe dir, als neue Chefin klar zu führen, ohne alles selbst zu machen.", "Jeden Dienstag ein Führungs-Tipp.",
                        "Spickzettel für deine 1. Teamrunde ↓"],
            bio_weak=["Systemischer Coach (zert.) | NLP Practitioner", "Mama von 2 | Kaffee-Liebhaberin", "Dein Potenzial entfalten. Lebe deine Fülle."],
            # Station 5
            reel_hook="Ich hab als neue Chefin alles selbst gemacht. Bis zu diesem einen Satz.",
            reel_sub="„Ich dachte, Abgeben ist Schwäche.“", reel_weak="Montags-Motivation für dich",
            reel_caption="Welcher Satz hat dir beim Abgeben geholfen?",
            # Station 7
            story_text="Gleich Coaching mit einer neuen Chefin", story_weak="Sonntagsvibes",
            poll_q="Delegierst du schon?", poll_a=["Ja", "Noch nicht"],
            # Station 8
            offer_url="lena-berger.de/fuehren", offer_kick="1:1 FÜR NEUE CHEFINNEN", offer_title="Führen, ohne alles selbst zu machen.",
            offer_text="Mein 1:1 für Frauen in ihrer ersten Führungsrolle. 4 Monate, 8 Sessions, per Zoom.",
            offer_cta="Kostenloses Gespräch buchen", offer_steps=["Gespräch, 30 Minuten", "Deine Führungs-Baustellen", "8 Sessions, 4 Monate"],
            # Station 9
            weak_linktitle="Alle meine Links", links=["Kostenloses Gespräch buchen", "Mein 1:1 für neue Chefinnen", "Spickzettel Delegieren", "Podcast Neu in Führung"],
            weak_links=["Mein Podcast", "Instagram", "Blog", "Gutscheine", "YouTube", "Shop", "Newsletter", "Impressum"])

CAROUSEL = dict(LENA, id="lena6", value=None, hook="5 Sätze, die du ab Tag\u00a01 als neue Chefin nicht mehr sagen solltest",
                caption="Welcher Satz ist dir schon rausgerutscht? Speicher dir den Beitrag für deine nächste Teamrunde.")

BIO_LEN = len("\n".join(LENA["bio_strong"]))


# ---------------------------------------------------------------- Beispiele „So kann es aussehen“
# Jede Funktion bekommt die Platzierung und gibt HTML und Notizen zurück: (tag, text, (x, y) auf der Seite).
def box(svg_html, x, y, w, vbw, cls="post"):
    k = w / vbw
    return f'<div class="{cls}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px">{svg_html}</div>', (lambda vx, vy: (x + vx * k, y + vy * k))


def ex_01():
    a, _ = box(mini_post(LENA, "weak"), 84, 462, 200, 276)
    b, pt = box(mini_post(LENA, "strong"), 304, 462, 230, 276)
    notes = [("Erste Zeile", "Trifft genau mein Problem. Mit Zahl, ganz konkret.", pt(240, 80), 470),
             ("Gesicht", "Ich sehe Lena. Beim nächsten Beitrag weiß ich, das ist wieder sie.", pt(150, 228), 560),
             ("Nutzen", "Steht direkt im Bild. Ich seh sofort, was ich davon habe.", pt(262, 271), 664),
             ("Call to Action", "Ich weiß sofort, was ich als Nächstes tun kann.", pt(250, 356), 756)]
    return a + b, notes, 304


def ex_02():
    a, _ = box(pfp("fern", "w2"), 94, 470, 170, 200, "post round")
    b, pt = box(pfp("nah", "s2"), 314, 470, 200, 200, "post round")
    ta, _ = box(pfp("fern", "w2s"), 94, 664, 34, 200, "post round")
    tb, ptb = box(pfp("nah", "s2s"), 314, 694, 34, 200, "post round")
    small = (ta + '<p class="cap" style="left:140px;top:670px">So klein bist du im Feed.<br>Erkennst du mich?</p>'
             + tb + '<p class="cap" style="left:360px;top:700px">Auch klein sofort<br>erkennbar.</p>')
    notes = [("Nah dran", "Dein Gesicht füllt das Bild. Kein Rätselraten.", pt(150, 150)),
             ("Blick in die Kamera", "Du schaust mich an. Das fühlt sich an wie ein Hallo.", pt(118, 120)),
             ("Ruhiger Hintergrund", "Eine Farbe, nichts lenkt von dir ab.", pt(178, 52)),
             ("Klein getestet", "Im Feed bist du nur ein paar Millimeter groß.", ptb(200, 100))]
    return a + b + small, notes, 314


def ex_03():
    pos = {}
    sv = bio_card(LENA, "strong", pos)
    a, _ = box(bio_card(LENA, "weak"), 84, 470, 200, 276)
    b, pt = box(sv, 304, 470, 236, 276)
    count = f'<p class="cap" style="left:304px;top:{470 + pos["h"] * 236 / 276 + 10:.0f}px"><b>{BIO_LEN}</b> von 150 Zeichen</p>'
    ln = pos["lines"]
    notes = [("Name mit Thema", "Im Namen steht, was Lena macht. Danach wird gesucht.", pt(150, pos["name"])),
             ("Für wen und wobei", "Neue Chefinnen, klar führen. Ich weiß sofort, ob ich gemeint bin.", pt(260, ln[0])),
             ("Warum folgen", "Jeden Dienstag ein Tipp. Ich weiß, was mich erwartet.", pt(176, ln[1])),
             ("Wo ich mehr erlebe", "Ein Link mit einem klaren nächsten Schritt.", pt(124, pos["link"]))]
    return a + b + count, notes, 304


def ex_04():
    weak = text_slide("Über mich", ["2009 bis 2014 Studium BWL in Köln.", "2014 bis 2021 Teamleitung im Vertrieb.",
                                    "2022 Ausbildung zum systemischen Coach.", "2023 Zertifikat Business-Coaching.",
                                    "Seit 2024 selbstständig als Coach für Führungskräfte.", "Ich freue mich auf dich!"], "w4")
    strong = slide(["Nach meiner ersten Teamrunde als Chefin saß ich heulend im Auto."], "s4", "but", 19, face_sc=1.35,
                   pill_text="Heute zeig ich dir, wie es anders geht", counter="1/8", top=62, chars=20)
    strong = strong.replace("</svg>", '<g style="fill:none;stroke:var(--aubergine);stroke-width:1.3"><circle cx="22" cy="20" r="4"/><path d="M22 24v8"/></g></svg>')
    a, _ = box(weak, 84, 470, 200, 276)
    b, pt = box(strong, 304, 470, 236, 276)
    notes = [("Fixiert", "Ganz oben in deinem Profil. Das Erste, was ich lese.", pt(22, 24)),
             ("Tiefpunkt statt Lebenslauf", "Ich erkenne mich sofort wieder. Genau da stehe ich gerade.", pt(250, 70)),
             ("Gesicht", "Lena erzählt ihre Geschichte selbst.", pt(150, 190)),
             ("Bezug zu mir", "Ihre Geschichte führt direkt zu meinem Problem.", pt(250, 318))]
    return a + b, notes, 304


def ex_05():
    a, _ = box(reel_cover(LENA, "weak", "w5"), 94, 470, 176, 276)
    b, pt = box(reel_cover(LENA, "strong", "s5"), 314, 470, 196, 276)
    notes = [("Erster Satz", "Ich weiß sofort, worum es geht. Und will wissen, welcher Satz.", pt(250, 70), 470),
             ("Gesicht", "Lena spricht mich direkt an, vom ersten Moment an.", pt(176, 250), 604),
             ("Untertitel", "Ich verstehe sie auch ohne Ton, in der Bahn oder im Wartezimmer.", pt(240, 412), 722)]
    return a + b, notes, 314


WALL = ["Gute Führung beginnt bei dir selbst. Eine Führungskraft sollte immer authentisch sein und ihre Werte leben.",
        "Kommunikation ist das A und O. Höre aktiv zu und gib regelmäßig Feedback, damit sich dein Team gesehen fühlt.",
        "Delegieren ist wichtig, damit du dich auf strategische Aufgaben konzentrieren kannst.",
        "Vertrauen ist die Basis jeder Zusammenarbeit. Sei ein Vorbild für dein Team und bleib offen für Neues."]


def ex_06():
    # Geht unter: nur Farbe, keine Person, Hook ohne Zielgruppe, danach Textwände ohne Struktur
    weak = slide(["10 Tipps für gute Führung"], "w6", "but", 27, w=276, h=276, counter="1/10", chars=13)
    walls = [wall_slide(WALL, "w6b", "bur"), wall_slide(WALL[1:] + WALL[:1], "w6c", "aub"), wall_slide(WALL[2:] + WALL[:2], "w6d", "but")]
    # Hier bleibe ich hängen: Hook mit Lena im Bild, danach wechseln Foto und Farbe, eine Aussage pro Seite
    s1 = slide(["5 Sätze, die du ab Tag\u00a01 als neue Chefin nicht mehr sagen solltest"], "s6", "but", 19, w=276, h=276,
               face_sc=1.05, counter="1/7", top=60, chars=24)
    m = [slide(["Hi, ich bin Lena."], "s6b", "aub", 26, w=276, h=276, face_sc=1.25, top=44, chars=18),
         slide(["„Mach ich", "selbst.“"], "s6c", "bur", 46, w=276, h=276, chars=10),
         slide(["Schreib", "mir CHEFIN."], "s6d", "but", 40, w=276, h=276, chars=12)]
    a, _ = box(weak, 84, 470, 200, 276)
    b, pt = box(s1, 304, 470, 214, 276)
    row, pts = "", []
    for i, sv in enumerate(walls):
        h, _p = box(sv, 84 + i * 69, 694, 62, 276)
        row += h
    for i, sv in enumerate(m):
        h, p = box(sv, 304 + i * 73, 694, 68, 276)
        row += h
        pts.append(p)
    labels = "".join(f'<p class="cap" style="left:{84 + i * 69}px;top:762px">Seite {n}</p>' for i, n in enumerate((2, 3, 4)))
    labels += "".join(f'<p class="cap" style="left:{304 + i * 73}px;top:768px">Seite {n}<br>{t}</p>'
                      for i, (n, t) in enumerate(((2, "Wer ich bin"), (4, "Aussage"), (7, "Call to Action"))))
    notes = [("Erste Seite mit dir", "Ein Versprechen für genau meine Situation. Das will ich aufklappen.", pt(262, 82), 470),
             ("Gesicht", "Lena ist schon auf der ersten Seite. Ich erkenne sie im Feed wieder.", pt(186, 170), 584),
             ("Foto und Farbe im Wechsel", "Nicht auf jeder Seite ein Foto, aber immer wieder. Und eine Aussage pro Seite.", pts[2](270, 138), 694)]
    return a + b + row + labels, notes, 304


def ex_07():
    a, _ = box(story_frame(LENA, "weak", "w7"), 94, 470, 176, 276)
    b, pt = box(story_frame(LENA, "strong", "s7"), 314, 470, 196, 276)
    notes = [("Kurz", "5 Slides. Ich klicke gern bis zum Ende.", pt(260, 14)),
             ("Alltag mit Bezug", "Ich sehe, wie Lena arbeitet. Nicht nur, was sie isst.", pt(250, 77)),
             ("Gesicht", "Lena selbst, nicht nur der Sonnenuntergang.", pt(176, 250)),
             ("Mitmachen", "Ich tippe auf Noch nicht. Und schon sind wir im Gespräch.", pt(228, 366))]
    return a + b, notes, 314


def ex_08():
    weak = slide(["Neue Plätze frei!"], "w8", "plum", 26, small=["Paket S · 3 Sessions · 450 €", "Paket M · 6 Sessions · 850 €", "Paket L · 10 Sessions · 1.300 €",
                                                               "Jetzt buchen, nur noch 2 Plätze!"])
    strong = slide(["Dein erstes Jahr als Chefin. Mit mir an deiner Seite."], "s8", "but", 21, chars=22,
                   small=["Für Frauen in ihrer ersten Führungsrolle", "4 Monate, 8 Sessions, 1:1 per Zoom", "Du lernst abzugeben und klar zu führen"],
                   pill_text="Schreib mir START per DM")
    a, _ = box(weak, 84, 470, 200, 276)
    b, pt = box(strong, 304, 470, 236, 276)
    notes = [("Ergebnis", "Was sich für mich verändert. Nicht, wie viele Sessions es sind.", pt(250, 110)),
             ("Für wen", "Ich lese das und weiß, ich bin gemeint.", pt(248, 190)),
             ("Was ich bekomme", "Dauer und Ablauf, ganz ohne Preisliste.", pt(240, 206)),
             ("Erster Schritt", "Ein Wort per DM. Leichter geht es nicht.", pt(220, 313))]
    return a + b, notes, 304


def ex_09():
    a, _ = box(link_card(LENA, "weak"), 94, 470, 176, 276)
    b, pt = box(link_card(LENA, "strong"), 314, 470, 196, 276)
    notes = [("Gesicht und Name", "Ich bin sicher, dass ich bei Lena gelandet bin.", pt(176, 98)),
             ("Ein klarer erster Schritt", "Ganz oben, groß, nicht zu übersehen.", pt(252, 244)),
             ("Klare Reihenfolge", "Erst das Angebot, dann der Rest.", pt(252, 296)),
             ("Passt zur Bio", "Der Spickzettel, den Lena in der Bio verspricht, ist da.", pt(252, 346))]
    return a + b, notes, 314


# ---------------------------------------------------------------- Probier es aus
def fld(name, cls="", multi=None):
    multi = (cls in ("tall", "xtall", "grow")) if multi is None else multi
    mt = ' data-type="multi"' if multi else ""
    return f'<div class="fld {cls}" data-field="{name}"{mt}></div>'


def cell(q, name, hint=None, cls=""):
    return f'<div><p class="q">{q}</p>{f"<p class=hint>{hint}</p>" if hint else ""}{fld(name, cls)}</div>'


def blk(q, name, hint=None, cls="", intro=None):
    i = f'<p class="txt" style="font-size:11.5px;margin:2px 0 4px">{intro}</p>' if intro else ""
    return f'<div class="blk"><p class="q">{q}</p>{i}{f"<p class=hint>{hint}</p>" if hint else ""}{fld(name, cls)}</div>'


def cols(*cells, n=None, gap=22):
    n = n or len(cells)
    return f'<div class="blk cols" style="grid-template-columns:repeat({n},1fr);gap:{gap}px">{"".join(cells)}</div>'


def checks(title, items, prefix, intro=None):
    boxes = "".join(f'<label><span class="cbox" data-field="{prefix}_{i + 1}" data-type="check"></span>{x}</label>' for i, x in enumerate(items))
    i = f'<p class="hint" style="margin-bottom:8px">{intro}</p>' if intro else ""
    return f'<div class="blk"><p class="q">{title}</p>{i}<div class="checks">{boxes}</div></div>'


def plan(title, parts, prefix, intro=None):
    """Vorlage in Feldern nebeneinander: Reel-Skript, Karussell."""
    i = f'<p class="hint" style="margin-bottom:10px">{intro}</p>' if intro else ""
    cells = "".join(f'<div class="pl"><b>{a}</b><span>{b}</span>{fld(f"{prefix}_{k + 1}", "xtall")}</div>' for k, (a, b) in enumerate(parts))
    return f'<div class="blk"><p class="q">{title}</p>{i}<div class="plan" style="grid-template-columns:repeat({len(parts)},1fr)">{cells}</div></div>'


def notes(n):
    return f'<div class="blk grow"><p class="q">Platz für Notizen</p>{fld(f"s{n}_notizen", "grow")}</div>'


def rate(n):
    r = "".join(f'<label><span class="box" data-field="s{n}_bewertung_{k.lower()}" data-type="check"></span>{k}</label>' for k in ("Steht", "Halb", "Fehlt"))
    return f'<div class="rate"><p class="q">So steht Station {n} bei mir heute</p>{r}</div>'


def ar_01():
    rows = "".join(f'<div class="fld" data-field="s1_konto{i}"></div><div class="fld" data-field="s1_oft{i}"></div><div class="fld" data-field="s1_warum{i}"></div>' for i in (1, 2, 3))
    return f"""<div class="blk"><p class="q">Beobachte dich selbst</p><p class="txt" style="font-size:11.5px;margin:2px 0 10px">Schau dir drei Accounts an, denen du selbst folgst. Wie oft posten sie, und warum bist du ihnen gefolgt?</p>
      <div class="tbl"><span class="th">Account</span><span class="th">Wie oft pro Woche?</span><span class="th">Warum bin ich gefolgt?</span>{rows}</div></div>
    {cols(cell("Wie oft muss ich jemanden sehen, bis ich folge?", "s1_wieoft", "Meine ehrliche Antwort …"), cell("Auf wie vielen meiner letzten 9 Beiträge sieht man mein Gesicht?", "s1_gesicht", "Zähl einfach nach …"), gap=26)}
    <div class="blk"><p class="q" style="margin-bottom:10px">Drei Einstiege, bei denen man hängen bleibt</p>
      <ol class="hooks"><li><b>Die Frage</b>Du <i>[Situation]</i> und trotzdem <i>[Problem]</i>?</li><li><b>Die klare Meinung</b>Ich finde, <i>[verbreiteter Rat]</i> bringt dir nichts. Und zwar deshalb.</li><li><b>Der Einblick</b>Das hat sich bei meiner Kundin verändert, als sie <i>[eine Sache]</i> gemacht hat.</li></ol>
      <p class="q" style="margin-top:16px">Die erste Zeile meines nächsten Beitrags</p>{fld("s1_einstieg")}</div>
    {blk("Mein nächster Beitrag soll klarmachen", "s1_klar", "Ich helfe … bei …", "tall")}
    {blk("Mein Call to Action", "s1_cta", "Zum Beispiel „Schreib mir das Wort Story per DM.“")}
    {notes(1)}{rate(1)}"""


def ar_02():
    return f"""{checks("Dein Foto-Check", ["Mein Gesicht ist nah dran.", "Ich schaue in die Kamera.", "Das Bild ist hell und scharf.", "Der Hintergrund ist ruhig.",
                                           "Man erkennt mich auch ganz klein.", "Das Foto passt zu mir und meinem Vibe."], "s2_check",
                        "Nimm dein Handy, öffne dein Profil und hak ab, was heute schon stimmt.")}
    {blk("Was würden meine Wunschkunden über mein Foto denken?", "s2_kundin", "Stell dir vor, sie sieht es zum ersten Mal …", "tall")}
    {blk("Ehrlich, was strahlt mein Bild aus? Und was fehlt?", "s2_ehrlich", "Es wirkt … und es fehlt …", "tall")}
    <div class="blk"><p class="q">Mein nächstes Profilfoto</p><p class="hint" style="margin-bottom:2px">Plan es fest ein, dann passiert es auch.</p>
      <div class="cols" style="grid-template-columns:1fr 1fr 1fr;gap:18px">{cell("Wo?", "s2_wo")}{cell("Wann?", "s2_wann")}{cell("Mit wem?", "s2_wer")}</div></div>
    {notes(2)}{rate(2)}"""


def ar_03():
    return f"""{blk("Mein Name auf Instagram", "s3_name", "Name und Thema, zum Beispiel „Lena Berger | Führungscoach“. Maximal 30 Zeichen.")}
    <div class="blk"><p class="q" style="margin-bottom:10px">Meine Bio in drei Zeilen</p>
      <ol class="hooks"><li><b>Zeile 1</b>Ich helfe <i>[Wunschkunden]</i> bei <i>[Problem]</i>, damit <i>[Ergebnis]</i>.</li><li><b>Zeile 2</b>Warum man dir folgen soll, zum Beispiel <i>[was du regelmäßig teilst]</i>.</li><li><b>Zeile 3</b>Wo man mehr von dir erlebt, mit Pfeil auf deinen <i>[Link]</i>.</li></ol>
      <p class="q" style="margin-top:16px">Meine Bio</p><p class="hint">Maximal 150 Zeichen, Leerzeichen und Umbrüche zählen mit.</p>{fld("s3_bio", "xtall")}</div>
    {blk("Wo erlebt man mich außerhalb von Instagram?", "s3_aussen", "Website, Podcast, Newsletter, Guide …", "tall")}
    {notes(3)}{rate(3)}"""


def ar_04():
    parts = [("Wo war ich, und was war mein Schmerzpunkt?", "Damals habe ich …", "s4_schmerz"),
             ("Meine Stunde null", "Der Moment, in dem mir klar wurde …", "s4_stunde"),
             ("Wie bin ich zu meiner Arbeit gekommen?", "Dann habe ich angefangen …", "s4_weg"),
             ("Meine Werte und meine Haltung", "Mir ist wichtig …", "s4_werte"),
             ("Meine Mission heute", "Ich möchte, dass …", "s4_mission")]
    story = "".join(f'<div class="am"><span class="n">{i + 1}</span><div><p class="q">{q}</p><p class="hint">{h}</p>{fld(n, "", True)}</div></div>' for i, (q, h, n) in enumerate(parts))
    return f"""<div class="blk"><p class="q">Vorlage für deinen About-me-Post</p><p class="hint" style="margin-bottom:6px">Fünf Teile, jeder wird eine Seite deines Karussells oder ein Absatz deiner Bildunterschrift.</p>{story}</div>
    <div class="blk"><p class="q">Meine 3 fixierten Beiträge</p><p class="hint" style="margin-bottom:2px">Ganz oben in deinem Profil. Das Erste, was man von dir liest.</p>
      <div class="cols" style="grid-template-columns:1fr 1fr 1fr;gap:18px">{cell("1 Wer ich bin", "s4_fix1", None)}{cell("2 Was ich kann", "s4_fix2")}{cell("3 Was man bei mir buchen kann", "s4_fix3")}</div></div>
    {notes(4)}{rate(4)}"""


def ar_05():
    return f"""{blk("Welches Talking-Head-Reel hat mich zuletzt überzeugt?", "s5_beob", "Was hat die Person gesagt oder getan, dass ich dranbleibe?", "tall")}
    {blk("Eine Meinung, die ich laut sagen würde", "s5_meinung", "Aus meiner Sicht ist es ein No-Go, wenn …", "tall")}
    {plan("Vorlage für dein Reel-Skript", [("1 Erster Satz", "Die ersten 3 Sekunden. Warum soll ich bleiben?"), ("2 Deine Aussage", "Ein Tipp, eine Meinung oder eine Erfahrung."),
                                               ("3 Dein Beispiel", "Eine Situation aus deinem Alltag."), ("4 Call to Action", "Was soll ich jetzt tun?")], "s5_skript",
           "Sprich frei. Schreib dir nur Stichworte auf, kein ganzes Skript.")}
    {notes(5)}{rate(5)}"""


def ar_06():
    return f"""{cols(cell("Das Thema meines nächsten Karussells", "s6_thema", "Es geht um …", "tall"), cell("Welche eigene Erfahrung steckt darin?", "s6_erfahrung", "Das habe ich selbst erlebt …", "tall"), gap=26)}
    {plan("Vorlage für dein Karussell", [("Seite 1", "Der Einstieg. Ein Versprechen, das ich aufklappen will."), ("Seite 2", "Wer du bist und warum du das sagen darfst."),
                                           ("Seite 3 bis 6", "Eine Aussage pro Seite. Groß und kurz."), ("Letzte Seite", "Dein Call to Action.")], "s6_seite",
           "Wenig Text pro Seite. Lieber eine Seite mehr als eine Seite zu voll.")}
    {blk("Auf welcher Seite zeige ich, wer ich bin?", "s6_position", "Seite 2 oder ganz am Ende, und mit welchem Satz?")}
    {voice()}
    {notes(6)}{rate(6)}"""


VOICE = ["Ich hab den Text laut gelesen. Er klingt wie ich, wenn ich rede.", "Da ist ein Satz drin, den nur ich so sagen würde.",
         "Floskeln, die überall stehen könnten, sind raus.", "Ein Beispiel aus meinem echten Alltag ist drin."]


def voice():
    """Sprach-Check: Klingt der Text nach dir oder nach KI?"""
    boxes = "".join(f'<label><span class="cbox" data-field="s6_sprache_{i + 1}" data-type="check"></span>{x}</label>' for i, x in enumerate(VOICE))
    return (f'<div class="blk voice"><p class="q">Klingt das nach dir?</p>'
            f'<p class="txt">Ich merke sofort, wenn ein Text von der KI kommt. Und dann lese ich nicht weiter. Wenn ich aber deinen Vibe spüre, deine Sprache und deine Art, '
            f'bleib ich dran. Nutz KI gern für Ideen. Aber schreib den Text so, wie du sprichst.</p><div class="checks">{boxes}</div></div>')


def ar_07():
    return f"""{plan("Meine nächsten 4 Story-Slides", [("1", "Guten Morgen, was steht heute an?"), ("2", "Ein Einblick in deine Arbeit."), ("3", "Ein Gedanke oder Tipp dazu."),
                                                   ("4", "Eine Frage oder Umfrage an mich.")], "s7_slide", "Ein ganz normaler Tag. Mit Bezug zu deinem Thema.")}
    {cols(cell("Meine interaktive Story", "s7_umfrage", "Welche Frage stelle ich meiner Community?", "tall"), cell("Was zeige ich privat, das zu meinem Thema passt?", "s7_privat", "Mein Alltag, meine Werte …", "tall"), gap=26)}
    <div class="blk"><p class="q">Meine Highlights</p><p class="hint" style="margin-bottom:2px">Sie führen durch dein Profil. Zum Beispiel Start, Über mich, Stimmen, Angebot, Alltag.</p>
      <div class="cols" style="grid-template-columns:repeat(5,1fr);gap:12px">{"".join(fld(f"s7_hl{i}") for i in range(1, 6))}</div></div>
    {notes(7)}{rate(7)}"""


def ar_08():
    return f"""{blk("Mein Angebot in einem Satz", "s8_satz", "Mit mir bekommst du …", "tall")}
    {cols(cell("Für wen ist es genau?", "s8_wer", "Für Frauen, die …", "tall"), cell("Was verändert sich danach?", "s8_ergebnis", "Danach kannst du …", "tall"), gap=26)}
    {cols(cell("Website oder Angebotspost?", "s8_ort", "Ich entscheide mich für …"), cell("Was fehlt da noch?", "s8_fehlt", "Mir fehlt noch …"), gap=26)}
    {blk("Der erste Schritt zu mir", "s8_schritt", "Zum Beispiel ein kostenloses Gespräch oder ein Wort per DM.")}
    {notes(8)}{rate(8)}"""


def ar_09():
    rows = "".join(f'<div class="lk"><span class="n">{i}</span>{fld(f"s9_link{i}")}</div>' for i in range(1, 6))
    return f"""<div class="blk"><p class="q">Was gehört in meinen Link? Und in welcher Reihenfolge?</p><p class="hint" style="margin-bottom:4px">Ganz oben der wichtigste Schritt. Höchstens 5.</p>{rows}</div>
    {checks("Dein Link-Check", ["Der Link funktioniert, auch am Handy.", "Ganz oben steht mein wichtigster Schritt.", "Man sieht mein Gesicht und meinen Namen.",
                                 "Was die Bio verspricht, finde ich im Link.", "Mein Angebot ist mit einem Klick erreichbar.", "Weitere Kanäle stehen weiter unten."], "s9_check")}
    {notes(9)}{rate(9)}"""


# ---------------------------------------------------------------- Die Stationen
def spot_of(sp):
    """Punkt am linken Rand des Spotlights, dort endet die Linie vom Gedanken."""
    if sp[0] == "rect":
        _, x, y, w, h, r = sp
        return x, y + h / 2
    _, cx, cy, r = sp
    return cx - r, cy


STATIONS = [
    dict(n=1, short="Dein Beitrag erreicht mich", title='Dein Beitrag <i>erreicht mich.</i>',
         lead="Bevor ich dein Profil sehe, sehe ich einen Beitrag von dir. Und wenn du nicht regelmäßig postest, weiß ich gar nicht, dass es dich gibt.",
         screen=lambda: feed(LENA), spot=("rect", 4, 156, 268, 394, 12), target=(4, 330),
         do="Ich scrolle durch meinen Feed. Dein Beitrag taucht auf.", think="Moment. Genau das ist mein Thema. Wer ist das?", then="Dann klicke ich.",
         ja=["Dein Gesicht, damit ich dich wiedererkenne.", "3 bis 5 Beiträge pro Woche. So wächst du doppelt so schnell.<sup>2</sup>",
             "Eine erste Zeile, die genau mein Problem trifft.", "Einen klaren Call to Action."],
         nein=["Nur Text auf Farbe, ohne dich.", "Unklar, was du eigentlich machst.", "Kein Hinweis, für wen du da bist.", "Wochenlang nichts, dann drei an einem Tag."],
         ex=ex_01, fact=("38 %<sup>1</sup>", "höher ist die Chance auf Likes, wenn ein Gesicht auf dem Foto ist. Zeig dich also, auch wenn es sich am Anfang komisch anfühlt."),
         src=["Georgia Tech und Yahoo Labs, 1,1 Millionen Instagram-Fotos", "Buffer 2025, 2,1 Millionen Beiträge, im Vergleich zu 1 bis 2 pro Woche"],
         erk='Auf dich aufmerksam werde ich nicht durch dein Profil. <i>Sondern durch die Beiträge, die bei mir auftauchen.</i>', ar=ar_01),

    dict(n=2, short="Dein Profilfoto", title='Dein <i>Profilfoto.</i>',
         lead="Ich tippe auf deinen Namen und lande auf deinem Profil. Das Erste, was ich sehe, ist dein Gesicht. Und bevor ich ein Wort gelesen habe, weiß ich schon, ob du mir sympathisch bist.",
         screen=lambda: profile(LENA), spot=("circle", 52, 128, 45),
         do="Ich lande auf deinem Profil.", think="Die schaut mich an. Die ist mir sympathisch.", then="Dann lese ich weiter.",
         ja=["Dein Gesicht nah dran, nicht aus der Ferne.", "Einen Blick direkt in die Kamera.", "Ein Bild, das zu dir und deinem Vibe passt.", "Hell und scharf, auch wenn es ganz klein ist."],
         nein=["Ein Foto, auf dem ich dich kaum erkenne.", "Verpixelt, zu dunkel oder unscharf.", "Landschaft oder Logo statt Gesicht.", "Ein Gruppenfoto, bei dem ich raten muss."],
         ex=ex_02, fact=("0,1 Sek.<sup>1</sup>", "reichen, um zu entscheiden, ob ein Gesicht vertrauenswürdig wirkt. Wer länger hinschaut, ändert sein Urteil kaum. Man ist sich nur sicherer."),
         src=["Willis und Todorov, Princeton University, Psychological Science 2006"],
         erk='Bevor ich ein Wort von dir lese, <i>entscheidet dein Foto, ob du mir sympathisch bist.</i>', ar=ar_02),

    dict(n=3, short="Deine Bio", title='Deine <i>Bio.</i>',
         lead="Als Nächstes lese ich deine Bio. In wenigen Sekunden will ich verstehen, für wen du da bist, wobei du hilfst und wo ich mehr von dir erlebe.",
         screen=lambda: profile(LENA), spot=("rect", 6, 172, 264, 84, 8),
         do="Ich lese deine Bio.", think="Moment. Das ist ja genau mein Problem.", then="Dann bleibe ich.",
         ja=["Ein Satz, der sagt, wem du wobei hilfst.", "Dein Thema im Namen, damit man dich findet.", "Einen Grund, warum ich dir folgen soll.", "Einen Link, wo ich mehr von dir erlebe."],
         nein=["Deine Ausbildungen und Zertifikate als Liste.", "Leere Worte wie Fülle oder Potenzial.", "Nur Emojis und Schlagworte.", "Keinen Link, nirgends."],
         ex=ex_03, fact=("150", "Zeichen hast du für deine Bio. Leerzeichen und Zeilenumbrüche zählen mit. Jedes Wort muss also sitzen."),
         src=["Instagram-Hilfebereich, Bio zum Profil hinzufügen"],
         erk='Wenn ich nach deiner Bio denke, das ist genau mein Thema, <i>bleibe ich. Wenn nicht, bin ich weg.</i>', ar=ar_03),

    dict(n=4, short="Dein About-me-Post", title='Dein <i>About-me-Post.</i>',
         lead="Ich schaue mir die fixierten Beiträge ganz oben in deinem Profil an. Ich will keinen Lebenslauf lesen. Ich will verstehen, warum genau du mich so gut verstehst.",
         screen=lambda: profile(LENA), spot=("rect", 1, 389, 274, 122, 4),
         do="Ich schaue mir deine fixierten Beiträge an.", think="Wer bist du eigentlich? Und warum verstehst du mich so gut?", then="Dann lese ich deine Geschichte.",
         ja=["Wo du herkommst und was dein Schmerz war.", "Deine Stunde null, als sich alles gedreht hat.", "Wie du zu deiner Arbeit gekommen bist.",
             "Wer du bist, mit Werten und Haltung."],
         nein=["Deinen Lebenslauf in Textform.", "Eine Story, die nirgends hinführt.", "Eine Geschichte ohne Bezug zu deinem Thema.", "Nur Erfolge, keine Tiefpunkte."],
         ex=ex_04, fact=("3", "Beiträge kannst du oben in deinem Profil fixieren. Nutz alle drei. Wer du bist, was du kannst und was man bei dir buchen kann."),
         src=["Instagram, Juni 2022"],
         erk='Dein Business ist die logische Folge deiner eigenen Geschichte. <i>Genau die will ich lesen.</i>', ar=ar_04),

    dict(n=5, short="Dein erstes Talking-Head-Reel", title='Dein erstes <i>Talking-Head-Reel.</i>', title_top=92,
         lead="Nach deinem About-me-Post will ich dich sehen und hören. Ich schaue dein Reel und spüre sofort, ob ich mir vorstellen kann, mit dir zu arbeiten.",
         screen=lambda: reel_screen(LENA), spot=("circle", 138, 256, 84),
         do="Ich schaue dein Reel.", think="Die spricht genau so, wie ich denke.", then="Dann schau ich noch eins.",
         ja=["Dich, wie du sprichst, mit Mimik und Gestik.", "Einen Tipp, eine Erfahrung oder eine Meinung.", "Einen ersten Satz, der mich festhält.",
             "Untertitel, damit ich dich ohne Ton verstehe."],
         nein=["Ein Reel ohne Bezug zu deinem Thema.", "Ein Skript, das du sichtbar abliest.", "Trending Sound, aber keine Aussage.", "Ein Reel, nach dem ich nichts mitnehme."],
         ex=ex_05, fact=("69 %<sup>1</sup>", "schauen Videos unterwegs ohne Ton. Ohne Untertitel verpassen sie, was du sagst."),
         src=["Verizon Media und Publicis Media, Umfrage unter 5.616 Erwachsenen in den USA"],
         erk='Ein Reel zeigt mir deinen Charakter. <i>Das schafft kein Text.</i>', ar=ar_05),

    dict(n=6, short="Dein Karussell", title='Dein <i>Karussell.</i>',
         lead="Dann will ich wissen, ob du Dinge auf den Punkt bringst. Ein Karussell zeigt mir deine Perspektive und warum genau du darüber sprechen kannst.",
         screen=lambda: feed(CAROUSEL), spot=("rect", 4, 156, 268, 394, 12), target=(4, 330),
         do="Ich wische durch dein Karussell.", think="Die weiß, wovon sie redet. Das ist keine Theorie.", then="Dann schau ich in deine Stories.",
         ja=["Wenig Text, eine Aussage pro Seite.", "Deine Erfahrung, in deinen eigenen Worten.", "Wer du bist, auf Seite 2 oder ganz am Ende.", "Einen Call to Action auf der letzten Seite."],
         nein=["Seiten voller Text.", "Inhalte, die ich überall lesen könnte.", "Text, der nach KI klingt statt nach dir.", "Kein Wort dazu, wer du bist."],
         ex=ex_06, fact=("Platz 1<sup>1</sup>", "Karussells holen auf Instagram die meisten Reaktionen, noch vor Reels und einzelnen Bildern."),
         src=["Socialinsider, Instagram Benchmarks 2025"],
         erk='Ich merke sofort, ob hinter deinem Karussell deine Erfahrung steckt. <i>Oder einfach nur ChatGPT.</i>', ar=ar_06),

    dict(n=7, short="Deine Stories", title='Deine <i>Stories.</i>',
         lead="Bevor ich mir dein Angebot anschaue, klicke ich durch deine Stories. Ich will sehen, wie dein Alltag aussieht und ob du denselben Vibe hast wie ich.",
         screen=lambda: story_screen(LENA), spot=("circle", 138, 300, 82),
         do="Ich klicke durch deine Stories.", think="So will ich auch arbeiten. Die ist wie ich.", then="Dann will ich mit dir arbeiten.",
         ja=["4 bis 6 Slides am Tag.", "Deinen Alltag, mit Bezug zu deinem Thema.", "Umfragen, bei denen ich mitmachen kann.", "Highlights, die mich durchs Profil führen."],
         nein=["Nur Urlaubs- und Katzenbilder.", "Zwanzig Slides am Stück.", "Nur Werbung für dein Angebot.", "Nie ein Wort an deine Community."],
         ex=ex_07, fact=None, src=[],
         erk='Ich folge keinem Business. <i>Ich folge einem Menschen, dessen Alltag ich mir selbst wünsche.</i>', ar=ar_07),

    dict(n=8, short="Dein Angebot", title='Dein <i>Angebot.</i>',
         lead="Jetzt bin ich angetan von dir und deinem Thema. Ich will wissen, wie ich mit dir arbeiten kann. Und zwar, ohne lange suchen zu müssen.",
         screen=lambda: offer_screen(LENA), spot=("rect", 6, 120, 264, 216, 12),
         do="Ich schaue, was ich bei dir buchen kann.", think="Das ist genau das, was ich gesucht habe.", then="Dann tippe ich auf deinen Link.",
         ja=["Eine Website oder einen fixierten Angebotspost.", "Was ich bekomme und wie es abläuft.",
             "Ein Video zu deinem Angebot, mit dir im Bild.", "Einen klaren ersten Schritt, wie ich starte."],
         nein=["Eine Preisliste ohne Zusammenhang.", "Verkaufsdruck schon im ersten Satz.", "Ein Angebot, das ich nicht erklären könnte.", "Keinen Hinweis, wie ich starte."],
         ex=ex_08, fact=("1 Satz", "muss reichen, damit ich weiß, was ich bei dir bekomme. Wenn du mehr brauchst, ist dein Angebot noch nicht klar genug."),
         src=[],
         erk='Ich muss das Wort Angebot gar nicht lesen. <i>Ich muss merken, dass du genau das machst, was ich suche.</i>', ar=ar_08),

    dict(n=9, short="Dein Link in der Bio", title='Dein Link <i>in der Bio.</i>',
         lead="Zum Schluss tippe ich auf deinen Link. Ich will mehr über dein Angebot erfahren und schauen, wo ich dich noch finde.",
         screen=lambda: link_screen(LENA), spot=("rect", 20, 252, 236, 52, 26),
         do="Ich tippe auf deinen Link.", think="Ein klarer Schritt. Den mache ich jetzt.", then="Dann buche ich.",
         ja=["Den wichtigsten Schritt ganz oben.", "Deine Website mit deinem Angebot.", "Deinen Guide, Podcast oder Newsletter.", "Deine anderen Kanäle, weiter unten."],
         nein=["Einen toten oder leeren Link.", "Zehn Links ohne Reihenfolge.", "Eine Seite ohne Angebot.", "Einen Link, der nicht zu deiner Bio passt."],
         ex=ex_09, fact=("5<sup>1</sup>", "Links kannst du direkt in deine Bio setzen. Sichtbar ist nur der erste. Mach ihn zu deinem wichtigsten."),
         src=["Meta, April 2023"],
         erk='Der Link ist der Moment, in dem aus Interesse ein Schritt wird. <i>Mach ihn mir leicht.</i>', ar=ar_09),
]

HL_WEAK = ["Urlaub", "2023", "Random", "Food", "Me"]
HL_STRONG = ["Start", "Über mich", "Stimmen", "Angebot", "Alltag"]
