# DESIGN.md · Designsystem der Website Katharina Niesche

Stand 04.12.2026. Die Startseite ist fertig und gilt als Vorlage für alle weiteren Seiten. Die Neubau-Seite ist seit 04.12.2026 fertig, die Umbau-Seite ist am selben Tag aus ihr entstanden und ebenfalls fertig. Die Über-mich-Seite ist seit 05.12.2026 fertig, die Veranstaltungsseite seit 16.12.2026, Impressum, Datenschutz, die 404-Seite und die Seiten rund um die Anmeldung seit 19.12.2026. Jede neue Seite soll genau so aussehen und sich genau so anfühlen. Was hier nicht steht, wird nicht erfunden, sondern erst mit Katharina geklärt.

## 0. Wo alles liegt

| Datei | Inhalt |
|---|---|
| `design/website/index.html` | Die fertige Startseite. Referenz für alles hier. |
| `design/website/neubau.html` | Verkaufsseite Business is Calling · Neubau. Vorlage für die Umbau-Seite. |
| `design/website/umbau.html` | Verkaufsseite Business is Calling · Umbau. Gleiche Bausteine und Reihenfolge wie Neubau, eigene Texte. Die Komplettanalyse ist eine Station im Ablauf zwischen Strategie-Infocall und Fundament. |
| `design/website/ueber-mich.html` | Über mich (fertig seit 05.12.2026). Einstieg, dann die Story als roter Faden in sechs Kapiteln (Bank, Unfall, Pause, Neubau, Umbau, Heute), danach Wofür ich stehe, Überzeugungen, Ziele und Lern mich kennen. |
| `design/website/guide.html` | Free Guide „Warum ich dir folge und buche“ (fertig seit 09.12.2026, Hero mit Notebook, Tablet und Papier seit 13.12.2026). Anmeldung oben, Schmerzpunkte, das gezeichnete Handy, Zahlen, fünf Fragen, Nutzen, Warum von mir, Abschluss mit Anmeldung. |
| `design/website/veranstaltungen.html` | Veranstaltungen (fertig seit 16.12.2026). Hero mit Foto, 01 Deine Tickets (WE ARE WORTHY Retreat als Ticket), 02 Newsletter für neue Termine, 03 Der Vibe, Abschluss. Der Rückblick für die Zeit nach dem Retreat liegt fertig in `design/konzepte/veranstaltungen/5-final.html`. |
| `design/website/impressum.html` | Impressum (fertig seit 19.12.2026). Kopf mit Visitenkarte, darunter Inhaltsverzeichnis und Text. Vorlage auch für die Datenschutzerklärung, siehe Bausteine der Seiten unter Rechtliches. |
| `design/website/datenschutz.html` | Datenschutzerklärung (fertig seit 19.12.2026). Aufbau wie das Impressum, das Verzeichnis ist in fünf Kapitel gegliedert. Der Text ist der alte Wix-Text in Ich- und Du-Form und wird vor dem Launch neu erstellt (`docs/plan.md`, Phase 5). |
| `design/website/404.html` | Seite für Adressen, die es nicht gibt (fertig seit 19.12.2026). Kopf und drei Wege weiter auf einem Bildschirm, siehe Bausteine der 404-Seite. |
| `design/website/postfach.html` | „Schau in dein Postfach“ nach dem Absenden eines Formulars (fertig seit 19.12.2026). Gilt für Guide und Events. Siehe Bausteine der Anmeldeseiten. |
| `design/website/bestaetigt.html` | „Bestätigt, dein Guide ist da“ nach dem Klick in der Bestätigungsmail, mit Download und leisem Link zum Infocall (fertig seit 19.12.2026). |
| `design/website/dabei.html` | „Du bist dabei“, die Bestätigt-Seite für die Event-News (fertig seit 19.12.2026). |
| `design/website/abgemeldet.html` | „Du bist abgemeldet“ nach dem Abmelde-Link in einer Mail (fertig seit 19.12.2026). Gilt für alle. |
| `design/website/downloads/` | Der Guide als PDF (`warum-ich-dir-folge-und-buche.pdf`, Kopie von `design/guide-pdf/runde3/rot.pdf`). |
| `design/website/linktree.html` | Linktree für die Instagram-Bio (fertig seit 16.12.2026). Eigenes Layout ohne Kopfzeile und Footer, siehe Bausteine des Linktree. |
| `design/website/vorlage.html` | Leere Seite mit Kopfzeile, drei Beispielabschnitten und Footer. Startpunkt für jede neue Seite. |
| `design/website/assets/tokens.css` | Einzige Quelle für Farben, Schriften, Abstände und die Bewegungskurve. |
| `design/website/assets/website.css` | Alle Bausteine (Flächen, Typografie, Buttons, Kopfzeile, Hero, Listen, Footer, Selbstcheck usw.). |
| `design/website/assets/website.js` | Gemeinsames Verhalten: Handy-Menü, Aufklappmenü, Einblenden beim Scrollen, Pause für das Laufband, Aufleuchten der Brand-Villa. Dazu die Bausteine der Angebotsseiten (Scroll-Bühnen, Fragen, Waage, Telefon), die nur laufen, wenn eine Seite sie hat. |
| `design/website/assets/selbstcheck.js` | Der Selbstcheck mit allen Fragen und Rückmeldungen (nur Startseite). |
| `design/website/img/` | Fotos von Katharina, Retreat-Foto und Podcast-Cover. |
| `design/website/icons/` | Favicon aus dem Monogramm (seit 21.12.2026): Burgundy-Fläche, Monogramm KN mit feiner Linie in Creme. Die feine Linie bleibt in jeder Größe so fein wie im Monogramm (Katharinas Wahl, die kräftigere Fassung wirkte zu gequetscht). 16, 32 und 48 Pixel für den Browser-Tab, `apple-touch-icon.png` (180) für den Handy-Homescreen und `icon-512.png` für alles Große. Erzeugt mit `design/konzepte/wortmarke/favicon.html`. |

Jede Seite lädt im `<head>` genau diese Zeilen und sonst kein eigenes CSS:

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:wght@300;400;600&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+Display:ital,wght@1,300&text=Katharina&display=block">
<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="icons/favicon-16.png">
<link rel="icon" type="image/png" sizes="48x48" href="icons/favicon-48.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="stylesheet" href="assets/tokens.css">
<link rel="stylesheet" href="assets/website.css">
<script src="assets/website.js" defer></script>
```

Vorschau mit dem Server `website` aus `.claude/launch.json`, die Startseite liegt dann unter `http://localhost:5175/website/`.

`design/konzepte/` ist das Archiv der Entwurfsrunden. Von dort wird nichts mehr übernommen.

Für den späteren Umbau nach Astro gilt dasselbe. `tokens.css` und `website.css` werden als globale Styles übernommen, Kopfzeile, Footer und Bausteine werden zu Komponenten mit genau diesem Markup.

## 1. Farben

Alle Werte stehen in `tokens.css`. Andere Farben gibt es nicht. Schwarz und Weiß kommen nie vor.

| Name | Hex | Wofür |
|---|---|---|
| Aubergine | `#2D1330` | Hauptgrund der Seite, Kopfzeile, Hero. Text und Buttons auf hellen Flächen. |
| Burgundy | `#5E1328` | Zweite dunkle Fläche (Laufband, Wege, Veranstaltungen). Akzentfarbe auf hellen Flächen. Farbschatten über dem Veranstaltungsfoto. |
| Butter | `#F4E3A1` | Akzent auf dunklen Flächen (Labels, hervorgehobene Wörter, Ziffern, Linien). Hauptbutton auf dunklen Flächen. Gelbe Fläche für den Abschluss und die mittlere Wege-Karte. |
| Sand | `#F7EBC4` | Fließtext auf dunklen Flächen, Menüpunkte. |
| Creme | `#FBF4E6` | Überschriften und Logo auf dunklen Flächen. Hover-Farbe der Butter-Buttons. Nie als ganze Fläche. |
| Eierschale | `#F1E8D8` | Helle Fläche. Ersetzt Creme, weil sie weniger blendet. |
| Nacht | `#1F0B21` | Nur der Footer. |
| Pflaume | `#3B1940` | Nur Platzhalter hinter Fotos, solange sie laden. |

Abgeleitete Werte, die nur über die Flächenklassen gesetzt werden:

| Wert | Wofür |
|---|---|
| `#3A2240` | Fließtext auf Eierschale |
| `#5E4A55` | leise Texte auf hellen Flächen |
| `#D2BFCA` | leise Texte auf Aubergine und Nacht |
| `#EBD3D8` | leise Texte auf Burgundy |
| `rgba(244, 227, 161, .22)` | feine Linien auf dunklen Flächen |
| `rgba(45, 19, 48, .16)` | feine Linien auf Eierschale |
| `rgba(45, 19, 48, .17)` | feine Linien auf Butter |
| `rgba(244, 227, 161, .14)` | Linie unter der Kopfzeile |
| `rgba(244, 227, 161, .55)` | Rahmen der Infocall-Zeile |
| `rgba(244, 227, 161, .4)` | Rahmen des Pausenknopfs im Laufband |

### Flächenklassen

Jeder Abschnitt bekommt `class="s s-…"`. Die Fläche setzt Hintergrund, Textfarbe, Überschriftenfarbe, Akzent, leise Farbe, Linienfarbe und Buttonfarben für alles darin. Farben werden nie direkt an Elemente geschrieben, sondern immer über diese Variablen genommen (`var(--fg)`, `var(--text)`, `var(--accent)`, `var(--muted)`, `var(--line)`).

| Klasse | Hintergrund | Überschrift `--fg` | Fließtext `--text` | Akzent `--accent` | Button (Grund, Schrift, Hover) |
|---|---|---|---|---|---|
| `s-aub` | Aubergine | Creme | Sand | Butter | Butter, Aubergine, Creme |
| `s-bur` | Burgundy | Creme | Sand | Butter | Butter, Aubergine, Creme |
| `s-nacht` | Nacht | Creme | Sand | Butter | Butter, Aubergine, Creme |
| `s-egg` | Eierschale | Aubergine | `#3A2240` | Burgundy | Aubergine, Butter, Burgundy |
| `s-but` | Butter | Aubergine | Aubergine | Burgundy | Aubergine, Butter, Burgundy |

## 2. Schriften

Zwei Schriften, beide von Google Fonts. Gloock für Überschriften, Zahlen und Zitate (`var(--serif)`), immer im Gewicht 400. Poppins für Fließtext, Labels, Buttons und Navigation (`var(--sans)`), in 300, 400 und 600.

Eine dritte Schrift gibt es nur in der Wortmarke: Noto Serif Display kursiv 300 für „Katharina“. Sie wird nur mit genau diesen Buchstaben geladen (`text=Katharina`) und kommt sonst nirgends vor.

Gloock hat keine echte Kursive. Ein Teil der Überschrift wird mit `<i>` hervorgehoben und erscheint dann aufrecht in der Akzentfarbe. Das ist das typische Muster jeder Überschrift. Erster Teil in Überschriftenfarbe, zweiter Teil in Akzentfarbe.

```html
<h2 class="h2">Coaching ist deine Berufung. <i>Jetzt soll es auch dein Beruf werden.</i></h2>
```

| Rolle | Klasse | Schrift | Größe | Zeilenabstand | Buchstabenabstand | Sonstiges |
|---|---|---|---|---|---|---|
| H1 im Hero | `.h-hero` | Gloock 400 | `clamp(46px, 6.2vw, 96px)` | .98 | -1px | Zeilen einzeln in `<span class="ln"><span>…</span></span>`, ab 900px bricht keine davon um |
| H2 Abschnitt | `.h2` | Gloock 400 | `clamp(36px, 4.8vw, 66px)` | 1.04 | normal | im Wege-Abschnitt `clamp(34px, 3.8vw, 54px)` |
| H2 Abschluss | `.closing h2` | Gloock 400 | `clamp(40px, 6vw, 80px)` | 1.02 | normal | max. 16 Zeichen breit, zentriert |
| Großer Satz | `.big` | Gloock 400 | `clamp(34px, 4vw, 56px)` | 1.1 | normal | statt H2, wenn der Satz eine Aussage ist (Über mich) |
| H3 Frage | `.sc-title` | Gloock 400 | `clamp(30px, 3.4vw, 48px)` | 1.1 | normal | |
| H3 Empfehlung | `.sc-verdict` | Gloock 400 | `clamp(30px, 3.2vw, 46px)` | 1.1 | normal | |
| H3 Karte | `.card2 h3` | Gloock 400 | `clamp(21px, 1.7vw, 25px)` | 1.14 | normal | |
| H3 Infocall | `.call2 h3` | Gloock 400 | `clamp(22px, 2vw, 28px)` | 1.12 | normal | |
| Listentitel | `.mirror strong` | Gloock 400 | `clamp(22px, 2vw, 26px)` | 1.2 | normal | |
| Zitat | `.quote` | Gloock 400 | `clamp(20px, 1.8vw, 24px)` | 1.42 | normal | Akzentfarbe |
| Fließtext | `body` | Poppins 300 | 17px | 1.75 | normal | Farbe `--text` |
| Einleitung | `.lead` | Poppins 300 | 18px | 1.75 | normal | |
| Fett | `b`, `strong` | Poppins 600 | | | | |
| Label mit Nummer | `.kicker` | Poppins 600 | 12px | 1.4 | 2.5px | Großbuchstaben, Akzentfarbe |
| Kleines Label | `.tag` | Poppins 600 | 11px | 1.4 | 2.5px | Großbuchstaben, Akzentfarbe |
| Button | `.btn` | Poppins 600 | 12px | 1 | 2.2px | Großbuchstaben |
| Textlink | `.link` | Poppins 600 | 12px | 1.2 | 2.2px | Großbuchstaben, Akzentfarbe |
| Navigation | `.nav a` | Poppins 400 | 14px | 1 | 1.2px | Großbuchstaben, Sand |

Überschriften haben `text-wrap: balance`, Absätze `text-wrap: pretty`. Keine Unterstreichungen außer der feinen Linie unter Textlinks.

## 3. Abstände, Ränder und Raster

| Token | Wert | Wofür |
|---|---|---|
| `--pad-x` | `clamp(20px, 5.6vw, 80px)` | Seitenrand links und rechts in `.wrap` |
| `--pad-y` | `clamp(88px, 10vw, 140px)` | Abstand oben und unten in `.section` |
| `--max` | `1440px` | maximale Breite von `.wrap` (inklusive Rand) |
| `--head` | `84px` | Höhe der Kopfzeile |
| `--ease` | `cubic-bezier(.2, .7, .2, 1)` | Kurve für jede Bewegung |

- Jeder Abschnitt ist `<section class="section s s-…">` mit genau einem `<div class="wrap">` darin. So sind linke und rechte Kante überall gleich.
- `.full` lässt einen Abschnitt am Desktop (ab 900px) genau einen Bildschirm unter der Kopfzeile füllen und zentriert den Inhalt senkrecht. Alle Hauptabschnitte der Startseite nutzen das, außer Veranstaltungen (eigene Höhe), Podcast und Abschluss.
- `.stack` stapelt Label, Überschrift und Text mit 24px Abstand. `.stack-26` und `.stack-28` für 26 und 28px.
- `.section-head` setzt 48px Abstand unter den Kopf eines Abschnitts, `.section-head-lg` 56px. `.measure` begrenzt ihn auf 860px, `.narrow` eine Überschrift auf 20 Zeichen.
- Zweispaltiges Raster ab 900px mit `.split` und einer Aufteilung. `.split-5-6` (links 5, rechts 6, senkrecht mittig), `.split-6-5` (unten bündig), `.split-4-7` (schmale Spalte links), `.split-even` (zwei gleich breite Spalten, oben bündig, z. B. Für dich und Nicht für dich). Spaltenabstand `clamp(40px, 6vw, 88px)`. Darunter stehen die Spalten untereinander.
- `.gap-top` setzt `clamp(72px, 9vw, 120px)` Abstand nach oben, wenn ein Abschnitt einen zweiten Block bekommt (z. B. Zusammenarbeit unter Warum ich, Infocall-Zeile unter der Brand-Villa).
- Abstände zwischen Buttons und Links in `.actions` sind 16px senkrecht und 28px waagerecht.
- Breakpoints sind 700px, 760px, 900px, 1000px, 1040px und 1100px (siehe Abschnitt 6).

## 4. Bausteine

### Kopfzeile

Fest oben (sticky), Aubergine, 84px hoch, feine Butter-Linie darunter. Links die Wortmarke (siehe unten), rechts die Navigation in Großbuchstaben. Der letzte Punkt `Infocall` ist ein Butter-Button (`.cta`). Unter 1040px wird daraus der Knopf `Menü` mit drei Strichen, das Menü klappt als Liste mit feinen Linien darunter auf.

**Aufklappmenü** (`.nav-drop`, freigegeben am 02.12.2026). „1:1 Mentoring“ (seit 04.12.2026, vorher „Business is Calling“) ist ein Knopf und führt selbst nirgendwohin. Er öffnet bei Maus darüber, Klick oder Tastatur ein Feld mit Neubau und Umbau, Escape oder ein Klick daneben schließt es. Das Feld ist Aubergine mit feiner Butter-Linie als Rand, also keine helle Box. Jeder Eintrag zeigt den Namen („Business is Calling Neubau“, „Business is Calling Umbau“) im Stil der Navigation und darunter einen kurzen Satz in der leisen Farbe (Poppins 300, 14px), getrennt durch eine feine Linie. Die Sätze sortieren nach dem Startpunkt: „Ready, dein Coaching-Business zu starten?“ und „Ready, dein bestehendes Business zu schärfen?“. Das Feld ist 400px breit, damit jeder Satz in eine Zeile passt. Unter 1040px steht „1:1 Mentoring“ als Überschrift im Handy-Menü, Neubau und Umbau stehen eingerückt darunter und sind immer offen. Der Button rechts heißt „Strategie-Infocall“.

```html
<header class="header">
  <div class="wrap">
    <a class="logo" href="index.html"><svg class="wordmark" …>…</svg></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav"><span aria-hidden="true"></span>Menü</button>
    <nav class="nav" id="nav" aria-label="Hauptnavigation"><div class="nav-drop"><button class="nav-drop-btn" type="button" aria-expanded="false" aria-controls="nav-angebote">Business is Calling</button><div class="nav-drop-panel" id="nav-angebote"><a href="neubau.html">Neubau · 6 Monate<small>Du startest ganz neu.</small></a><a href="index.html#wege">Umbau · 4 Monate<small>Dein Angebot steht. Jetzt schärfen wir es für zahlende Kunden.</small></a></div></div><a href="#">Free Guide</a><a href="#">Über mich</a><a href="#">Veranstaltungen</a><a class="cta" href="#">Infocall</a></nav>
  </div>
</header>
```

### Wortmarke

Seit 21.12.2026 steht in Kopfzeile und Footer die Wortmarke 8i aus `design/konzepte/wortmarke/` (Runde 6) als SVG direkt im HTML (`.wordmark`): „Katharina“ in Noto Serif Display kursiv, darunter rechtsbündig NIESCHE in Gloock, links davon eine feine Butter-Linie (`.wordmark-line`) auf Höhe der Oberkante von NIESCHE und BUSINESS MENTORIN in Poppins 400 auf derselben Grundlinie wie NIESCHE. Linie und Unterzeile sind genau so breit wie der Platz links von NIESCHE. Farben (gewählt am 21.12.2026, Fassung 3 aus `design/konzepte/kopfzeile/`): „Katharina“ (`.wordmark-vorname`) und die Linie in Butter, NIESCHE und BUSINESS MENTORIN in Sand wie die Menüpunkte. Das wirkt weicher als Creme, das neben dem Menü zu hart war. Kopfzeile bleibt Aubergine, Footer Nacht. Das vollständige SVG steht in `vorlage.html` und ist auf jeder Seite gleich, an den Zahlen darin wird nichts geändert.

| Ort | Klasse | Breite |
|---|---|---|
| Kopfzeile | `.logo .wordmark` | 212px, bis 760px Breite 196px |
| Footer | `.footer-mark .wordmark` | `clamp(260px, 32vw, 420px)` |

Die Unterzeile bleibt auch in der Kopfzeile stehen. Ohne sie hängt die Linie allein über NIESCHE.

### Hero

Großes Foto von Katharina rechts (58% Breite), Aubergine läuft von links als Verlauf über das Foto. Links Label, H1 in drei Zeilen (letzte Zeile in Akzentfarbe), Einleitung (max. 520px), dann ein Button und ein leiser Textlink. Beim Laden kommen die Inhalte nacheinander, das Foto zoomt leicht zurück und die H1 steigt Zeile für Zeile auf. Der Bildausschnitt wird pro Foto mit `style="object-position:…"` gesetzt.

```html
<section class="hero s s-aub" id="start">
  <div class="hero-photo"><img src="img/portrait-garten.jpg" alt="…" width="962" height="1800" style="object-position:50% 22%" fetchpriority="high"></div>
  <div class="wrap">
    <div class="hero-text" data-enter>
      <p class="kicker"><span class="line"></span><span>Business-Mentorin für Coaches</span></p>
      <h1 class="h-hero"><span class="ln"><span>Erste Zeile</span></span><span class="ln"><span>Zweite Zeile.</span></span><span class="ln"><span><i>Akzentzeile.</i></span></span></h1>
      <p class="lead">Ein bis zwei Sätze, für wen und wofür.</p>
      <div class="actions"><a class="btn" href="#">Hauptaktion</a><a class="link link-quiet" href="#">Zweite Aktion</a></div>
    </div>
  </div>
</section>
```

### Laufband

Direkt unter dem Hero auf Burgundy. Wörter in Gloock, Butter, `clamp(22px, 2.4vw, 32px)`, getrennt durch ✦, laufen in 36 Sekunden einmal durch. Bei Hover hält es an, rechts sitzt ein Knopf `Pause`. Die Wortgruppe steht viermal hintereinander im Track, damit es nahtlos läuft.

```html
<div class="marquee s s-bur" id="laufband" aria-label="Deine Story, deine Haltung, dein Vibe, deine Personal Brand">
  <div class="marquee-track" aria-hidden="true"><span>Deine Story</span><span>Deine Haltung</span><span>Dein Vibe</span><span>Deine Personal Brand</span><!-- noch dreimal wiederholen --></div>
  <button class="marquee-btn" type="button" data-marquee-toggle aria-controls="laufband" aria-pressed="false">Pause</button>
</div>
```

### Abschnitts-Label mit Nummer und Linie

Über jeder H2 steht ein Label mit zweistelliger Nummer, einer 48px langen feinen Linie und dem Namen des Abschnitts. Die Nummern laufen auf einer Seite von 01 aufwärts. Im Hero steht nur Linie und Text, ohne Nummer.

```html
<p class="kicker"><span>03</span><span class="line"></span><span>Dein Weg</span></p>
```

### Listen mit feinen Linien und Nummern

Inhalte stehen direkt auf der Fläche und werden nur durch feine Linien (`var(--line)`), Ziffern und Weißraum gegliedert. Mit `data-stagger` blenden die Punkte beim Scrollen nacheinander ein.

- **Aussagen** `.pain`: Liste ohne Ziffern, Linie über jedem Punkt und unter dem letzten, Poppins 300 `clamp(18px, 1.45vw, 21px)`.
- **Ergebnisse** `.results`: große Ziffern (01, 02 …) in Gloock `clamp(44px, 4.4vw, 60px)` in Akzentfarbe, Text darunter, Linie darüber. Eine Spalte, ab 700px zwei, ab 1100px drei.
- **Nummerierte Punkte** `.mirror`: Ziffer links (Gloock 40px), rechts Titel in Gloock und Text. Ab 900px zwei Spalten.
- **Schritte auf einer Linie** `.plan`: sechs Punkte auf einer waagerechten Linie, die sich beim Scrollen in Butter füllt. Unter 900px zwei Spalten ohne Linie.
- **Folgen mit Bild** `.episodes`: Bild 16:9 links, rechts kleines Label und Titel in Gloock, Linie unter jeder Zeile.
- **Punkte in Karten** `.card2 li`: ✦ als Aufzählungszeichen in Akzentfarbe, Linie über jedem Punkt.

```html
<ol class="results" data-stagger><li><b>01</b><p>Text.</p></li><li><b>02</b><p>Text.</p></li></ol>

<ol class="mirror" data-stagger><li><span aria-hidden="true">1</span><strong>Titel</strong><p>Text.</p></li></ol>
```

### Brand-Villa als Zeichnung

Freigegeben am 02.12.2026 für die Angebotsseiten (Neubau, später Umbau). Links eine Strichzeichnung der Villa als SVG direkt im HTML, rechts die Liste der sechs Stockwerke (`.villa-list`) mit Label, Name in Gloock, Frage in Akzentfarbe und einem Satz. Unter 900px steht die Zeichnung über der Liste.

- Feine Linien in Butter (60 % Deckkraft) auf dunkler Fläche, keine Füllungen, keine Farben außer Butter.
- Stockwerke im Bild: Fundament ist der Sockel, Empfang die Eingangstür, Wohnzimmer und Salon die Fenster links und rechts im Erdgeschoss, Balkon der Balkon oben in der Mitte, Dach das Dach. Fundament und Dach tragen ihren Namen als kleines Label, die Räume die Ziffern 1 bis 4 in Gloock im Kreis.
- Jede Stelle hat `data-zone`, der passende Listenpunkt dieselbe. Maus darüber oder Klick lässt beide aufleuchten (Linien in voller Butter, leichte Butter-Füllung, Name in Akzentfarbe). Alle Texte sind immer sichtbar.
- Mit `data-watch` zeichnet sich die Villa beim Scrollen einmal auf, vom Fundament bis zum Dach (`--d` an jeder Gruppe gibt die Reihenfolge vor, jede Linie hat `pathLength="1"`). Bei reduzierter Bewegung steht sie sofort fertig da.
- Markup in `design/website/neubau.html`, Abschnitt `#villa`.

Die Belegung der Stockwerke steht in `CONTEXT.md`. Auf der Startseite zeigt `.plan` dieselben Stockwerke als Schritte auf einer Linie.

### Buttons mit Pfeil

Rechteckig ohne Rundung, 54px hoch, 32px Innenabstand, Großbuchstaben, nach dem Text automatisch ein Pfeil →. Bei Hover wechselt der Grund (Butter wird Creme, Aubergine wird Burgundy) und der Pfeil rückt 4px nach rechts. Beim Klick sinkt der Button 1px. Die Farbe kommt immer von der Fläche, es gibt nur diese eine Button-Art. Neben einem Button steht eine zweite Aktion immer als Textlink, nie als zweiter Button.

```html
<a class="btn" href="#">Strategie-Infocall buchen</a>
```

### Textlinks

Großbuchstaben in Akzentfarbe mit Pfeil und feiner Linie darunter. Bei Hover zieht sich die Linie auf ein Drittel zusammen und der Pfeil rückt nach rechts. `.link-quiet` nimmt statt der Akzentfarbe die Textfarbe, für die zweite Aktion neben einem Button. Mehrere Links nebeneinander stehen in `.actions.actions-links`.

```html
<a class="link" href="#">Meine ganze Story</a>
<a class="link link-quiet" href="#">Strategie-Infocall buchen</a>
```

Links auf andere Websites öffnen immer in einem neuen Tab (`target="_blank" rel="noopener"`), das gilt für alle Links, auch Buttons, Icons und Footer. Eigene Seiten öffnen im selben Tab (seit 23.12.2026).

### Bildflächen

- Fotos haben nie Rahmen, Rundungen oder Bildunterschriften.
- `.pic` ist ein Rahmen ohne Rand mit Pflaume als Platzhalter. Das Foto füllt ihn ganz aus und zoomt bei Hover leicht auf (1.025). In Über mich steht es im Format 4:5 neben dem Text (`.about`, Text 7 Teile, Foto 5 Teile).
- Hero-Foto, siehe Hero.
- Foto über die ganze Breite (`.events`) mit Farbschatten in der Farbe der Fläche von links und unten, Text links darauf, max. 640px breit.
- Jedes Foto bekommt `width`, `height`, einen beschreibenden `alt`-Text und außer im Hero `loading="lazy"`.

```html
<div class="wrap about">
  <div class="stack stack-28 reveal">…Text…</div>
  <div class="pic reveal"><img src="img/portrait-kaffee.jpg" alt="…" width="742" height="1258" loading="lazy" style="object-position:50% 30%"></div>
</div>
```

### Zitate und große Sätze

Ein Zitat oder ein persönlicher Satz steht als `.quote` in Gloock in Akzentfarbe, ohne Anführungszeichen, ohne Box und ohne Linie. Ein großer Einzelsatz an Stelle einer H2 steht als `.big`.

```html
<p class="big">Ich habe fast jeden Fehler gemacht. <i class="accent">Deshalb weiß ich, was bucht.</i></p>
<p class="quote">Mein eigenes Business habe ich inzwischen komplett umgebaut.</p>
```

### Karten im roten Rahmen (Die drei Wege)

Einzige Ausnahme von der Regel ohne helle Boxen. Drei Karten nebeneinander auf Burgundy in Eierschale, Butter und Aubergine. Am Desktop geht die Karte unter der Maus auf (wird fast dreimal so breit und zeigt Text und Button), die anderen zeigen dann nur Ziffer und Überschrift. Darunter die Infocall-Zeile `.call2` mit feiner Butter-Linie als Rahmen. Markup siehe `design/website/index.html`, Abschnitt `#wege`.

### Abschluss

Butter-Fläche, zentriert, große H2, optional ein Absatz `.promise`, darunter der Button. Steht auf jeder Seite direkt vor dem Footer. Ausnahme sind die Seiten unter Rechtliches (Impressum, Datenschutz), die 404-Seite und die Anmeldeseiten, sie haben keinen Abschluss.

```html
<section class="section s s-but">
  <div class="wrap closing reveal">
    <h2>Aus „irgendwann kündige ich“ <i>wird ein Datum.</i></h2>
    <p class="promise">Ein bis drei Sätze.</p>
    <a class="btn" href="#">Strategie-Infocall buchen</a>
  </div>
</section>
```

**Abschluss mit klingelndem Telefon** (Angebotsseiten, freigegeben am 04.12.2026): Links ein altes Telefon mit Wählscheibe als Strichzeichnung, gezeichnet wie die Brand-Villa (feine Linien in `--fg`, keine Flächen außer der Wählscheibe in `--bg`). Nur der Griff des Hörers, die Ziffern und die Klingelbögen sind in Akzentfarbe (auf Butter also Burgundy). Rechts der Text mittig in seiner Spalte, unter dem Button die Zeile „Kostenlos · Unverbindlich · 45 Minuten · Zoom“ (`.closing-cta`). Sobald das Telefon zu großen Teilen zu sehen ist, zeichnet es sich Teil für Teil auf. Danach klingelt es immer wieder zweimal kurz mit Pause, der Hörer klappert auf der Gabel. Bei reduzierter Bewegung steht es still da. Unter 900px steht das Telefon über dem Text. Markup in `design/website/neubau.html`.

### Bausteine der Angebotsseiten (Neubau, später Umbau)

Freigegeben am 04.12.2026 mit der Neubau-Seite. Markup in `design/website/neubau.html`, Styles im letzten Teil von `website.css`, Verhalten im zweiten Teil von `website.js`. Die Umbau-Seite übernimmt diese Bausteine.

- **Bildschirm-Abschnitt** `.fit`: wie `.full`, aber Abstände und Schriften wachsen mit der Bildschirmhöhe (`svh`). Großer Bildschirm luftig, kleiner Laptop kompakt, alles passt ab 1280×720 auf einen Bildschirm. Jeder Abschnitt der Angebotsseite nutzt das.
- **Hero „Bühne“** `.h1-stage`: Foto über die ganze Fläche, Burgundy läuft von links und unten als Verlauf hinein, Text unten links. Fläche `s-bur`. Unter 900px steht das Foto oben und der Text schiebt sich darüber.
- **Schmerzpunkte mit Überleitung** `.pain-turn`: unter der `.pain`-Liste ein Satz in Gloock über die ganze Breite („Girl, …“), davor eine kurze Linie in Akzentfarbe, rechts ein Pfeil ↓ ohne Kreis. Der Pfeil ist ein Link mit `data-jump` und gleitet langsam (1,6 Sekunden) zum nächsten Abschnitt.
- **Aussagen „… in 6 Monaten“** `.zs.zs-list`: Liste in Poppins 300 mit feinen Linien, jede Aussage beginnt mit „…“ in Akzentfarbe.
- **Karteikasten** `.z3.z3-plus` mit `data-steps`: links Überschrift und Aussagen, rechts eine Kiste in Burgundy mit Butter-Kante, Schild „Positionierungen“ und Innenwand in Aubergine. Darin stecken Karteikarten `.kk` (abgerundet, je eine Fläche `s-but`, `s-aub` oder `s-bur`, Bereich in Gloock, Pitch in Poppins, Angebot unten mit feiner Linie). Jede Karte hat oben einen Reiter mit ihrem Bereich (`data-area`). Der Abschnitt bleibt beim Scrollen stehen, und alle halbe Bildschirmhöhe wird die nächste Karte herausgezogen. Am Handy und bei reduzierter Bewegung liegen die Karten untereinander.
- **Villa-Übergang „Neu geschrieben“** `.vx` mit `data-vx`: Brand-Villa und Die Zusammenarbeit teilen sich eine stehende Bühne, das Haus gibt es nur einmal. Beim Scrollen löscht sich die Überschrift von 03 Buchstabe für Buchstabe (mit blinkendem Strich), die von 04 wird getippt, die Nummer springt von 03 auf 04 und die Fläche wechselt von Burgundy zu Aubergine. Danach läuft rechts die Zusammenarbeit als Linie mit Punkten (`.tl`) durch. Das passende Stockwerk leuchtet im Haus auf. Am Ende steht der letzte Link „Strategie-Infocall buchen“ unten auf einer Linie mit dem Fundament, und der letzte Punkt füllt sich. Am Handy stehen beide Abschnitte untereinander, der zweite auf Aubergine. Eine Station kann über der großen Aussage eine kleine Vorzeile haben (`.tl-pre`, Poppins 600 in Akzentfarbe), z. B. beim Umbau „Jetzt steht nicht nur dein Business.“ über „Sondern auch du als Personal Brand.“
- **Warum ich** `.ich-story.ich-short`: Geschichte mit fetten Schlagwörtern (`<b>`), damit man sich durch den Text hangeln kann, Zitat darunter, Foto rechts im Hochformat.
- **Nummerierte Punkte mit Schlusssatz** `.proof-para`: unter `.mirror` ein Satz in Gloock in Akzentfarbe, darunter ein dünner Satz in Poppins 300.
- **Passt das zu dir?** `.ck` mit `data-check`: links Haken für „Für dich, wenn …“, rechts für „Nicht für dich, wenn …“, in der Mitte eine Waage als Strichzeichnung, die mit jedem Haken kippt und eine Tendenz anzeigt. Die Haken bleiben nur auf der Seite und werden nirgends gespeichert oder verschickt. `data-ck-name` nennt das Angebot der Seite, `data-ck-other` das andere Angebot. Ein Haken mit `data-ck-switch` schickt zum anderen Angebot und zeigt den Link `data-ck-switch-link`.
- **Investment** in `#investment`: fette Punkte in Akzentfarbe, Preis groß als `.big`, „inkl. MwSt.“ halb so groß (`.price-note`), Ratenzahlung leise darunter, dann der Button.
- **Darüberschieben** `.ff` mit `data-ff`: Investment (`.ff-a`, Burgundy) und Fragen (`.ff-b`, Aubergine) liegen auf einer stehenden Bühne. Sie bleibt kurz stehen, dann schiebt sich die Fragen-Fläche mit runden Ecken oben und einem weichen Schatten von unten darüber, Investment tritt leicht zurück. Am Handy stehen beide untereinander.
- **Fragen mit Foto** `.fq.fq-photo` mit `data-faq`: links Überschrift und darunter ein Foto bis zum unteren Rand, rechts nummerierte Fragen (Ziffer in Gloock, Akzentfarbe) mit Pfeil ↓, der sich beim Öffnen dreht. Immer nur eine Antwort ist offen. Die angeklickte Frage bleibt genau unter der Maus und die Antwort öffnet sich nach unten, so kann man mit einem zweiten Klick an derselben Stelle wieder schließen. Darunter eine leise Zeile statt Button („Deine Frage ist nicht dabei? Stell sie mir im Strategie-Infocall.“).
- **Abschluss mit klingelndem Telefon** `.tel` mit `data-tel`: siehe Abschluss.

### Bausteine der Über-mich-Seite

Freigegeben am 05.12.2026. Markup in `design/website/ueber-mich.html`, Styles im Teil „Über mich“ am Ende von `website.css`, Verhalten im letzten Teil von `website.js`. Alle Klassen beginnen mit `um-`.

- **Einstieg** `.um-hero`: kein großes Foto mit Verlauf (das haben Startseite und Angebotsseiten). Text links, rechts ein Porträt im Hochformat mit einer feinen Butter-Linie als versetztem Rahmen (`.um-frame`), leicht vom rechten Rand abgerückt. In der Mitte unten beginnt der Faden (`.um-thread`): eine Linie mit leuchtendem Punkt, die sich beim Laden nach unten zeichnet und direkt in „Meine Story“ führt. Fläche `s-aub`.
- **Story als roter Faden** `.um-story` mit `.um-track` und `data-faden`: oben mittig die Einleitung (`.um-intro`, Label, H2, Text, Überleitung „Aber fangen wir vorne an.“ mit Pfeil). Darunter eine Linie in der Mitte, die Kapitel stehen abwechselnd links und rechts davon (`.um-left`, `.um-right`), Text und Foto im Hochformat. Am Punkt steht nichts, die Nummer steht im Label des Kapitels.
- **Leuchten der Linie**: Die Linie füllt sich beim Scrollen bis etwas über der Bildschirmmitte. Nur ihre Spitze leuchtet kurz und hell (`.um-spark`), es gibt keinen wandernden Lichtpunkt. Erreicht die Linie einen Punkt (`.um-dot`), füllt er sich in Butter, leuchtet und sendet einmal einen Ring aus. Die Punkte bleiben gefüllt.
- **Der Unfall** `.um-wide`: Foto im Querformat links, Text rechts über die Linie hinweg, damit das Kapitel auf einen Bildschirm passt. Der Punkt sitzt über dem Text, damit Lichtschein und Ring ganz zu sehen sind. Die Frage wird getippt (`.um-type` mit `data-type`). Der ganze Satz steht von Anfang an da, nur die noch nicht getippten Buchstaben sind unsichtbar, so springt nichts. Am Laptop steht die Frage auf einer Zeile.
- Am Laptop passt jedes Kapitel auf einen Bildschirm. Der Neubau hat dafür eine etwas kompaktere Liste.
- **07 Wofür ich stehe**: `.mirror` neben der Überschrift (`.split-4-7`), ohne Einleitungssatz. Jeder Wert heißt „… statt …“, der zweite Teil in Akzentfarbe.
- **08 Überzeugungen** `.um-beliefs`: nur das Label, keine Überschrift. Die Sätze stehen mittig untereinander in Gloock, dazwischen ein ✦, der zweite Teil in Akzentfarbe.
- **09 Ziele** `.um-ziele`: drei Spalten mit Bild 3:2, darunter groß eine Zahl oder ein Wort in Akzentfarbe, dann der Satz. Die 100 zählt hoch, sobald sie ins Bild kommt (`data-count`). Die Bilder sind mit KI erstellt und als solche ausgewiesen.
- **10 Lern mich kennen** `.um-kennen`: Podcast, Instagram und Retreat in drei Spalten mit feiner Linie darüber, jeweils Label, Name in Gloock, ein Satz und ein Textlink.

### Bausteine der Free-Guide-Seite

Freigegeben am 09.12.2026. Markup in `design/website/guide.html`, Styles in den Teilen „Free Guide“ von `website.css` (Präfixe `gd-`, `hd-`, `gq-`), Verhalten im letzten Teil von `website.js`. Die Entwürfe liegen in `design/konzepte/archiv-free-guide/`.

- **Hero mit Anmeldung** `.gd-hero`: links Label, H1 in zwei Zeilen („Warum ich dir folge“, „und *buche.*“, kleiner als auf den anderen Seiten), ein einziger Einleitungssatz (fette Wörter in Akzentfarbe), darunter der Guide auf Notebook, Tablet und Papier. Rechts das Formular `.gd-signup` mit feiner Linie davor. Fläche `s-aub`. Der ganze Hero passt ab 1280×720 auf einen Bildschirm.
- **Guide auf Notebook, Tablet und Papier** `.gd-show` mit `data-show` (freigegeben am 13.12.2026, Konzept 08 aus `design/konzepte/guide-mockup/`): gezeichnet wie Brand-Villa und Telefon, feine Butter-Linien mit `pathLength="1"`, Bildschirme in Nacht wie beim gezeichneten Handy. In der Mitte ein Notebook mit Tastatur und Trackpad, darin ein PDF-Fenster mit Seitenvorschau und der Seite „Probier es aus“ von Station 01. Links davor das Tablet mit dem Cover, rechts ein kleiner Stapel ausgedruckter Seiten, oben der Selbstcheck. Ablauf beim ersten Ansehen (etwa 6 Sekunden): Zuerst zeichnen sich alle drei Teile als Linie, dann gehen die Bildschirme an, das PDF-Fenster öffnet sich aus der Mitte und das oberste Blatt füllt sich. Ein Mauszeiger klickt ins Feld und Lenas erste Zeile tippt sich ein (`data-type`, `data-at`, `data-point`), gleichzeitig setzen sich auf dem Papier Haken wie mit Stift, die Zahl 6 und ein Kreis um „4 bis 6“ (`data-on-at`). Alle Maße in Einheiten einer 800 × 345 großen Bühne (`--u`), die Höhe richtet sich nach der Bildschirmhöhe. Die Seitenbilder liegen in `img/guide/` und kommen aus `design/guide-pdf/runde3/img/`. Bei reduzierter Bewegung steht alles sofort fertig da. Die Zeichnungen erzeugt `design/konzepte/guide-mockup/build2.py`.
- **Schmerzpunkte** `.pain.gd-pain`: wie auf den Angebotsseiten, nur kleiner und dichter. Darunter ein Satz `.gd-honest` und die Überleitung `.pain-turn`.
- **Das gezeichnete Handy** `.hd.hd-c.hd-j.is-fein` mit `data-hd`: ein iPhone als Zeichnung, Instagram im Dunkelmodus in unseren Farben (Nacht, Pflaume, Sand, Butter). Der Abschnitt bleibt beim Scrollen stehen, alle 0,62 Bildschirmhöhen kommt der nächste Moment (`data-step` 1 bis 5): Profilbild, Bio, Reel mit Stimme, Kommentare, dann zurück aufs Profil und drei Nachrichten fallen oben hinein, unten zählt die Zahl mit. Die gemeinte Stelle bleibt hell, der Rest des Bildschirms wird dunkel (Spotlight), ein Ring pulsiert. Links oder rechts steht auf gleicher Höhe ein Gedanke der Wunschkundin (`.hd-note`, Gloock in Akzentfarbe), eine feine Linie mit Punkt zeigt genau auf die Stelle. Am Handy steht der Gedanke über dem Handy, ohne Linie. Bei reduzierter Bewegung steht nichts, die Momente sind dann eine Liste zum Antippen.
- **Zahlen** `.results.gd-results.gd-psy`: vier Spalten mit Zahl in Gloock und kurzem Satz, darunter eine leise Quellenzeile `.gd-src`, dann ein großer Satz `.gd-big` und der Button `.gd-cta3`. Nur Zahlen mit echter Quelle, Faustregeln werden als solche benannt.
- **Fünf Fragen** `.gq` mit `data-gq`: links Überschrift und Hinweis, rechts Story-Balken, eine Frage nach der anderen mit „Ja, genau“ und „Eher nicht“. Nach jeder Antwort kommt eine Rückmeldung `.gq-fb` (Satz in Gloock, kurzer Impuls, Link „Nächste Frage“), am Ende das Ergebnis mit Button. Die Antworten bleiben auf der Seite.
- **Warum von mir** `.gd-why`: wie `.ich-story`, unten ein Satz in Gloock (`.gd-later`, letzter Teil in Akzentfarbe) und ein Button zum Strategie-Infocall.
- **Abschluss** `.gd-closing`: Fläche `s-but`, große Überschrift, Versprechen in zwei Zeilen (`.promise-lines`), „Das bekommst du“ als `.gd-points` (`.gd-get`), dann das Formular.
- **Nach dem Absenden** (seit 19.12.2026): Jedes Formular `.gd-signup[data-signup]` führt auf `postfach.html`, auch das auf der Veranstaltungsseite. Die frühere Nachricht im Formular („Fast geschafft“) gibt es nicht mehr. Name und E-Mail kommen nicht in die Adresse, gemerkt wird nur, von welchem Formular man kam (für „Vertippt?“). Verschickt wird noch nichts, das kommt mit dem Newsletter-Tool in Phase 4.

### Bausteine der Veranstaltungsseite

Freigegeben am 16.12.2026. Markup in `design/website/veranstaltungen.html`, Styles im Teil „Veranstaltungen“ am Ende von `website.css`, Verhalten im letzten Teil von `website.js`. Die Entwürfe liegen in `design/konzepte/veranstaltungen/` (`build.py`, Labor in `tickets.html`).

- **Ticket** `.tx` mit `data-watch`: jede Veranstaltung ist ein rotes Ticket (Burgundy) auf der Butter-Fläche. Links `.tx-main` mit Bild (`.tx-pic`, runde Ecken 10px), Label, Titel `.vs-title`, Satz in Akzentfarbe `.vs-line`, Text, Fakten `.vs-facts` (Wann, Wo, Für wen, Mit) und Textlinks. Rechts der Abschnitt `.tx-stub` mit „Dein Platz“, Datum `.vs-t-date`, Preis `.vs-t-price`, Button und leiser Zeile `.note`. Innen gelten die Farben von Burgundy, auch wenn die Fläche Butter ist.
- **Form**: Die Umrisse zeichnet `website.js` als SVG für jede Hälfte einzeln. Außen runde Ecken (18px), an der Perforation Kerben und gestanzte halbe Löcher. Kein Schatten, keine Linien im Ticket. Am Handy liegt der Abschnitt unter dem Ticket, die Perforation läuft dann waagerecht.
- **Bewegung**: Fährt die Maus über ein kommendes Ticket, ruckelt der Abschnitt kurz, als würde jemand daran ziehen.
- **Vergangene Veranstaltung** `.tx.is-done.is-torn` mit dem Stempel `.vs-stamp` („War dabei“ und Monat) im Abschnitt: beim Reinscrollen reißt der Abschnitt ab und kippt zur Seite, an beiden Hälften bleiben halbe Löcher. Danach erscheint der Stempel. Bei reduzierter Bewegung hängt der Abschnitt sofort schräg daneben. Gedacht für den Rückblick nach dem Retreat.
- **01 Deine Tickets** `.tx-compact`: kleinere H2 in einer Zeile, Plakat im Hochformat ganz sichtbar, Fakten nebeneinander. Überschrift und erstes Ticket passen ab 1280×800 zusammen auf einen Bildschirm. Mehrere Tickets stehen in `.txs` untereinander.
- **02 Newsletter** `.vs-list-grid`: Text und `.gd-points` links, Anmeldung `.gd-signup` rechts mit feiner Linie davor, wie beim Free Guide.
- **03 Der Vibe** `.vs-mosaic`: Fotos als Mosaik, vier Spalten, einzelne Bilder mit `.tall` zwei Reihen hoch.
- **Platzhalter** `.vs-ph`: gestrichelter Rahmen mit Wort in Großbuchstaben für Inhalte, die noch fehlen.

### Bausteine des Linktree

Freigegeben am 16.12.2026 nach drei Entwurfsrunden (Archiv in `design/konzepte/linktree/`, gewählt wurde Runde 3, Variante E). Markup in `design/website/linktree.html`, Styles im Teil „Linktree“ am Ende von `website.css`. Klassen beginnen mit `lk-`, dazu `.tk` (Ticket) und `.lb` (Button). Vorgabe: Alles bis zu Impressum und Datenschutz passt auf 360 × 700 ohne Scrollen. Diese Ausnahmen, von Katharina so entschieden, gelten nur hier:

- **Ohne Kopfzeile und Footer.** Eine schmale Spalte (max. 480px) auf Aubergine (`.lk.s.s-aub`), knapp einen Bildschirm hoch. Darunter nur eine leise Zeile mit Impressum und Datenschutz (`.lk-legal`), bei Hover Butter.
- **Foto oben mit Schnitt.** `.lk-banner` füllt den freien Platz oben mit einem Arbeitsfoto (Laptop und Kaffee), entsättigt, mit Aubergine-Verlauf darüber (oben leicht, unten kräftig), unten eine Butter-Linie. Das Foto ist ein Platzhalter bis zum Shooting.
- **Rundes Porträt.** `.lk-avatar` sitzt mittig auf der Butter-Linie, rund, mit Aubergine-Ring und feiner Butter-Linie. Die Größe wächst mit der Bildschirmhöhe (132 bis 166px).
- **Ticket.** Das Retreat steht als `.tk` in Burgundy ganz oben: abgerundete Ecken (14px), Datum als Label in Butter, Titel in Gloock, beides mittig, rechts ein Abriss mit gestrichelter Linie, zwei Kerben und dem Pfeil. Bei Hover hebt es sich 2px, der Pfeil rückt nach rechts. Der einzige Pfeil auf der Seite.
- **Buttons.** `.lb` über die ganze Breite, gleiche Ecken wie das Ticket (14px), Text mittig in Versalien, feine Butter-Linie (`rgba(244, 227, 161, .55)`), ohne Pfeil. Bei Hover Butter mit Aubergine.
- **Icons.** `.lk-social` zeigt Instagram, TikTok, Spotify, YouTube und Apple Podcasts als feine Strichzeichnung in Butter (SVG direkt im HTML, Linie 1.4, keine Flächen außer dem Punkt bei Instagram), 22px groß in einer 44px-Tippfläche. Bei Hover Creme und 2px nach oben.

Unter dem Porträt Name in Gloock (Nachname in Akzentfarbe) und der Satz „Mit deiner Persönlichkeit zum Coaching-Business, das gebucht wird.“ Name, Satz, Icons und Links kommen beim Laden nacheinander (`.lk-in`).

Reihenfolge: WE ARE WORTHY Retreat (Ticket), Kostenloser Social Media Guide, 1:1 Mentoring (zu den drei Wegen auf der Startseite), Website, Strategie-Infocall buchen. Ab März 2027 wird aus dem Retreat-Ticket „Veranstaltungen“.

### Bausteine der Seiten unter Rechtliches

Freigegeben am 19.12.2026 mit dem Impressum, gilt genauso für die Datenschutzerklärung. Markup in `design/website/impressum.html` und `design/website/datenschutz.html`, Styles im Teil „Rechtliches“ am Ende von `website.css`, Verhalten im letzten Teil von `website.js`. Klassen beginnen mit `rt-`. Die Entwürfe liegen in `design/konzepte/rechtliches/` (gewählt wurde Konzept 3, Visitenkarte und Inhalt), die für das Verzeichnis des Datenschutzes in `design/konzepte/datenschutz/` (gewählt wurde Konzept 3, Kapitel).

- **Kopf mit Visitenkarte** `.rt-head` mit `.rt-card-grid`: Fläche `s-aub`, kürzer als ein Hero, kein Foto. Links Label „Rechtliches“ (nur Linie, keine Nummer) und die Überschrift in zwei Teilen („Impressum. *Wer hinter dieser Seite steht.*“). Rechts die Visitenkarte `.rt-card` mit feiner Linie davor: je ein kleines Label (`.tag`), darunter der Inhalt. Der Name steht groß in Gloock (`.rt-card-name`). Im Impressum stehen hier Angaben gemäß § 5 DDG, Kontakt und Verantwortlich nach MStV. Im Datenschutz stehen Verantwortlich, Kontakt (E-Mail und Link zum Impressum) und Stand.
- **E-Mail** `.rt-mail`: Akzentfarbe mit feiner Linie darunter, ohne Versalien und Pfeil. Bei Hover verschwindet die Linie.
- **Inhaltsverzeichnis und Text** `.rt-toc-grid`: Fläche `s-egg`. Links `.rt-toc-col` mit dem Verzeichnis `.rt-toc` (Label „Inhalt“, Nummer in Gloock in Akzentfarbe, Titel in der leisen Farbe, feine Linien dazwischen). Rechts `.rt-articles`, jeder Abschnitt ist ein `<article>` mit `id`, Titel `.rt-title` (Nummer in Akzentfarbe, Titel in Gloock) und Text `.rt-text` (max. 68 Zeichen breit). Der Abschnitt, der gerade gelesen wird, ist im Verzeichnis dunkel.
- **Mitlaufen**: Ab 900px bleibt das Verzeichnis oben stehen, solange rechts noch Text kommt. Sobald das Textende unten am Bildschirm auftaucht, bleibt es an seinem Platz und die ganze Seite scrollt gemeinsam weiter (von Katharina so gewünscht). `website.js` gibt dafür die Höhe des Verzeichnisses als `--toc-h` an die Spalte. Unter 900px steht das Verzeichnis einfach über dem Text.
- **Verzeichnis mit Kapiteln** `.rt-toc-ch` (Datenschutz, freigegeben am 19.12.2026): Bei vielen Abschnitten stehen im Verzeichnis nur Kapitel (`.rt-ch`, Nummer 1 bis 5). Das Kapitel, in dem gerade gelesen wird, ist dunkel und klappt auf, darunter seine Abschnitte kleiner und ohne Linien (Nummer 01 bis 18). Im Text ist jedes Kapitel ein `.rt-chapter` mit `id`, beginnt mit einem Label `.kicker.rt-ch-head` („Kapitel 1 · Allgemeines“) und ist vom vorigen durch mehr Luft und eine feine Linie getrennt. Am Handy stehen nur die Kapitel über dem Text. Die Reihenfolge der Abschnitte bleibt wie im Original.
- **Zwischenüberschriften, Listen, Stichwörter**: Zwischenüberschriften im Text sind ein kleines Label (`h3.tag.rt-sub`). Listen `.rt-list` haben feine Linien zwischen den Punkten. Fette Stichwörter („Auskunftsrecht:“) stehen in Poppins 600 in der dunklen Farbe. Links im Text sehen aus wie die E-Mail (`.rt-mail`).
- **Hinweis auf den Generator** `.rt-gen`: leise Zeile unter dem letzten Abschnitt. Pflicht, solange der Text aus der kostenlosen Version von Datenschutz-Generator.de stammt.
- **Texte** werden 1:1 übernommen. Einzige Anpassung ist die Du-Form, wo der alte Text siezt. Spricht der alte Text von „wir“, steht dort „ich“ (von Katharina so entschieden).

### Bausteine der 404-Seite

Freigegeben am 19.12.2026. Markup in `design/website/404.html`, Styles im Teil „404“ am Ende von `website.css`. Klassen beginnen mit `nf-`. Die Entwürfe liegen in `design/konzepte/404/` (gewählt wurde Konzept 3, Wegweiser, ohne den Abschluss).

- **Ein Bildschirm** `.nf` am `<main>`: Ab 900px passen Kopf und Wege zusammen genau auf einen Bildschirm unter der Kopfzeile, Abstände und Schriften wachsen mit der Bildschirmhöhe wie bei `.fit`. Man muss nicht scrollen, der Footer liegt darunter. Unter 900px stehen beide Abschnitte normal untereinander.
- **Kopf** `.nf-head`: Fläche `s-aub`, Label „Fehler 404“ (nur Linie, keine Nummer), Überschrift „Hier geht es nicht weiter. *Dafür hier.*“ und ein kurzer Text, was passiert ist.
- **Wege weiter** `.nf-ways`: Fläche `s-egg`, darin `.um-kennen` mit drei Spalten (1:1 Mentoring, Free Guide, Über mich), jeweils Label, Name in Gloock, ein Satz und ein Textlink. Die Links stehen in allen Spalten auf einer Linie. Die Eierschale füllt den Rest des Bildschirms, die Wege stehen darin mittig.
- **Ohne Abschluss**, von Katharina so entschieden. Auf die Wege folgt direkt der Footer.
- Die Seite hat `<meta name="robots" content="noindex">`.

### Bausteine der Anmeldeseiten

Freigegeben am 19.12.2026. Vier Seiten: `postfach.html`, `bestaetigt.html`, `dabei.html`, `abgemeldet.html`. Sie stehen nicht im Menü und haben `<meta name="robots" content="noindex">`. Kopfzeile und Footer wie überall. Styles im Teil „Anmeldung“ am Ende von `website.css`, Klassen beginnen mit `an-`. Die Entwürfe liegen in `design/konzepte/anmeldung/` (gewählt wurde Konzept 3, Persönlich, mit kleinem Infocall-Hinweis statt eigenem Abschnitt).

- **Postfach, Dabei, Abgemeldet** nutzen den Hero der Startseite `.hero` mit Foto, Label, H1 in drei Zeilen (letzte in Akzentfarbe), Einleitung, Button oder Textlink und darunter eine leise Zeile `.gd-note`. Fotos: Laptop und Eiskaffee (Postfach, Platzhalter bis zum Shooting), Workshop lachend (Dabei), lila Jacke (Abgemeldet). Ohne Abschluss.
- **Postfach**: sagt, dass die Mail von Katharina Niesche kommt und meist in ein, zwei Minuten da ist, und dass ein Klick auf den Button darin die Adresse bestätigt. Kein Button, nur der leise Link „Vertippt? Nochmal eintragen“ `[data-back]`, der zurück zu dem Formular führt, von dem man kam (ohne Herkunft: Guide-Seite). Darunter der Hinweis auf Spam und Werbung.
- **Bestätigt** nutzt den Guide-Hero `.gd-hero` mit `.an-show`: links Label, H1 „Bestätigt. *Dein Guide ist da.*“, Text, Button „Guide herunterladen“ (lädt das PDF aus `downloads/`), daneben der leise Link „Lieber zu zweit? Infocall buchen“ und die Zeile „PDF zum Ausfüllen · 38 Seiten · 1,4 MB“. Rechts der Guide auf Notebook, Tablet und Papier `.gd-show`, ab 900px so breit wie die Spalte (Text zu Bild 1 zu 1,2, H1 höchstens 66px). Unter 900px steht das Bild unter dem Text. Ohne Abschluss, der Infocall ist bewusst nur ein Link.
- **Dabei**: kein Infocall und kein Name eines Events. Button „Aktuelle Termine ansehen“ und Link zu Instagram.
- **Abgemeldet**: kurz und freundlich, Button „Zur Website“, Link zu Instagram. Darunter „Aus Versehen geklickt?“ mit Links zum Formular für den Guide und für die Event-News.

### Footer

Nacht-Fläche. Oben groß die Wortmarke (`.footer-mark`), darunter eine feine Linie und drei Spalten (Seiten, Social Media, Rechtliches) mit leisen Links, die bei Hover Butter werden. Markup in `vorlage.html`, auf jeder Seite gleich.

### Bewegung

- `data-enter` an einem Container lässt seine Kinder beim Laden nacheinander einfliegen (nur Hero).
- `.reveal` blendet ein Element beim Scrollen sanft von unten ein. `data-stagger` an einer Liste macht das für jeden Punkt nacheinander.
- `data-watch` gibt einem Element beim Scrollen die Klasse `is-in` (z. B. für die Linie in `.plan`).
- Wer reduzierte Bewegung eingestellt hat, sieht alles sofort und ohne Animation.
- Kein Parallax, keine Karussells, keine automatisch wechselnden Reiter.

## 5. Farbwechsel zwischen den Abschnitten

Die Startseite folgt dieser Reihenfolge:

| Abschnitt | Fläche |
|---|---|
| Kopfzeile | Aubergine |
| Hero | `s-aub` |
| Laufband | `s-bur` |
| 01 Kennst du das | `s-egg` |
| 02 Selbstcheck | `s-aub` |
| 03 Dein Weg | `s-bur` (Karten `s-egg`, `s-but`, `s-aub`) |
| 04 Das mache ich anders | `s-aub` |
| 05 Was du am Ende kannst | `s-egg` |
| 06 Über mich | `s-aub` |
| 07 Zusammenarbeit | `s-egg` |
| 08 Veranstaltungen | `s-bur` mit Foto |
| 09 Podcast | `s-aub` |
| Abschluss | `s-but` |
| Footer | `s-nacht` |

Die Neubau-Seite folgt dieser Reihenfolge (die Umbau-Seite genauso):

| Abschnitt | Fläche |
|---|---|
| Hero „Bühne“ | `s-bur` mit Foto |
| 01 Wo du gerade stehst | `s-aub` |
| 02 In 6 Monaten (Karteikasten) | `s-egg` (Karten `s-but`, `s-aub`, `s-bur`, `s-but`) |
| 03 Die Brand-Villa | `s-bur`, geht im Villa-Übergang über in |
| 04 Die Zusammenarbeit | `s-aub` |
| 05 Warum ich | `s-egg` |
| Laufband | `s-bur` |
| 06 Warum das funktioniert | `s-egg` |
| 07 Passt das zu dir? | `s-aub` |
| 08 Was du bekommst | `s-bur`, darüber schiebt sich |
| 09 Bevor du startest (Fragen) | `s-aub` |
| Abschluss mit Telefon | `s-but` |
| Footer | `s-nacht` |

Die Über-mich-Seite folgt dieser Reihenfolge:

| Abschnitt | Fläche |
|---|---|
| Einstieg „Hey, ich bin Katharina“ | `s-aub` mit Porträt im Rahmen |
| Meine Story, 01 bis 06 | `s-aub`, eine Linie durch alle Kapitel |
| 07 Wofür ich stehe | `s-egg` (`.mirror`) |
| 08 Wovon ich überzeugt bin | `s-aub` (`.um-beliefs`) |
| 09 Meine größenwahnsinnigen Ziele | `s-bur` (`.um-ziele`) |
| 10 Lern mich kennen | `s-aub` (`.um-kennen`) |
| Abschluss | `s-but` |
| Footer | `s-nacht` |

Die Veranstaltungsseite folgt dieser Reihenfolge:

| Abschnitt | Fläche |
|---|---|
| Hero | `s-aub` mit Foto |
| 01 Deine Tickets | `s-but` mit roten Tickets |
| 02 Immer als Erste (Newsletter) | `s-bur` |
| 03 Der Vibe | `s-aub` |
| Abschluss | `s-but` |
| Footer | `s-nacht` |

Die Seiten unter Rechtliches (Impressum, Datenschutz) folgen dieser Reihenfolge:

| Abschnitt | Fläche |
|---|---|
| Kopf mit Visitenkarte | `s-aub` |
| Inhaltsverzeichnis und Text | `s-egg` |
| Footer | `s-nacht` |

Die 404-Seite folgt dieser Reihenfolge:

| Abschnitt | Fläche |
|---|---|
| Kopf | `s-aub` |
| Drei Wege weiter | `s-egg` |
| Footer | `s-nacht` |

Die Anmeldeseiten folgen dieser Reihenfolge:

| Abschnitt | Fläche |
|---|---|
| Hero (mit Foto, auf Bestätigt mit dem Guide) | `s-aub` |
| Footer | `s-nacht` |

Ausnahme zum Abschluss, von Katharina so entschieden: Impressum und Datenschutz sind reine Informationsseiten ohne Abschluss und ohne Button, auf den Text folgt direkt der Footer. Die 404-Seite hat ebenfalls keinen Abschluss, damit sie auf einen Bildschirm passt. Die Anmeldeseiten haben auch keinen, sie sind kurze Zwischenstationen.

Ausnahme zu Regel 5, von Katharina so entschieden: Der Ticket-Abschnitt steht auf Butter, weil das rote Ticket dort am stärksten leuchtet.

Ausnahme zu Regel 1, von Katharina so entschieden: Einstieg und Story stehen beide auf Aubergine und wirken wie ein Abschnitt, der Faden verbindet sie. Ein Farbwechsel oder Verlauf dazwischen ist nicht gewünscht. Die erste neue Fläche kommt bei 07.

Regeln dafür:

1. Zwei Abschnitte mit derselben Fläche stehen nie direkt untereinander.
2. Aubergine ist die Grundfläche und kommt am häufigsten vor. Auf jede helle Fläche (Eierschale) folgt wieder eine dunkle.
3. Burgundy setzt Höhepunkte (Laufband, Angebote, Veranstaltungen) und steht nie direkt neben einer anderen Burgundy-Fläche.
4. Eierschale ist die einzige helle Fläche für normale Abschnitte und steht immer zwischen zwei dunklen.
5. Butter als ganze Fläche nur für den Abschluss vor dem Footer.
6. Nacht nur für den Footer.
7. Creme nie als Fläche.
8. Keine helle Box mit Inhalt auf dunkler Fläche. Inhalte stehen direkt auf der Fläche. Einzige Ausnahme sind die drei Wege-Karten.
9. Welche Textfarbe auf welcher Fläche steht, regelt die Flächenklasse (Tabelle in Abschnitt 1). Auf dunklen Flächen sind Überschriften Creme, Text Sand und Akzente Butter. Auf hellen Flächen sind Überschriften Aubergine und Akzente Burgundy.

## 6. Handy und kleine Bildschirme

- Unter 1040px wird die Navigation zum Knopf `Menü`, das Menü klappt über die ganze Breite auf, der Infocall steht dort als Butter-Text statt als Button.
- Unter 900px stehen alle `.split`-Spalten untereinander, Abschnitte füllen nicht mehr den ganzen Bildschirm (`.full` wirkt nicht), `.mirror` wird einspaltig, `.plan` zweispaltig ohne Linie, Über mich zeigt das Foto unter dem Text.
- Unter 760px steht das Hero-Foto oben (60% der Bildschirmhöhe), der Text schiebt sich darüber, der Farbverlauf kommt von unten. Der Guide-Hero `.gd-hero` hat kein Foto, sein Text schiebt sich deshalb nicht nach oben und rutscht nicht unter die Kopfzeile (korrigiert am 19.12.2026).
- Unter 1000px stehen die Wege-Karten untereinander und zeigen alle Inhalte. Im Selbstcheck steht die Rückmeldung direkt unter den Antworten und vor dem Weiter-Button.
- Auf den Angebotsseiten gibt es unter 900px keine stehenden Bühnen. Karteikasten, Villa-Übergang und Darüberschieben werden zu normalen Abschnitten untereinander, das Telefon steht über dem Abschluss-Text. Bei reduzierter Bewegung bleiben Karteikasten und Darüberschieben ebenfalls normale Abschnitte, der Villa-Übergang springt ohne Tippen direkt um.
- Bis 480px haben Buttons im Hero und in der Infocall-Zeile `.call2` 20px Innenabstand und 1.4px Buchstabenabstand, damit der Text auf einer Zeile bleibt (seit 23.12.2026).
- `.results` hat eine Spalte unter 700px, zwei bis 1100px, darüber drei. Der Footer hat unter 700px eine Spalte.
- Seitenrand und Abstände wachsen fließend mit (`clamp`), Schriftgrößen ebenso. Es gibt keine eigenen Handy-Schriftgrößen.
- Tippflächen sind mindestens 44px hoch. Nichts darf seitlich überstehen.

## 7. Texte und Tonalität

- Du-Ansprache, immer.
- Direkt, klar und nahbar. Mit Persönlichkeit, so wie Katharina spricht. Einfach, menschlich, wie im Gespräch, professionell, aber nicht hochgestochen.
- Ein bisschen Denglisch ist gewollt („checkst du“, „der Vibe matcht“, „Bock haben“), nie vulgär.
- Keine Coaching-Bubble-Sprache. Keine Floskeln wie „erfülltes Leben“, „volles Potenzial“ oder „in deine Kraft kommen“. Stattdessen konkret sagen, was gemeint ist (z. B. „raus aus dem Fulltime-Job, weil dein Business dich trägt“). Kein „skalieren“.
- Aussagen scharf und gezielt. Ehrlichkeit darf aussortieren („Dann brauchst du mich wahrscheinlich nicht“).
- Vollständige, natürliche Sätze. Keine Stichwort-Ketten.
- Keine Sätze mit Doppelpunkt. Lieber zwei Sätze daraus machen.
- Keine Gedankenstriche. Lieber Komma, Punkt oder einen neuen Satz.
- Überschriften in zwei Teilen, der zweite mit `<i>` in Akzentfarbe. Meist zwei kurze Sätze oder ein Satz mit Wendung.
- Buttons sagen, was passiert (Verb und Ding), z. B. „Strategie-Infocall buchen“, „Guide holen“.
- Begriffe aus `CONTEXT.md` verwenden (Strategie-Infocall, Business is Calling, Neubau, Umbau, Free Guide …).
- Nichts erfinden. Keine Kundenzahlen, Testimonials oder Umsätze ohne echte Quelle. Wenn unklar ist, was ein Satz konkret meinen soll, Katharina fragen.

Offen auf der Startseite: Einige ältere Sätze haben noch einen Doppelpunkt (z. B. im Über-mich-Text, in der Infocall-Zeile, im Abschluss und in mehreren Selbstcheck-Rückmeldungen). Sie werden beim nächsten Textdurchgang umformuliert, sobald Katharina das freigibt.

## 8. Guide-PDF (Free Guide als Workbook)

Der Free Guide „Warum ich dir folge und buche“ ist ein ausfüllbares A4-PDF. Er liegt in `design/guide-pdf/`, die gültige Fassung ist `runde3/rot.html` (Konzept Rot). Er hat eigenes CSS (`guide.css`, `runde3/runde3.css`), nutzt aber nur Farben und Schriften aus `tokens.css`.

- **Flächen**: Cover und Inhalt Burgundy. Eröffnungen der Stationen dunkel im Wechsel, 01 Aubergine, 02 Burgundy, 03 Aubergine und so weiter. Textseiten Eierschale, die letzte Seite Butter.
- **Reise-Linie**: feine Linie links über jede Seite ab dem Inhalt. Oben leuchtet nur der Punkt der aktuellen Seite, daneben Nummer und Name der Station. Einstiegs- und Abschlussseiten tragen ✦ statt einer Nummer.
- **Station**: immer drei Seiten. Eröffnung mit Titel mittig, einer starken Aussage, großem Handy mit Spotlight und dem Gedanken der Wunschkunden links, der mit einem „Dann …“ endet. Wissen mit je 4 kurzen Punkten „Das will ich sehen“ und „Das will ich nicht sehen“, „So kann es aussehen“ mit Lena vorher und nachher, Notizen mit feiner Linie in das starke Beispiel, höchstens einer großen Zahl und der Erkenntnis mit Strich darüber. Probier es aus mit gelben Feldern, Vorlage und Bewertung „Steht, Halb, Fehlt“.
- **Beispiel**: Lena Berger (@lena.fuehrt), Coach für Frauen in ihrer ersten Führungsrolle. Schwach und stark sind immer von ihr, das starke Beispiel zeigt ihr Gesicht.
- **Zahlen**: nur mit Quelle. Die Quelle steht als kleine Ziffer an der Zahl und wird in einer Zeile über der Fußzeile aufgelöst. Eigene Erfahrungswerte von Katharina tragen keine Ziffer.
- **Felder**: Elemente mit `data-field` werden beim Export zu PDF-Formularfeldern, `data-type="multi"` mehrzeilig, `data-type="check"` als Haken. Felder sind Butter mit feiner Linie unten.
- **Bauen**: `runde3/build.py` (Seiten), `runde3/stations.py` (Inhalte der 9 Stationen), `phone.py` und `screens.py` (gezeichnete Bildschirme), `render.py` (PDF und Vorschaubilder).
