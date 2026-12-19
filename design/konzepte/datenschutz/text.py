"""Datenschutztext aus dem Archiv, umgestellt auf „ich“ und „du“ (mit Katharina abgesprochen, 19.12.2026).

Quelle: archive/pages/datenschutz/content.md (alte Wix-Seite, Stand 25. Oktober 2026, erstellt mit
Datenschutz-Generator.de). Sonst bleibt der Text 1:1. Jede Ersetzung muss genau einmal passen, sonst
bricht das Skript ab. So bleibt nachvollziehbar, was sich gegenüber dem Original geändert hat.
Der Text beschreibt noch die Wix-Technik und muss vor dem Launch neu erstellt werden (docs/plan.md).
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "archive/pages/datenschutz/content.md"

# (alt, neu), in dieser Reihenfolge angewendet, jede genau einmal
REPLACE = [
    # Präambel
    ("möchten wir Sie darüber aufklären, welche Arten Ihrer personenbezogenen", "möchte ich dich darüber aufklären, welche Arten deiner personenbezogenen"),
    ("bezeichnet) wir zu welchen Zwecken und in welchem Umfang verarbeiten.", "bezeichnet) ich zu welchen Zwecken und in welchem Umfang verarbeite."),
    ("alle von uns durchgeführten", "alle von mir durchgeführten"),
    ("Erbringung unserer Leistungen als auch insbesondere auf unseren Webseiten", "Erbringung meiner Leistungen als auch insbesondere auf meinen Webseiten"),
    ("z. B. unserer Social-Media-Profile", "z. B. meiner Social-Media-Profile"),
    # Rechtsgrundlagen
    ("Im Folgenden erhalten Sie eine Übersicht der Rechtsgrundlagen der DSGVO, auf deren Basis wir personenbezogene Daten verarbeiten. Bitte nehmen Sie zur Kenntnis, dass neben den Regelungen der DSGVO nationale Datenschutzvorgaben in Ihrem bzw. unserem Wohn- oder Sitzland gelten können. Sollten ferner im Einzelfall speziellere Rechtsgrundlagen maßgeblich sein, teilen wir Ihnen diese",
     "Im Folgenden erhältst du eine Übersicht der Rechtsgrundlagen der DSGVO, auf deren Basis ich personenbezogene Daten verarbeite. Bitte nimm zur Kenntnis, dass neben den Regelungen der DSGVO nationale Datenschutzvorgaben in deinem bzw. meinem Wohn- oder Sitzland gelten können. Sollten ferner im Einzelfall speziellere Rechtsgrundlagen maßgeblich sein, teile ich dir diese"),
    ("Aus diesem Grund bitten wir Sie zu beachten", "Aus diesem Grund bitte ich dich zu beachten"),
    # Speicherung und Löschung
    ("Wir löschen personenbezogene Daten, die wir verarbeiten,", "Ich lösche personenbezogene Daten, die ich verarbeite,"),
    ("Unsere Datenschutzhinweise enthalten", "Meine Datenschutzhinweise enthalten"),
    ("verarbeiten wir ausschließlich zu den Gründen", "verarbeite ich ausschließlich zu den Gründen"),
    # Rechte
    ("Ihnen stehen als Betroffene", "Dir stehen als Betroffene"),
    ("Widerspruchsrecht: Sie haben das Recht, aus Gründen, die sich aus Ihrer besonderen Situation ergeben, jederzeit gegen die Verarbeitung der Sie betreffenden",
     "Widerspruchsrecht: Du hast das Recht, aus Gründen, die sich aus deiner besonderen Situation ergeben, jederzeit gegen die Verarbeitung der dich betreffenden"),
    ("Werden die Sie betreffenden personenbezogenen Daten verarbeitet, um Direktwerbung zu betreiben, haben Sie das Recht, jederzeit Widerspruch gegen die Verarbeitung der Sie betreffenden",
     "Werden die dich betreffenden personenbezogenen Daten verarbeitet, um Direktwerbung zu betreiben, hast du das Recht, jederzeit Widerspruch gegen die Verarbeitung der dich betreffenden"),
    ("Einwilligungen:** Sie haben das Recht", "Einwilligungen:** Du hast das Recht"),
    ("Auskunftsrecht:** Sie haben das Recht", "Auskunftsrecht:** Du hast das Recht"),
    ("Berichtigung:** Sie haben entsprechend den gesetzlichen Vorgaben das Recht, die Vervollständigung der Sie betreffenden Daten oder die Berichtigung der Sie betreffenden",
     "Berichtigung:** Du hast entsprechend den gesetzlichen Vorgaben das Recht, die Vervollständigung der dich betreffenden Daten oder die Berichtigung der dich betreffenden"),
    ("Verarbeitung:** Sie haben nach Maßgabe der gesetzlichen Vorgaben das Recht, zu verlangen, dass Sie betreffende",
     "Verarbeitung:** Du hast nach Maßgabe der gesetzlichen Vorgaben das Recht, zu verlangen, dass dich betreffende"),
    ("Datenübertragbarkeit:** Sie haben das Recht, Sie betreffende Daten, die Sie uns bereitgestellt haben,",
     "Datenübertragbarkeit:** Du hast das Recht, dich betreffende Daten, die du mir bereitgestellt hast,"),
    ("Rechtsbehelfs haben Sie das Recht auf Beschwerde bei einer Datenschutzaufsichtsbehörde, wenn Sie der Ansicht sind, dass die Verarbeitung Ihrer personenbezogenen",
     "Rechtsbehelfs hast du das Recht auf Beschwerde bei einer Datenschutzaufsichtsbehörde, wenn du der Ansicht bist, dass die Verarbeitung deiner personenbezogenen"),
    ("Mitgliedstaat Ihres gewöhnlichen Aufenthaltsorts, Ihres Arbeitsplatzes", "Mitgliedstaat deines gewöhnlichen Aufenthaltsorts, deines Arbeitsplatzes"),
    # Geschäftliche Leistungen
    ("Wir verarbeiten personenbezogene Daten unserer Vertrags- und Geschäftspartner", "Ich verarbeite personenbezogene Daten meiner Vertrags- und Geschäftspartner"),
    ("Erfüllung unserer vertraglichen Haupt-", "Erfüllung meiner vertraglichen Haupt-"),
    ("Soweit erforderlich, verarbeiten wir auch Daten, die uns im Rahmen", "Soweit erforderlich, verarbeite ich auch Daten, die mir im Rahmen"),
    ("Darüber hinaus verarbeiten wir die Daten zur Wahrung unserer Rechte", "Darüber hinaus verarbeite ich die Daten zur Wahrung meiner Rechte"),
    ("auf Grundlage unserer berechtigten Interessen an einer ordnungsgemäßen Geschäftsführung", "auf Grundlage meiner berechtigten Interessen an einer ordnungsgemäßen Geschäftsführung"),
    ("Schutz unseres Geschäftsbetriebs und unserer Vertragspartner", "Schutz meines Geschäftsbetriebs und meiner Vertragspartner"),
    ("Marketingzwecken, informieren wir gesondert", "Marketingzwecken, informiere ich gesondert"),
    ("teilen wir den Vertragspartnern", "teile ich den Vertragspartnern"),
    ("übermittelt wurden, löschen wir nach Abschluss", "übermittelt wurden, lösche ich nach Abschluss"),
    ("zur Wahrung unserer berechtigten Interessen an einer ordnungsgemäßen und effizienten", "zur Wahrung meiner berechtigten Interessen an einer ordnungsgemäßen und effizienten"),
    ("Weiterentwicklung unseres Geschäftsbetriebs", "Weiterentwicklung meines Geschäftsbetriebs"),
    ("Wahrung unserer unternehmerischen", "Wahrung meiner unternehmerischen"),
    # Webhosting
    ("Wir verarbeiten die Daten der Nutzer, um ihnen unsere Online-Dienste zur Verfügung stellen zu können. Zu diesem Zweck verarbeiten wir die IP-Adresse",
     "Ich verarbeite die Daten der Nutzer, um ihnen meine Online-Dienste zur Verfügung stellen zu können. Zu diesem Zweck verarbeite ich die IP-Adresse"),
    ("Funktionen unserer Online-Dienste", "Funktionen meiner Online-Dienste"),
    ('nutzen wir Speicherplatz, Rechenkapazität und Software, die wir von einem entsprechenden Serveranbieter (auch "Webhoster" genannt) mieten oder',
     'nutze ich Speicherplatz, Rechenkapazität und Software, die ich von einem entsprechenden Serveranbieter (auch "Webhoster" genannt) miete oder'),
    ("Der Zugriff auf unser Onlineangebot", "Der Zugriff auf mein Onlineangebot"),
    # Cookies
    ("Wir verwenden Cookies gemäß den gesetzlichen Vorschriften. Dazu holen wir, wenn erforderlich, vorab die Zustimmung der Nutzer ein. Ist eine Zustimmung nicht notwendig, setzen wir auf unsere berechtigten Interessen.",
     "Ich verwende Cookies gemäß den gesetzlichen Vorschriften. Dazu hole ich, wenn erforderlich, vorab die Zustimmung der Nutzer ein. Ist eine Zustimmung nicht notwendig, setze ich auf meine berechtigten Interessen."),
    ("Sicherheit unseres Onlineangebots. Die Einwilligung kann jederzeit widerrufen werden. Wir informieren klar",
     "Sicherheit meines Onlineangebots. Die Einwilligung kann jederzeit widerrufen werden. Ich informiere klar"),
    ("Ob wir personenbezogene Daten mithilfe von Cookies verarbeiten,", "Ob ich personenbezogene Daten mithilfe von Cookies verarbeite,"),
    ("Ohne Einwilligung stützen wir uns auf unsere berechtigten", "Ohne Einwilligung stütze ich mich auf meine berechtigten"),
    ("Sofern wir Nutzern keine expliziten Angaben zur Art und Speicherdauer von Cookies mitteilen", "Sofern ich Nutzern keine expliziten Angaben zur Art und Speicherdauer von Cookies mitteile"),
    ("Wir setzen eine Einwilligungs-Management-Lösung ein", "Ich setze eine Einwilligungs-Management-Lösung ein"),
    # Kontakt
    ("Bei der Kontaktaufnahme mit uns (z. B.", "Bei der Kontaktaufnahme mit mir (z. B."),
    ("über unser Kontaktformular, per E-Mail oder anderen Kommunikationswegen, verarbeiten wir die uns übermittelten",
     "über mein Kontaktformular, per E-Mail oder anderen Kommunikationswegen, verarbeite ich die mir übermittelten"),
    ("Informationen, die uns mitgeteilt werden", "Informationen, die mir mitgeteilt werden"),
    ("Wir nutzen diese Daten ausschließlich", "Ich nutze diese Daten ausschließlich"),
    # Terminbuchung
    ("Über unser Onlineangebot können Termine", "Über mein Onlineangebot können Termine"),
    ("Dabei verarbeiten wir die im Buchungsformular", "Dabei verarbeite ich die im Buchungsformular"),
    ("mit unserem Kalender synchronisiert", "mit meinem Kalender synchronisiert"),
    # Videokonferenzen
    ("Coaching-Sitzungen, nutzen wir eine Videokonferenz-Plattform", "Coaching-Sitzungen, nutze ich eine Videokonferenz-Plattform"),
    # Messenger
    ("Wir nutzen Messenger zur Kommunikation, zum Beispiel wenn Sie uns über Instagram eine Direktnachricht schreiben,",
     "Ich nutze Messenger zur Kommunikation, zum Beispiel wenn du mir über Instagram eine Direktnachricht schreibst,"),
    ("Wir bitten zu beachten, dass Inhalte", "Ich bitte zu beachten, dass Inhalte"),
    ("Sie können uns alternativ jederzeit per E-Mail erreichen.", "Du kannst mich alternativ jederzeit per E-Mail erreichen."),
    # Webanalyse
    ("Wir nutzen die in unseren Website-Baukasten integrierte Statistikfunktion, um Besucherströme unseres Onlineangebotes",
     "Ich nutze die in meinen Website-Baukasten integrierte Statistikfunktion, um Besucherströme meines Onlineangebotes"),
    ("erfolgt dies nur mit Ihrer Einwilligung", "erfolgt dies nur mit deiner Einwilligung"),
    # Newsletter
    ("Wir versenden Newsletter,", "Ich versende Newsletter,"),
    ("Für die Anmeldung zu unserem Newsletter ist normalerweise die Angabe Ihrer E-Mail-Adresse ausreichend. Um Ihnen jedoch einen personalisierten Service bieten zu können, bitten wir gegebenenfalls um die Angabe Ihres Namens",
     "Für die Anmeldung zu meinem Newsletter ist normalerweise die Angabe deiner E-Mail-Adresse ausreichend. Um dir jedoch einen personalisierten Service bieten zu können, bitte ich gegebenenfalls um die Angabe deines Namens"),
    ("Wir können die ausgetragenen E-Mail-Adressen bis zu drei Jahren auf Grundlage unserer berechtigten Interessen speichern, bevor wir sie löschen,",
     "Ich kann die ausgetragenen E-Mail-Adressen bis zu drei Jahren auf Grundlage meiner berechtigten Interessen speichern, bevor ich sie lösche,"),
    ("behalten wir uns die Speicherung", "behalte ich mir die Speicherung"),
    ("Anmeldeverfahrens erfolgt auf Grundlage unserer berechtigten Interessen", "Anmeldeverfahrens erfolgt auf Grundlage meiner berechtigten Interessen"),
    ("Soweit wir einen Dienstleister mit dem Versand von E-Mails beauftragen, erfolgt dies auf Grundlage unserer berechtigten",
     "Soweit ich einen Dienstleister mit dem Versand von E-Mails beauftrage, erfolgt dies auf Grundlage meiner berechtigten"),
    ("Informationen zu uns, unseren Leistungen", "Informationen zu mir, meinen Leistungen"),
    ("Sie können den Empfang unseres Newsletters jederzeit kündigen, d. h. Ihre Einwilligungen widerrufen, bzw. dem weiteren Empfang widersprechen. Einen Link zur Kündigung des Newsletters finden Sie entweder am Ende eines jeden Newsletters oder können sonst",
     "Du kannst den Empfang meines Newsletters jederzeit kündigen, d. h. deine Einwilligungen widerrufen, bzw. dem weiteren Empfang widersprechen. Einen Link zur Kündigung des Newsletters findest du entweder am Ende eines jeden Newsletters oder kannst sonst"),
    ("von unserem bzw. dessen Server, sofern wir einen Versanddienstleister einsetzen,", "von meinem bzw. dessen Server, sofern ich einen Versanddienstleister einsetze,"),
    ("Angaben zum Browser und Ihrem System, als auch Ihre IP-Adresse", "Angaben zum Browser und deinem System, als auch deine IP-Adresse"),
    # Social Media
    ("Wir unterhalten Onlinepräsenzen innerhalb sozialer Netzwerke und verarbeiten in diesem Rahmen", "Ich unterhalte Onlinepräsenzen innerhalb sozialer Netzwerke und verarbeite in diesem Rahmen"),
    ("Informationen über uns anzubieten", "Informationen über mich anzubieten"),
    ("Wir weisen darauf hin, dass dabei", "Ich weise darauf hin, dass dabei"),
    ("verweisen wir auf die Datenschutzerklärungen", "verweise ich auf die Datenschutzerklärungen"),
    ("Betroffenenrechten weisen wir darauf hin", "Betroffenenrechten weise ich darauf hin"),
    ("Sollten Sie dennoch Hilfe benötigen, dann können Sie sich an uns wenden.", "Solltest du dennoch Hilfe benötigen, dann kannst du dich an mich wenden."),
    # Änderung
    ("Wir bitten Sie, sich regelmäßig über den Inhalt unserer Datenschutzerklärung zu informieren. Wir passen die Datenschutzerklärung an, sobald die Änderungen der von uns durchgeführten Datenverarbeitungen dies erforderlich machen. Wir informieren Sie, sobald durch die Änderungen eine Mitwirkungshandlung Ihrerseits",
     "Ich bitte dich, dich regelmäßig über den Inhalt meiner Datenschutzerklärung zu informieren. Ich passe die Datenschutzerklärung an, sobald die Änderungen der von mir durchgeführten Datenverarbeitungen dies erforderlich machen. Ich informiere dich, sobald durch die Änderungen eine Mitwirkungshandlung deinerseits"),
    ("Sofern wir in dieser Datenschutzerklärung Adressen und Kontaktinformationen von Unternehmen und Organisationen angeben, bitten wir zu beachten, dass die Adressen sich über die Zeit ändern können und bitten die Angaben",
     "Sofern ich in dieser Datenschutzerklärung Adressen und Kontaktinformationen von Unternehmen und Organisationen angebe, bitte ich zu beachten, dass die Adressen sich über die Zeit ändern können und bitte die Angaben"),
    # Begriffe
    ("In diesem Abschnitt erhalten Sie eine Übersicht", "In diesem Abschnitt erhältst du eine Übersicht"),
]
# Kommt mehrfach vor, überall gleich
REPLACE_ALL = [("unseres Onlineangebotes", "meines Onlineangebotes")]

# Abschnitte der Seite in der Reihenfolge des Originals: (id, Titel im Original)
# „Verantwortlicher“ steht in der Visitenkarte, die drei kurzen Listen gehören zur Übersicht.
SECTIONS = [
    ("praeambel", "Präambel"),
    ("uebersicht", "Übersicht der Verarbeitungen"),
    ("rechtsgrundlagen", "Maßgebliche Rechtsgrundlagen"),
    ("speicherung", "Allgemeine Informationen zur Datenspeicherung und Löschung"),
    ("rechte", "Rechte der betroffenen Personen"),
    ("geschaeftliche-leistungen", "Geschäftliche Leistungen"),
    ("hosting", "Bereitstellung des Onlineangebots und Webhosting"),
    ("cookies", "Einsatz von Cookies"),
    ("kontakt", "Kontakt- und Anfrageverwaltung"),
    ("nutzerkonto", "Registrierung, Anmeldung und Nutzerkonto"),
    ("terminbuchung", "Online-Terminbuchung"),
    ("videokonferenzen", "Videokonferenzen und Onlinemeetings"),
    ("messenger", "Kommunikation via Messenger"),
    ("webanalyse", "Webanalyse und Reichweitenmessung"),
    ("newsletter", "Newsletter und elektronische Benachrichtigungen"),
    ("social-media", "Präsenzen in sozialen Netzwerken (Social Media)"),
    ("aenderung", "Änderung und Aktualisierung"),
    ("begriffe", "Begriffsdefinitionen"),
]
SUBHEADS = {"Arten der verarbeiteten Daten", "Kategorien betroffener Personen", "Zwecke der Verarbeitung"}
SKIP = {"Verantwortlicher"}
GENERATOR = ("Erstellt mit kostenlosem Datenschutz-Generator.de von Dr. Thomas Schwenke", "https://datenschutz-generator.de/")


def converted():
    text = SRC.read_text(encoding="utf-8")
    for old, new in REPLACE:
        n = text.count(old)
        assert n == 1, f"{n}× gefunden: {old[:70]}"
        text = text.replace(old, new)
    for old, new in REPLACE_ALL:
        assert old in text, old
        text = text.replace(old, new)
    # Anführungszeichen einheitlich deutsch: „…“
    text = re.sub(r'„([^"“\n]*)"', r"„\1“", text)
    text = re.sub(r'"([^"\n]*)"', r"„\1“", text)
    return text


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a class="rt-mail" href="\2">\1</a>', s)
    return s


def blocks(lines):
    """Markdown-Zeilen eines Abschnitts in HTML: Absätze, Listen, Zwischenüberschriften (.tag)."""
    out, para, items = [], [], []

    def flush():
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()
        if items:
            lis = "".join(f"<li>{inline(i)}</li>" for i in items)
            out.append(f'<ul class="rt-list">{lis}</ul>')
            items.clear()

    for raw in lines:
        line = raw.strip()
        if not line or line.startswith("<!--"):
            flush()
            continue
        if line.startswith("### "):
            flush()
            out.append(f'<h3 class="tag rt-sub">{inline(line[4:])}</h3>')
        elif line == "**Weitere Hinweise zu Verarbeitungsprozessen, Verfahren und Diensten:**":
            flush()
            out.append('<h3 class="tag rt-sub">Weitere Hinweise zu Verarbeitungsprozessen, Verfahren und Diensten</h3>')
        elif line.startswith("- "):
            if para:
                flush()
            items.append(line[2:].rstrip("."))
        elif items and not para:
            items[-1] += " " + line  # Fortsetzungszeile eines Listenpunkts
        else:
            para.append(line)
    flush()
    return "\n".join(out)


def sections():
    """Liefert [(nummer, id, titel, html)] in der Reihenfolge von SECTIONS."""
    text = converted()
    body = text.split("## Präambel", 1)[1]
    body = "## Präambel" + body.split("Erstellt mit kostenlosem Datenschutz-Generator.de", 1)[0]
    raw = {}
    current = None
    for line in body.splitlines():
        if line.startswith("## "):
            title = line[3:].strip()
            if title in SUBHEADS:
                raw[current].append("### " + title)
                continue
            current = title
            raw[current] = []
        else:
            raw[current].append(line)
    wanted = {t for _, t in SECTIONS} | SKIP
    assert set(raw) == wanted, set(raw) ^ wanted
    # Stand steht in der Visitenkarte
    raw["Präambel"] = [l for l in raw["Präambel"] if not l.startswith("Stand:")]
    return [(f"{i:02d}", sid, title, blocks(raw[title])) for i, (sid, title) in enumerate(SECTIONS, 1)]


def leftovers():
    """Stellen, an denen noch „wir“ oder „Sie“ stehen könnte, zum Prüfen von Hand."""
    hits = []
    for _, _, title, body in sections():
        plain = re.sub(r"<[^>]+>", "", body)
        for m in re.finditer(r"\b(wir|uns|unser\w*|Sie|Ihr\w*|Ihnen)\b", plain):
            hits.append(f"{title}: …{plain[max(0, m.start() - 50):m.end() + 30]}…")
    return hits


if __name__ == "__main__":
    for h in leftovers():
        print(h)
