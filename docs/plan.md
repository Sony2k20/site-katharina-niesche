# Plan: katharinaniesche.de – von Wix zur eigenen Website mit Astro

## Stand

| Phase | Status |
|---|---|
| 0 – Grundlagen (Git, Archivordner, Kurzcheck Wix-Dashboard) | ✅ erledigt 29.10.2026 |
| 1 – Content-Archiv aller Seiten (`archive/`, Inventur in `archive/inventory.md`) | ✅ erledigt 29.10.2026 |
| 2 – Redesign Startseite + Designsystem (Astro) | Startseite fertig (02.12.2026): `design/website/index.html`, Designsystem in `DESIGN.md` mit gemeinsamen Dateien in `design/website/assets/`. Neubau-Seite fertig (04.12.2026): `design/website/neubau.html`. Umbau-Seite fertig (04.12.2026): `design/website/umbau.html`. Über-mich-Seite fertig (05.12.2026): `design/website/ueber-mich.html`. Danach Startseite nach Umbau-Konzept (Weiche „Wo stehst du gerade?“). Aktueller Stand der Startseite in Astro umgesetzt (04.12.2026): `web/` |
| 3 – Inhaltsseiten | läuft: Guide (09.12.2026) und Veranstaltungen (16.12.2026) im Design fertig. Linktree fertig (16.12.2026): `design/website/linktree.html`. Impressum und Datenschutz fertig (19.12.2026): `design/website/impressum.html`, `design/website/datenschutz.html`. 404 fertig (19.12.2026): `design/website/404.html`. Seiten rund um die Anmeldung fertig (19.12.2026): `postfach.html`, `bestaetigt.html`, `dabei.html`, `abgemeldet.html`. Alle 14 fertigen Seiten sind in Astro umgesetzt (23.12.2026): `web/`. |
| 4 – Eigenes Backend, Guide, Infocall-Buchung | offen, E-Mail-Ablauf als Vorschlag beschrieben (16.12.2026) |
| 5 – Launch | offen |
| Nach dem Launch | Verkaufsseiten mit Bezahlung, Print, Content, Podcast (gesammelt 16.12.2026) |

**Checkliste (seit 16.12.2026):** Katharinas Abhakliste für alle offenen Projekte liegt in Notion: Business-Gehirn → Projekte → „Fahrplan: Website und alles danach“. Diese Datei bleibt das Gedächtnis mit Entscheidungen und Begründungen. Wenn ein Punkt fertig ist, in beiden nachziehen. Termine: Fotoshooting Anfang 2027 (Katharina), voll selbstständig ab 1. Juni 2027.

## Context

Die Website wurde im Wix-Editor gebaut. Ziel: Die komplette Website entsteht künftig als Code in diesem Projekt (Astro), wird selbst gehostet und bekommt später ein eigenes Backend. Dabei wird das Design überarbeitet und als Designsystem festgehalten.

**Entscheidung 04.12.2026:** Die Wix-Anbindung entfällt, Begründung in `docs/adr/0001-eigenes-backend-statt-wix.md`. Ältere Abschnitte weiter unten, die Wix als Backend nennen („Kritisches Feedback“ und „Entscheidungen“), sind in diesem Punkt überholt.

### Design und Astro laufen parallel

- Katharina arbeitet in `design/`, die Astro-Umsetzung passiert in `web/`. Design und Texte entstehen immer zuerst in `design/`.
- `web/` hat eigene Kopien von Styles, Skripten und Fotos. Fertige Stände werden bewusst übernommen. Alle Seiten entsprechen `design/website/` aus Commit aefefce (übernommen am 23.12.2026).
- Das Markup der Komponenten ist dasselbe wie im Design, damit sich Änderungen leicht vergleichen und nachziehen lassen. In `web/src/scripts/selbstcheck.js` und `web/src/scripts/website.js` sind nur die Linkziele angepasst. Jede größere Seite hat einen eigenen Ordner in `web/src/components/`, was auf mehreren Seiten gleich ist (Villa, Waage, Telefon, Laufband der Angebotsseiten, Guide-Bild), liegt in `web/src/components/bausteine/`. Kurze Seiten stehen ganz in `web/src/pages/`.
- Alle Linkziele stehen in `web/src/data/links.ts`. Seiten, die es noch nicht gibt, sind dort `OFFEN` und führen absichtlich nirgendwohin.
- Vorschau: `npm install` und `npm run dev` in `web/`, dann `http://localhost:4321`.
- Testseite: `https://katharinaniesche.csnguyen.de` (Homeserver). Ein Push auf `main` mit Änderungen in `web/` rollt sie automatisch aus.

### Bestandsaufnahme der Live-Seite (aus Sitemap + Seitenprüfung)

| Seite | Status | Wix-Funktion |
|---|---|---|
| `/` Startseite | aktiv, in Navigation | – (bereits lokal nachgebaut) |
| `/1-1-business-aufbau` | aktiv, lange Verkaufsseite (Laufband, Villa-Stockwerke, Ablauf, Testimonials) | Links → Bookings |
| `/guide` | aktiv | **Wix Forms** (Vorname, E-Mail, Newsletter-Einwilligung) → Guide per Mail (Automation) |
| `/ueber-mich` | aktiv | – |
| `/veranstaltungen` | aktiv (Retreat) | Buchungslink geht auf ein **Google-Drive-PDF** |
| `/impressum`, `/datenschutz` | aktiv | – |
| `/linktree` | aktiv (Instagram-Bio) | – |
| `/book-online`, `/service-page/…`, `/booking-calendar/…` | aktiv (Strategie-Infocall) | **Wix Bookings** |
| `/event-list`, `/event-details/…` | teils aktiv (Retreat), teils Beispiel-Events | **Wix Events** |
| `/blog` + 3 Posts, `/profile/…` | wirken wie Wix-Vorlagenreste (generische Texte) | Wix Blog, Members |
| `/challenges` + 3 Programme | wirken wie Vorlagenreste | Wix Online Programs |
| `/donate`, `/donation-thank-you-page` | wirken wie Vorlagenreste | Wix Donations |
| `/pricing-plans/…` | leer („Keine Preispläne verfügbar“) | Wix Pricing Plans |

## Kritisches Feedback zum vorgeschlagenen Plan

Grundrichtung stimmt (erst erfassen → Startseite überarbeiten → Designsystem → Seite für Seite in Astro). Fünf Punkte würde ich ändern:

1. **Erfassen ja, Nachbauen nein.** Die Startseite pixelgenau nachzubauen war aufwendig, und das Ergebnis (feste Positionen für 1440 px) wird für das Redesign ohnehin verworfen. Für die übrigen Seiten reicht ein **Content-Archiv**: Texte, Bilder, Screenshots (Desktop + Mobil), SEO-Daten, Linkziele, Funktionen. Das ist schneller und für das Redesign genauso nützlich – Inhalte werden übernommen, Layouts nicht.
2. **„Alles übernehmen wie es ist“ würde viel Arbeit in ungenutzte Seiten stecken.** Blog, Programme, Spenden, Preispläne und Beispiel-Events sehen nach Wix-Vorlagenresten aus. Im Headless-Betrieb muss für jede Wix-App die Oberfläche selbst gebaut werden (über die Wix-APIs). Vorschlag: pro Seite entscheiden – übernehmen oder streichen (mit Weiterleitung, damit keine Links ins Leere gehen).
3. **Das Risiko liegt bei den Funktionen, nicht beim Design.** Abgestimmt: Die Wix-Anbindung kommt erst nach den reinen Inhaltsseiten, aber **direkt vor** Guide und Infocall-Buchung – nicht ganz ans Ende. Deren Gestaltung hängt davon ab, was technisch geht (z. B. eigener Kalender vs. Weiterleitung auf die Wix-Buchungsseite). Voraussetzungen und Tarif prüft der/die Nutzer:in vorab kurz im Dashboard.
4. **Designsystem nicht nur aus der Startseite ableiten.** Die 1:1-Seite hat viele Bausteine, die auf der Startseite fehlen (Laufband, nummerierte Schritte, Zeitstrahl, Testimonial-Raster, Leistungsliste), der Guide braucht Formularfelder. Erst alle Bausteine aus dem Archiv sammeln, dann das System bauen – sonst wird es Seite für Seite nachträglich erweitert.
5. **Seite für Seite bauen, aber nur einmal live gehen.** Beim Umschalten zieht die ganze Domain auf das neue Frontend. Halbfertig live gehen geht nicht: Alle übernommenen Seiten (inkl. Impressum, Datenschutz, Buchung) müssen in der Vorschau fertig sein, dann wird einmal umgeschaltet.

### Entscheidungen (aus Rückfragen)
- **Erfassung:** Content-Archiv statt pixelgenauer Nachbauten.
- **Retreat:** Buchung über die Buchungsseite (boards.com), Infos im Google-Drive-PDF (geändert 16.12.2026). Wix-Event-Seiten (`/event-list`, `/event-details/…`) werden gestrichen → Weiterleitung auf `/veranstaltungen`.
- **Vorlagenreste:** Blog (+ Profil), Programme, Spenden, Preispläne und Beispiel-Events werden gestrichen und weitergeleitet – am 29.10.2026 bestätigt (Details in `archive/inventory.md`).
- **Anbindung:** an die bestehende Wix-Seite (kein neues Projekt). Neues Frontend läuft als Vorschau, Umschalten erst am Ende.
- **Zeitpunkt der Anbindung:** nach den Inhaltsseiten, direkt vor Guide und Infocall-Buchung (Phase 4).
- Damit bleiben als echte Wix-Funktionen im neuen Frontend nur **Wix Forms** (Guide) und **Wix Bookings** (Strategie-Infocall).

Zu „später nichts mehr in Wix anpassen“: Für Design und Seitentexte stimmt das – die liegen dann im Code (Änderungen über dieses Projekt). Im **Wix-Dashboard** bleiben aber weiterhin Termine/Verfügbarkeiten des Infocalls, Events, Kontakte, Newsletter und Automations-Mails. Das ist gewollt: Das sind Geschäftsdaten, kein Frontend.

## Empfohlenes Vorgehen

### Phase 0 – Grundlagen
- Git-Repository im Projektordner anlegen, erster Commit mit dem aktuellen Stand.
- Bisherigen Nachbau nach `archive/home-replica/` verschieben (`index.html`, `styles.css`, `assets/`); `.claude/launch.json` auf diesen Ordner zeigen lassen.
- **Kurzcheck im Wix-Dashboard (Nutzer:in, ohne Code, ~5 Min.):** Voraussetzungen für den Umstieg erfüllt (eigene Domain ✓, Inhaber:in der Seite, keine Sonderkomponenten aus einem App-Projekt) und was der Tarif abdeckt/kostet. Ein Haken hier würde den ganzen Plan ändern – deshalb vor der Design-Arbeit.

### Phase 1 – Content-Archiv (alle Seiten)
Pro Seite unter `archive/pages/<slug>/`:
- `content.md` – alle Texte in Reihenfolge, mit Abschnittsmarken
- `meta.json` – Title, Description, OG-Bild, Linkziele, genutzte Wix-Funktion
- `desktop.png`, `mobile.png` – Ganzseiten-Screenshots
- Bilder in Originalauflösung (Wix-Medien-URLs ohne Skalierung)

Dazu `archive/inventory.md`: Seitenliste, Funktionen, Entscheidung (übernehmen / streichen + Weiterleitung), Liste aller Bausteine (Komponenten) über alle Seiten.
Werkzeug: Built-in-Browser (Text, Links, Screenshots) + `curl` für Sitemaps und Bilder – wie bei der Startseite.

### Phase 2 – Redesign Startseite + Designsystem (Astro)
- **Zuerst: Konzepte.** 5 Richtungen als statisches HTML in `design/startseite-konzepte/` (inzwischen gelöscht) (Editorial, Scrapbook, Color Blocks, Soft & Hell, Story-Scroll). Vorgaben: Lila Hauptfarbe, Gelb Akzent, neue Zwischentöne erlaubt (Pflaume, Violett, Flieder, Zartlavendel, Butter, Creme), Poppins + Helvetica Neue bleiben. Vorschau: Launch-Konfiguration `konzepte` (Port 5174). Nach der Auswahl (oder Kombination) folgt der Astro-Aufbau.
- **Entscheidung 27.11.2026:** Die Konzepte oben sind überholt. Gewählt ist die Richtung vom Claude-Canvas „Farbwelten für die Website“ (Reihen „Die drei Seiten“ und „Über mich, Guide und Veranstaltungen“): Aubergine, Burgundy, Butter, Creme, Noto Serif Display + Poppins Light. Zuerst werden nur Designvorlagen gebaut und das UI-Design finalisiert, noch keine Website: statische HTML-Seiten (Startseite + Baustein-Übersicht zuerst, danach Neubau, Umbau, Über mich, Guide, Veranstaltungen). Texte aus dem Design 1:1, unsichere Fakten markiert. Vorhandene Fotos, wo sie passen, sonst Platzhalter. Handy-Ansicht wird abgeleitet.
- **Runde 2 (27.11.2026):** Alte Konzepte aus `design/startseite-konzepte/` gelöscht (in Git bis Commit cbed6da). Neu in `design/konzepte/`: Konzept 1 Editorial Burgundy (Canvas-Stand, mit Podcast-Abschnitt) plus vier neue Richtungen nach den Kriterien elegant, hochwertig (6.000-€-Angebot), nicht grell, nicht verspielt: 2 Galerie, 3 Nachtsalon, 4 Magazin, 5 Atelier. Vergleich: `design/konzepte/index.html`, Vorschau: Launch-Konfiguration `konzepte` (Port 5174). 
- **Runde 3 (27.11.2026):** Favoriten waren 1 Editorial und 3 Nachtsalon. Galerie, Magazin und Atelier gestrichen (helle Flächen). Vorgaben: Farben wie Konzept 1, Lila als Hintergrund, kein Weiß und Beige, Schwarz nicht als Hauptfarbe, lesbare feste Kopfzeile. Neu: 1 Editorial (auf Lila umgestellt), 2 Nachtsalon (umgefärbt), 3 Bühne, 4 Geteilter Bildschirm, 5 Story als roter Faden; gemeinsame Farben in `shared/farben.css`, gemeinsame Grundlage in `shared/basis.css`. Schriftmuster mit acht Kombinationen: `design/konzepte/schriften.html`.
- **Runde 4 (27.11.2026):** Feedback: Konzept 1 Favorit; Schriften A (Noto Serif Display + Poppins), B (Playfair Display + Manrope), E (Gloock + Poppins). Hintergründe sollen wechseln zwischen Aubergine, Burgundy und Creme, damit Lila, Gelb und Rot sichtbar sind. Übernommen: Hero aus dem Nachtsalon (Foto rechts, Farbverlauf von links, ohne Rahmenlinien), dunkellila Kopfzeile, Weg-Karten in drei Farben, Veranstaltungsfoto mit Farbschatten (rot nach lila Abschnitt), Podcast wie Konzept 1, Ergebnisse als 3×2-Raster. Gestrichen: zentrierter Aufbau, halber Bildschirm, Story-Zeitleiste (Story später für Über mich). Neu: 1 Editorial, 2 Salon, 3 Bewegung, 4 Bento, 5 Kapitel; Bausteine in `shared/system.css` und `shared/system.js`, Seiten erzeugt mit `shared/build.py`. Runde 3 liegt in `archiv-runde-3/`.
- **Runde 5 (27.11.2026):** Favorit Konzept Bewegung (Schrift E, laufendes Banner, Weglinie bei „Das mache ich anders“), Konzept 1 bleibt als Vergleich. Creme war auf ganzen Flächen zu grell, neu: Eierschale #F1E8D8 oder Hell nur als Kasten. Die drei Wege heißen Free Guide → Umbau → Neubau, formuliert als Situation („Wenn du …“); der Strategie-Infocall ist keine eigene Karte, sondern die Tür vor Umbau und Neubau. Keine Preise auf der Startseite, die stehen später auf eigenen Verkaufsseiten. Neuer Abschnitt „Zusammenarbeit“ mit dem, was Kundinnen spiegeln (ohne erfundene Zitate). Inspiration: premium-design.boutique (Situations-Überschriften, Erstgespräch als durchgehender Button). Neu: 2 Bewegung, 3 Selbstcheck, 4 Türen, 5 Roter Faden; erzeugt mit `shared/build.py`, Bausteine in `shared/bausteine.py`. Runde 4 in `archiv-runde-4/`.
- **Runde 6 (28.11.2026):** Der Selbstcheck aus Runde 5 wird zum Herzstück, Konzept Roter Faden fällt weg (Story-Aufbau später für „Über mich“), aus Türen bleiben die großen nebeneinanderstehenden Wege, aber ohne Fotos. Keine hellen Boxen auf Lila: Inhalte stehen direkt auf der Fläche. Neue Reihenfolge: Hero → Laufband → „Kennst du das?“ (was alle Wunschkunden verbindet, dazu der Satz zur Garantie) → Selbstcheck (sieben Fragen in vier Etappen: Einchecken, Schmerzpunkt, Ziel, Weg; Ergebnis mit Zusammenfassung, Weg und Engpass; bei „Hobby“ ehrlich: dann brauchst du mich wahrscheinlich nicht) → drei Wege als randlose Spalten, die passende geht auf → Strategie-Infocall als eigene Zeile → wie bisher. „Über mich“ mit Katharinas eigenem Weg (erstes Business vor drei Jahren, Vertrieb und Führung in der Bank, eigener Umbau abgeschlossen). Drei Varianten: 2 Gespräch, 3 Reise, 4 Spiegel; 1 Bewegung als Vergleich. Logik in `shared/selbstcheck.js`, Runde 5 in `archiv-runde-5/`.
- **Runde 7 (02.12.2026):** Spiegel ist die Grundlage (Feedback von Katharina und ihrem Freund). „Kennst du das?“ ohne Garantie-Text, Aussagen rechts in Poppins; der Garantie-Satz steht jetzt im Abschluss. Selbstcheck: Antworten immer untereinander, nach jedem Klick rechts die Rückmeldung genau zu dieser Antwort, weiter erst mit „Weiter“; am Ende eine Auswertung als Text (was schon gut ist, wo das meiste Potenzial liegt, Ziel) und die Empfehlung mit Begründung. Die drei Wege wie bei Bewegung als Karten im roten Rahmen, die aktive bzw. empfohlene Karte geht auf („Deine Empfehlung“), die anderen zeigen dann nur Ziffer und Überschrift. Infocall im selben Rot mit feiner Butter-Linie: „Du willst eine persönliche Analyse, wo du gerade stehst?“ Neue Überschrift: „Ein Business, das gebucht wird. Und der Skill, mit dem du weiter wächst.“ Sprache: einfach, menschlich, leicht Denglisch, konkret statt Floskeln (siehe PRODUCT.md). Logik in `shared/selbstcheck2.js`, Runde 6 in `archiv-runde-6/`.
- **Runde 7b (02.12.2026), Durchsicht Aufbau und Aussagen:** Hero-Satz zurück zum 9-to-5 („gebucht statt verglichen“, „aus ‚irgendwann kündige ich‘ ein Datum“), Überschrift „Gebucht wirst du.“, Selbstcheck als Hauptbutton. Thema Zeit: neuer Punkt bei „Kennst du das?“ und neue Frage im Selbstcheck (unter 5 Stunden zu wenig, 5–6 Voraussetzung, bis 10 optimal). „Business is Calling“ in einem Satz bei den Wegen erklärt. Über mich: Business neben dem Vollzeitjob in der Bank, Studium Personal- und Business-Coaching, Start 2023 (zu bestätigen). Veranstaltungen mit dem We Are Worthy Retreat (7.–10. März 2027, Reichenbach). Abschluss: „Aus ‚irgendwann kündige ich‘ wird ein Datum.“ Bewusst später: Angebotsseiten mit Details und FAQ, Kundenstimmen, neuer Business-Podcast (Mitte 2027); bis dahin bleibt der alte Podcast mit sachlicher Beschreibung.
- Erst wenn das UI-Design steht, folgt der Astro-Aufbau.
- Astro-Projekt unter `web/`, umgesetzt am 04.12.2026. Eine eigene Styleguide-Seite entfällt, `DESIGN.md` und `design/website/vorlage.html` erfüllen den Zweck.
- Nicht übernehmen: Medien aus der Wix-Bibliothek (Stockfoto im Mentoring-Teaser, Papierkanten-Form) – Lizenz nur für Wix-Seiten. Papierkante neu zeichnen, Teaserbild durch eigenes Foto ersetzen.
- Poppins lokal einbinden (DSGVO), nicht von Google laden.

### Phase 3 – Inhaltsseiten (ohne Wix-Funktionen)
Reihenfolge: 1:1 Business is Calling → Über mich → Veranstaltungen (Buchung per PDF-Link) → Linktree → Impressum/Datenschutz.
- **Veranstaltungen (16.12.2026):** Entwürfe fertig in `design/konzepte/veranstaltungen/` (erzeugt mit `build.py`). Gewählt: `2-final.html` mit dem WE ARE WORTHY Retreat als gestanztem rotem Ticket auf Butter (Button „I'M WORTHY“ zur Buchungsseite, dazu PDF und Podcast-Folge). Keine eigene Retreat-Unterseite, spätere Webinare und Workshops bekommen eine eigene Seite mit Buchung. Nächster Schritt: Seite nach `design/website/veranstaltungen.html` übernehmen, Ticket als Baustein in `website.css` und `DESIGN.md`, dann Astro (jede Veranstaltung als eigene Datei, vergangene rutschen automatisch in den Rückblick).
- **Nach dem Retreat (ab 10.03.2027):** Seite auf den Rückblick aus `5-final.html` umstellen. Das Ticket reißt ab und bekommt den Stempel „War dabei“. Vorher sammeln: Fotos vom Retreat und Stimmen der Teilnehmerinnen (Vorname, Foto, kurzes Feedback). Auf Startseite und Über mich den Text bei „Als Nächstes“ tauschen, der Menüpunkt bleibt.
Seitentexte als Astro-Inhalte im Repo. Bisherige URLs bleiben gleich. CTAs „Strategie-Infocall buchen“ bleiben bis Phase 4 offen.
- **Linktree (16.12.2026):** fertig in `design/website/linktree.html` nach drei Entwurfsrunden (`design/konzepte/linktree/`, gewählt Runde 3 Variante E). Arbeitsfoto oben mit Aubergine-Schatten, rundes Porträt auf der Kante, Satz „Mit deiner Persönlichkeit zum Coaching-Business, das gebucht wird.“, Icons für fünf Plattformen, Retreat als Ticket, dann Kostenloser Social Media Guide, 1:1 Mentoring, Website, Strategie-Infocall. Das Laptop-Foto (`img/arbeit-laptop.jpg`) ist ein Platzhalter und kommt aufs Shooting. Ab März 2027 Retreat-Ticket gegen „Veranstaltungen“ tauschen.
- **Datenschutz (19.12.2026):** fertig in `design/website/datenschutz.html`, Entwürfe in `design/konzepte/datenschutz/` (gewählt Konzept 3, Verzeichnis mit fünf Kapiteln). Text ist der alte Wix-Text in Ich- und Du-Form, erzeugt mit `design/konzepte/datenschutz/text.py`. Neuer Text vor dem Launch, siehe Phase 5.
- **404 (19.12.2026):** fertig in `design/website/404.html`, Entwürfe in `design/konzepte/404/` (gewählt Konzept 3, Wegweiser). Kopf und drei Wege weiter (1:1 Mentoring, Free Guide, Über mich) passen am Laptop auf einen Bildschirm, ohne Abschluss. Für Astro: Die Seite wird unter beliebigen Adressen ausgeliefert, deshalb brauchen Links, Bilder, Styles und Skripte dort absolute Pfade (`/guide`, nicht `guide.html`).
- **Anmeldung (19.12.2026):** fertig in `design/website/postfach.html` (Guide und Events), `bestaetigt.html` (Guide, mit Download und leisem Link zum Infocall), `dabei.html` (Events) und `abgemeldet.html` (alle). Nicht im Menü, noindex. Entwürfe in `design/konzepte/anmeldung/` (zwei Runden, gewählt Konzept 3, Persönlich). Die Formulare auf Guide- und Veranstaltungsseite führen nach dem Absenden auf `postfach.html`, verschickt wird noch nichts. Der Guide liegt als PDF in `design/website/downloads/`. Das Postfach-Foto (Laptop und Eiskaffee) ist ein Platzhalter und kommt aufs Shooting.
- **Noch offen (Stand 19.12.2026), in dieser Reihenfolge:** Bei Impressum und Datenschutz gestalten wir, die Texte kommen von einem Rechtstexte-Anbieter oder einer Anwältin. Dazu eine Wortmarke mit Favicon, weil Launch, Vorschaubilder und E-Mail-Kopf sie brauchen.
- **Fotoliste fürs Shooting:** aus allen Seiten sammeln, welche Bildplätze es gibt und in welchem Format, damit Katharina das Shooting Anfang 2027 gezielt buchen kann. Schon bekannt: ein Arbeitsfoto quer von oben (Laptop, Kaffee) als Kopfbild für den Linktree, und ein Foto für die Seite „Schau in dein Postfach“ (bisher dasselbe Laptop-Foto, hochkant).

### Phase 4 – Eigenes Backend, dann Guide und Infocall-Buchung
Technik und Details werden geklärt, wenn es so weit ist. Nötige Funktionen:
- **Strategie-Infocall:** Termine anzeigen und buchen (45 Minuten, Zoom).
- **Free Guide:** Anmeldung mit Newsletter-Einwilligung, Guide kommt per Mail.
- **Kontaktverwaltung** für Anmeldungen und Buchungen.
- **Event-Newsletter:** Anmeldung auf `/veranstaltungen`, Mails nur bei neuen Webinaren, Workshops und Retreats (seit 14.12.2026).
- **Anmeldung und Bezahlung für eigene Veranstaltungen** (Webinare, Workshops, Retreats) direkt über die eigene Website statt über externe Buchungsseiten. Offen, wie genau (seit 14.12.2026).

**E-Mail-Ablauf (Vorschlag 16.12.2026, noch nicht entschieden):**
- Eine Bestätigungsmail (Double-Opt-in) mit einer Gestaltungsvorlage. Der Text richtet sich nach der Quelle: Guide („Ein Klick noch, dann ist dein Guide da“, mit klarem Satz zur Newsletter-Einwilligung) oder Veranstaltungen („Ein Klick, dann erfährst du als Erste von neuen Events“).
- Guide (entschieden 19.12.2026): Formular auf der Guide-Seite mit Einwilligung → Seite „Schau in dein Postfach“ (nur Info, kein Klick) → Bestätigungsmail mit einem Button „Ja, schick mir meinen Guide“ (dieser Klick ist das Double-Opt-in) → Seite „Bestätigt, dein Guide ist da“ mit Download und Hinweis auf den Infocall → Guide-Mail mit Download-Link zum Wiederfinden → drei bis vier Nachfass-Mails über etwa zwei Wochen, die zum Infocall führen. Keine Extra-Seite mit Haken (der Haken sitzt im Formular). Kein PDF-Anhang, sondern Link (Spam). Guide in der Bestätigungsmail selbst nur, wenn die Anwältin es freigibt.
- Veranstaltungen: Formular → „Schau in dein Postfach“ (dieselbe Seite) → Bestätigung → Variante der Bestätigt-Seite („Du bist dabei“) → Willkommensmail (was kommt, wie oft, nächstes Event).
- Eine Kontaktliste, jede Person mit Markierung, woher sie kam. Keine getrennten Listen.
- Vorher zu entscheiden: Was bekommen Newsletter-Abonnentinnen regelmäßig? Bisher gibt es nur Mails zu neuen Events, wer den Guide holt, willigt aber in „den Newsletter“ ein.
- Abmeldung: Link in jeder Mail, ein Klick meldet sofort ab (ohne zweite Bestätigung, Vorgabe von Gmail und Yahoo), danach die Seite „Du bist abgemeldet“.
- Seiten für die Anmeldung stehen im Design (Phase 3): `postfach.html`, `bestaetigt.html`, `dabei.html`, `abgemeldet.html`. Beim Anbinden die Weiterleitungen des Newsletter-Tools auf diese Seiten setzen und im Formular-Skript (`[data-signup]` in `website.js`) statt der Weiterleitung die echte Anmeldung absenden.
- Offen: eine Seite für abgelaufene oder schon benutzte Bestätigungslinks (z. B. „Der Link ist abgelaufen, trag dich einfach neu ein“). Erst bauen, wenn klar ist, was das Newsletter-Tool dafür anbietet.
- Offen: Das Guide-PDF liegt unter einer festen Adresse und ist ohne Anmeldung erreichbar, wenn jemand den Link kennt. Entscheiden, ob das reicht oder ob der Download über einen Link mit Ablaufdatum aus dem Newsletter-Tool läuft.
- Ausgangsmaterial: der Text der bisherigen Wix-Bestätigungsmail und Katharinas Entwurf der Guide-Mail (bringt sie mit).

**Außerdem für Phase 4:**
- Tools auswählen (Newsletter, Infocall-Buchung, Bezahlung), Server in der EU, gut verbindbar. Erst eine Entscheidungsvorlage, dann wählen.
- Eigene Absenderadresse (z. B. hallo@katharinaniesche.de) mit SPF, DKIM und DMARC, damit die Mails nicht im Spam landen.
- Bestehende Kontakte aus Wix mit Einwilligungsnachweis (Zeitpunkt, Quelle) exportieren, sonst dürfen sie nicht weiter angeschrieben werden.
- Infocall: Bestätigungsmail, Erinnerung am Vortag, eventuell kurzer Fragebogen vorab.
- AGB für 1:1 und Veranstaltungen, Widerrufsbelehrung (viele Kundinnen kaufen als Privatperson). Rechnungen und Steuer mit der Steuerberatung klären, vor dem 1. Juni 2027.
- Alle fertigen Seiten aus `design/website/` nach Astro übernehmen. ✅ erledigt 23.12.2026

### Phase 5 – Launch
- `/1-1-business-aufbau` → `/#wege` (entschieden 23.12.2026), weil aus der einen Verkaufsseite `/neubau` und `/umbau` geworden sind.
- Gestrichene Seiten: Weiterleitungen laut `archive/inventory.md` (Event-Seiten → `/veranstaltungen`, Profil → `/ueber-mich`, Blog, Programme, Spenden, Preispläne → `/`).
- SEO: Titles/Descriptions aus dem Archiv übernehmen, Sitemap, OG-Bilder.
- Eigenen Server mit Standort in Deutschland mieten und einrichten.
- Vor der Kündigung von Wix klären, ob Domain und Mailadressen dort liegen, und Kontakte exportieren.
- In `web/src/data/links.ts` darf kein `OFFEN` mehr stehen.
- Suchmaschinen-Sperre der Testseite in `web/nginx/default.conf` entfernen.
- Vollständige Abnahme in der Vorschau, dann die Domain umschalten und Wix kündigen.
- Statistik am besten ohne Cookies, dann bleibt der Cookie-Banner einfach.
- Link „Cookie-Einstellungen“ im Footer aller Seiten, im Linktree und in der Datenschutzerklärung, damit man die Einwilligung jederzeit ändern oder widerrufen kann (von Katharina gewünscht, 19.12.2026).
- **Datenschutzerklärung neu erstellen** (seit 19.12.2026): Auf der Seite steht bis dahin der alte Wix-Text (Stand 25.10.2026) in Ich- und Du-Form. Er nennt noch Wix (Hosting, Bookings, Statistik, Newsletter, Mitgliederbereich) und Usercentrics, aber nicht Google Fonts. Sobald Server, Newsletter, Buchung und Statistik feststehen, neuen Text über Datenschutz-Generator.de oder eine Anwältin erstellen, nicht von Claude schreiben lassen. Danach nur den Text austauschen, Layout und Bausteine bleiben.

### Nach dem Launch (gesammelt 16.12.2026)
Eigene Projekte, die auf der fertigen Website aufbauen. Alles im Branding aus `DESIGN.md`. Die Abhakliste dazu steht in Notion.
- **Verkaufsseiten** für Umbau und Neubau mit Preis, Details, FAQ und direkter Bezahlung, dazu eine Danke-Seite nach dem Kauf.
- **Flyer** (beidseitig, zum Auslegen) und **Visitenkarte**, ganz neu, mit QR-Code zum Guide.
- **Logo** über die Wortmarke hinaus, falls gewünscht.
- **Content und Instagram:** Profil analysieren, Bio, Farben, Strategie, Canva-Vorlagen.
- **Podcast-Seite:** eigene Seite für den Podcast, ohne Priorität. Bis dahin ist „Mein Podcast“ im Footer ausgeblendet (23.12.2026) und kommt mit der Seite zurück.
- **Business-Podcast:** Name, Cover, Intro und Outro, Trailer, Beschreibung, erste Folgen. Ziel: spätestens 1. Juni 2027. Danach den Podcast-Abschnitt der Website umstellen.
- **Arbeitsmaterial:** Folienvorlage für Webinare und Workshops, E-Mail-Signatur, Vorlagen für Rechnung und Angebot, Willkommenspaket für neue 1:1-Kundinnen, ein fester Ablauf zum Sammeln von Kundenstimmen.

## Verifikation
- Phase 1: Jede URL aus den Wix-Sitemaps hat einen Archiv-Eintrag mit Entscheidung.
- Phase 0: Kurzcheck im Dashboard ohne Haken (oder Plan wird angepasst).
- Phase 4: Testanmeldung für den Guide und Testbuchung des Infocalls einmal komplett durchgespielt.
- Phase 2–4: Jede Seite im Browser auf 1440 px und 375 px geprüft, gegen Archiv-Screenshots abgeglichen; Kontrast ≥ 4,5:1; Formulare/Buchung in der Vorschau einmal komplett durchgespielt; Lighthouse für Performance/Accessibility/SEO.
- Phase 5: Alle alten URLs liefern 200 oder 301; Impressum/Datenschutz erreichbar; Cookie-Banner blockiert Tracking bis zur Zustimmung.
