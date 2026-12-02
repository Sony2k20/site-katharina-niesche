# DESIGN.md · Designsystem der Website Katharina Niesche

Stand 02.12.2026. Die Startseite ist fertig und gilt als Vorlage für alle weiteren Seiten. Jede neue Seite soll genau so aussehen und sich genau so anfühlen. Was hier nicht steht, wird nicht erfunden, sondern erst mit Katharina geklärt.

## 0. Wo alles liegt

| Datei | Inhalt |
|---|---|
| `design/website/index.html` | Die fertige Startseite. Referenz für alles hier. |
| `design/website/vorlage.html` | Leere Seite mit Kopfzeile, drei Beispielabschnitten und Footer. Startpunkt für jede neue Seite. |
| `design/website/assets/tokens.css` | Einzige Quelle für Farben, Schriften, Abstände und die Bewegungskurve. |
| `design/website/assets/website.css` | Alle Bausteine (Flächen, Typografie, Buttons, Kopfzeile, Hero, Listen, Footer, Selbstcheck usw.). |
| `design/website/assets/website.js` | Gemeinsames Verhalten: Handy-Menü, Einblenden beim Scrollen, Pause für das Laufband. |
| `design/website/assets/selbstcheck.js` | Der Selbstcheck mit allen Fragen und Rückmeldungen (nur Startseite). |
| `design/website/img/` | Fotos von Katharina, Retreat-Foto und Podcast-Cover. |

Jede Seite lädt im `<head>` genau diese vier Zeilen und sonst kein eigenes CSS:

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:wght@300;400;600&display=swap">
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

Gloock hat keine echte Kursive. Ein Teil der Überschrift wird mit `<i>` hervorgehoben und erscheint dann aufrecht in der Akzentfarbe. Das ist das typische Muster jeder Überschrift. Erster Teil in Überschriftenfarbe, zweiter Teil in Akzentfarbe.

```html
<h2 class="h2">Coaching ist deine Berufung. <i>Jetzt soll es auch dein Beruf werden.</i></h2>
```

| Rolle | Klasse | Schrift | Größe | Zeilenabstand | Buchstabenabstand | Sonstiges |
|---|---|---|---|---|---|---|
| H1 im Hero | `.h-hero` | Gloock 400 | `clamp(46px, 6.2vw, 96px)` | .98 | -1px | Zeilen einzeln in `<span class="ln"><span>…</span></span>` |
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
| Logo | `.logo` | Gloock 400 | 24px | 1 | .5px | Creme |
| Footer-Name | `.footer-name` | Gloock 400 | `clamp(40px, 4.6vw, 60px)` | 1 | normal | Butter |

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
- Zweispaltiges Raster ab 900px mit `.split` und einer Aufteilung. `.split-5-6` (links 5, rechts 6, senkrecht mittig), `.split-6-5` (unten bündig), `.split-4-7` (schmale Spalte links). Spaltenabstand `clamp(40px, 6vw, 88px)`. Darunter stehen die Spalten untereinander.
- Abstände zwischen Buttons und Links in `.actions` sind 16px senkrecht und 28px waagerecht.
- Breakpoints sind 700px, 760px, 900px, 1000px, 1040px und 1100px (siehe Abschnitt 6).

## 4. Bausteine

### Kopfzeile

Fest oben (sticky), Aubergine, 84px hoch, feine Butter-Linie darunter. Logo links in Gloock, rechts die Navigation in Großbuchstaben. Der letzte Punkt `Infocall` ist ein Butter-Button (`.cta`). Unter 1040px wird daraus der Knopf `Menü` mit drei Strichen, das Menü klappt als Liste mit feinen Linien darunter auf.

```html
<header class="header">
  <div class="wrap">
    <a class="logo" href="index.html">Katharina Niesche</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav"><span aria-hidden="true"></span>Menü</button>
    <nav class="nav" id="nav" aria-label="Hauptnavigation"><a href="#">Business is Calling</a><a href="#">Free Guide</a><a href="#">Über mich</a><a href="#">Veranstaltungen</a><a class="cta" href="#">Infocall</a></nav>
  </div>
</header>
```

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

Butter-Fläche, zentriert, große H2, optional ein Absatz `.promise`, darunter der Button. Steht auf jeder Seite direkt vor dem Footer.

```html
<section class="section s s-but">
  <div class="wrap closing reveal">
    <h2>Aus „irgendwann kündige ich“ <i>wird ein Datum.</i></h2>
    <p class="promise">Ein bis drei Sätze.</p>
    <a class="btn" href="#">Strategie-Infocall buchen</a>
  </div>
</section>
```

### Footer

Nacht-Fläche. Oben groß der Name in Butter, rechts daneben das Label, darunter eine feine Linie und drei Spalten (Seiten, Social Media, Rechtliches) mit leisen Links, die bei Hover Butter werden. Markup in `vorlage.html`, auf jeder Seite gleich.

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
- Unter 760px steht das Hero-Foto oben (60% der Bildschirmhöhe), der Text schiebt sich darüber, der Farbverlauf kommt von unten.
- Unter 1000px stehen die Wege-Karten untereinander und zeigen alle Inhalte. Im Selbstcheck steht die Rückmeldung direkt unter den Antworten und vor dem Weiter-Button.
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
