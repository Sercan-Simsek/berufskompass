# Projektdokumentation

## Berufsabschluss-Kompass Rhein-Neckar

**Webanwendung zur Orientierung über Wege zum anerkannten Berufsabschluss**

| | |
|---|---|
| **Autor** | Sercan Şimşek |
| **Fachrichtung** | Fachinformatiker für Anwendungsentwicklung (Vorbereitung auf das Validierungsverfahren) |
| **Projektzeitraum** | Dezember 2026 |
| **Live-Version** | https://sercansimsek.pythonanywhere.com |
| **Quellcode** | https://github.com/Sercan-Simsek/berufskompass |

> Hinweis: Die Anwendung ist eine unverbindliche Orientierung und kein offizielles Angebot der IHK.

---

## Inhaltsverzeichnis

1. Einleitung
2. Projektplanung
3. Analysephase
4. Entwurfsphase
5. Implementierungsphase
6. Qualitätssicherung
7. Einführung und Deployment
8. Fazit
9. Anhang

---

## 1 Einleitung

### 1.1 Projektumfeld

Das Projekt habe ich als eigenständiges Lernprojekt im Rahmen meiner Vorbereitung auf das Validierungsverfahren zum Fachinformatiker für Anwendungsentwicklung umgesetzt. Ich habe die Wege zum anerkannten Berufsabschluss in Deutschland selbst durchlaufen: Anerkennung meines ausländischen Abschlusses über die IHK FOSA und das Validierungsverfahren bei der IHK Rhein-Neckar.

Die Anwendung läuft auf der Plattform PythonAnywhere. Der Quellcode ist öffentlich auf GitHub verfügbar.

### 1.2 Projektziel

Ziel war eine einfache Webanwendung, die Interessierten in drei Schritten zeigt,

- welche Wege zu einem Berufsabschluss für sie in Frage kommen,
- welche Unterlagen sie dafür vorbereiten sollten und
- wo sie die offiziellen Informationen finden.

### 1.3 Projektbegründung

Die Informationen zu Anerkennung, Externenprüfung und Validierungsverfahren sind auf viele Webseiten verteilt. Für Menschen mit geringen Deutschkenntnissen sind sie oft schwer zu verstehen. Aus eigener Erfahrung weiß ich, wie viel Zeit die Suche nach dem richtigen Weg kostet.

Die Anwendung gibt eine erste, schnelle Orientierung und verweist danach auf die zuständigen offiziellen Webseiten.

### 1.4 Projektabgrenzung

- Die Anwendung ersetzt keine persönliche Beratung und trifft keine verbindliche Entscheidung.
- Es werden keine Dokumente hochgeladen und keine Eingaben gespeichert.
- Benutzerkonten sind nicht vorgesehen.
- Die gesetzlichen Regeln werden vereinfacht abgebildet (siehe Kapitel 3.3).

### 1.5 Projektschnittstellen

- **Benutzer:** greifen über einen Webbrowser (PC oder Smartphone) zu.
- **Externe Webseiten:** Die Ergebnisseite verlinkt auf IHK FOSA, IHK Rhein-Neckar und die IHK-Lehrstellenbörse. Es gibt keine technische Schnittstelle (API) zu diesen Seiten.
- **Hosting:** PythonAnywhere stellt Webserver, Python-Umgebung und HTTPS-Zertifikat bereit.

---

## 2 Projektplanung

### 2.1 Projektphasen

| Phase | Inhalt | Geplant (h) |
|---|---|---|
| Analyse | Regeln recherchieren, Anforderungen festlegen | 1 |
| Entwurf | Ablauf, Architektur, Oberfläche planen | 1 |
| Implementierung Konsole | Erste Version als Konsolenprogramm | 3 |
| Implementierung Web | Flask, HTML-Vorlagen, CSS | 3 |
| Tests | Automatisierte Tests mit pytest | 1 |
| Eingabeprüfung | Serverseitige Validierung, Fehlerseiten | 1 |
| Deployment | Veröffentlichung auf PythonAnywhere | 1 |
| Dokumentation | README, Projektdokumentation | 2 |
| **Summe** | | **13** |

Die tatsächlich benötigte Zeit wird im Fazit (Kapitel 8.1) mit der Planung verglichen.

### 2.2 Ressourcenplanung

**Hardware:** MacBook (macOS)

**Software (alle kostenlos):**

| Software | Zweck |
|---|---|
| Python 3.15 (lokal) / 3.13 (Server) | Programmiersprache |
| Visual Studio Code | Entwicklungsumgebung |
| Flask 3.1 mit Jinja2 | Web-Framework und Template-Engine |
| pytest 9.2 | Testframework |
| Git und GitHub | Versionsverwaltung |
| PythonAnywhere (kostenloser Tarif) | Hosting |
| Google Chrome | Test im Browser |

**Hilfsmittel:** Zur Erklärung von Konzepten und Fehlermeldungen habe ich einen KI-Assistenten (Claude) genutzt. Den Code habe ich selbst geschrieben, ausgeführt und getestet.

**Kosten:** 0 €, da ausschließlich kostenlose Werkzeuge und ein kostenloser Hosting-Tarif verwendet wurden.

### 2.3 Vorgehensmodell

Ich bin **iterativ-inkrementell** vorgegangen. Jede Version war lauffähig und wurde mit Git gesichert:

1. Konsolenversion (`kompass.py`) mit Fragen und Auswertung
2. Refactoring: Trennung von Logik (`logik.py`) und Bedienung
3. Weboberfläche mit Flask
4. Automatisierte Tests
5. Serverseitige Eingabeprüfung und Fehlerseiten
6. Deployment, Datenschutzhinweis und Dokumentation

Der Vorteil: Fehler fallen früh auf, und es gibt nach jedem Schritt ein funktionierendes Zwischenergebnis.

---

## 3 Analysephase

### 3.1 Ist-Analyse

Wer ohne deutschen Berufsabschluss arbeitet, muss heute selbst herausfinden, welcher Weg passt. Dafür muss man mehrere Webseiten lesen (IHK, Anerkennungsportale, Gesetzestexte) und die Voraussetzungen selbst vergleichen. Eine einfache, schnelle Vorab-Prüfung gibt es nicht.

### 3.2 Zielgruppe

- Menschen mit Berufserfahrung, aber ohne deutschen Berufsabschluss
- Menschen mit ausländischem Abschluss
- Häufig mit mittleren Deutschkenntnissen; deshalb einfache Sprache und kurze Fragen

### 3.3 Fachliche Regeln

| Weg | Voraussetzung in der Anwendung | Grundlage |
|---|---|---|
| Anerkennung | Ausländischer Berufsabschluss vorhanden | Berufsqualifikationsfeststellungsgesetz (BQFG), zuständig: IHK FOSA |
| Weiterbildung | Deutscher Abschluss im Beruf vorhanden | z. B. Fachwirt, Meister |
| Externenprüfung | Kein deutscher Abschluss, Berufserfahrung mindestens das 1,5-Fache der Ausbildungsdauer | § 45 Abs. 2 BBiG |
| Validierungsverfahren | Wie Externenprüfung, zusätzlich mindestens 25 Jahre alt und Wohnsitz in Deutschland | § 50b BBiG |
| Ausbildung | Kein deutscher Abschluss und zu wenig Berufserfahrung | duale Berufsausbildung |

**Vereinfachung:** Das Gesetz erlaubt für die Validierung auch Personen ohne Wohnsitz in Deutschland, wenn sie mindestens die Hälfte ihrer Berufserfahrung in Deutschland erworben haben. Diese Sonderregel ist in Version 1 nicht abgebildet (siehe Ausblick).

### 3.4 Anwendungsfälle

| Nr. | Anwendungsfall | Beschreibung |
|---|---|---|
| UC1 | Fragebogen ausfüllen | Der Benutzer beantwortet die Fragen in drei Schritten. |
| UC2 | Ergebnis ansehen | Die Anwendung zeigt die passenden Wege als Karten. |
| UC3 | Informationen öffnen | Der Benutzer öffnet die offizielle Webseite eines Weges. |
| UC4 | Unterlagen abhaken | Der Benutzer hakt in der Checkliste ab, was er schon hat. |
| UC5 | Neu starten | Der Benutzer startet eine neue Prüfung. |

### 3.5 Anforderungen

**Funktionale Anforderungen**

| Nr. | Anforderung |
|---|---|
| F1 | Abfrage von Alter, Wohnsitz, Region, Beruf, Abschlüssen, Ausbildungsdauer und Berufserfahrung |
| F2 | Auswertung nach den Regeln aus Kapitel 3.3 |
| F3 | Anzeige der benötigten Berufserfahrung im Vergleich zur eigenen |
| F4 | Link zur offiziellen Informationsseite je Weg |
| F5 | Checkliste der benötigten Unterlagen je Weg |
| F6 | Hinweis auf www.ihk.de für Personen außerhalb der Region Rhein-Neckar |

**Nichtfunktionale Anforderungen**

| Nr. | Anforderung |
|---|---|
| N1 | Bedienbarkeit: einfache Sprache, wenige Fragen, klare Schritte |
| N2 | Datenschutz: keine Speicherung, kein Upload, keine Cookies |
| N3 | Robustheit: falsche Eingaben führen nicht zum Absturz |
| N4 | Wartbarkeit: Logik und Darstellung getrennt, automatisierte Tests |
| N5 | Nutzbar auf PC und Smartphone |
| N6 | Kostenloser Betrieb |

---

## 4 Entwurfsphase

### 4.1 Zielplattform

| Kriterium | Konsole | Desktop-Programm | Webanwendung |
|---|---|---|---|
| Ohne Installation nutzbar | nein | nein | **ja** |
| Auf dem Smartphone nutzbar | nein | nein | **ja** |
| Einfach zu aktualisieren | nein | nein | **ja** |
| Aufwand für mich | gering | hoch | mittel |

Ich habe mich für eine **Webanwendung mit Python und Flask** entschieden. Die Konsolenversion habe ich als ersten Schritt behalten, um die Logik zuerst ohne Oberfläche zu entwickeln.

### 4.2 Architektur

Die Anwendung ist in Schichten aufgebaut. Die Geschäftslogik weiß nichts von der Weboberfläche und kann deshalb von der Konsolenversion, der Webanwendung und den Tests gleichermaßen genutzt werden.

```mermaid
flowchart LR
    B["Browser"] -->|"GET / und POST /ergebnis"| A["app.py (Flask): Routen, Eingabeprüfung"]
    A --> L["logik.py: auswerten(), Daten"]
    A --> T["templates/: formular.html, ergebnis.html"]
    T --> S["static/style.css"]
    A -->|"HTML"| B
    K["kompass.py (Konsole)"] --> L
    P["test_logik.py / test_app.py"] --> L
    P --> A
```

Die Aufteilung ähnelt dem **MVC-Muster**:

| MVC | In diesem Projekt |
|---|---|
| Model | `logik.py`: Regeln und Daten |
| View | `templates/` und `static/`: Darstellung |
| Controller | `app.py`: nimmt Anfragen an, prüft Eingaben, ruft die Logik auf |

### 4.3 Entscheidungslogik

```mermaid
flowchart TD
    S(["Start"]) --> Q1{"Ausländischer Abschluss?"}
    Q1 -->|"ja"| W1["Anerkennung"]
    Q1 -->|"nein"| Q2
    W1 --> Q2{"Deutscher Abschluss im Beruf?"}
    Q2 -->|"ja"| W2["Weiterbildung"]
    Q2 -->|"nein"| Q3{"Erfahrung mindestens 1,5 x Ausbildungsdauer?"}
    Q3 -->|"nein"| W3["Ausbildung"]
    Q3 -->|"ja"| W4["Externenprüfung"]
    W4 --> Q4{"Mindestens 25 Jahre und Wohnsitz in Deutschland?"}
    Q4 -->|"ja"| W5["Validierungsverfahren"]
    Q4 -->|"nein"| E(["Ende"])
    W2 --> E
    W3 --> E
    W5 --> E
```

Ein Benutzer kann mehrere Wege gleichzeitig erhalten, zum Beispiel Anerkennung, Externenprüfung und Validierungsverfahren.

### 4.4 Benutzeroberfläche

- **Formularseite:** drei nummerierte Karten (Person, Beruf und Abschlüsse, Berufserfahrung), Auswahlknöpfe für Ja/Nein, Auswahlliste für die Ausbildungsdauer, ein grüner Button „Ergebnis anzeigen“.
- **Ergebnisseite:** pro Weg eine Karte mit Titel, Link zur Informationsseite und Checkliste.
- **Hinweisbox** (gelb) mit „Unverbindliche Orientierung – kein offizielles Angebot der IHK“ auf jeder Seite.
- **Fehlerbox** (rot) für ungültige Eingaben.
- **Hilfetext** unter der Frage zur Ausbildungsdauer, damit klar ist, dass die offizielle Dauer des Berufs gemeint ist und nicht die eigene Ausbildung.
- Durch `<meta name="viewport">` und eine maximale Breite von 700 px ist die Seite auch auf Smartphones gut lesbar.

### 4.5 Datenschutzkonzept

Ich habe das Prinzip der **Datenminimierung** (Art. 5 DSGVO) umgesetzt:

- **Kein Dokumenten-Upload.** Ursprünglich war ein Upload von Zeugnissen geplant. Ich habe mich bewusst dagegen entschieden, weil Zeugnisse sensible personenbezogene Daten enthalten. Stattdessen gibt es eine Checkliste.
- **Keine Speicherung:** Die Eingaben werden nur für die Auswertung verwendet und danach verworfen. Es gibt keine Datenbank.
- **Keine Cookies.**
- **HTTPS** ist auf dem Server erzwungen („Force HTTPS“).
- **Transparenz:** Ein Datenschutzhinweis im Fußbereich erklärt, dass der Hoster technisch bedingt Zugriffsprotokolle (z. B. IP-Adresse) speichert.

### 4.6 Geplante Qualitätssicherung

- **Unit-Tests** für die Geschäftslogik
- **Integrationstests** für die Weboberfläche mit dem Flask-Testclient
- **Negativtests** für ungültige Eingaben
- **Manuelle Tests** im Browser und auf dem Smartphone

---

## 5 Implementierungsphase

### 5.1 Geschäftslogik (`logik.py`)

Die Datei enthält die Texte (`TITEL`), Links (`KONTAKTE`) und Checklisten (`UNTERLAGEN`) als Dictionaries sowie die Funktion `auswerten()`:

```python
def auswerten(alter, wohnsitz, abschluss_ausland, abschluss_de, dauer, erfahrung):
    """Gibt die passenden Wege (Schlüssel) und die benötigte Erfahrung zurück."""
    benoetigt = dauer * 1.5
    wege = []

    if abschluss_ausland == "ja":
        wege.append("Anerkennung")
    if abschluss_de == "ja":
        wege.append("Weiterbildung")
    if abschluss_de == "nein" and erfahrung >= benoetigt:
        wege.append("Externenprüfung")
        if alter >= 25 and wohnsitz == "ja":
            wege.append("Validierungsverfahren")
    if abschluss_de == "nein" and erfahrung < benoetigt:
        wege.append("Ausbildung")

    return wege, benoetigt
```

Die Funktion gibt nur **Schlüssel** zurück (z. B. `"Anerkennung"`). Die passenden Texte, Links und Unterlagen werden über die Dictionaries nachgeschlagen. So können Texte geändert werden, ohne die Logik anzufassen.

### 5.2 Webanwendung (`app.py`)

Flask stellt zwei Routen bereit:

| Route | Methode | Aufgabe |
|---|---|---|
| `/` | GET | Zeigt das Formular |
| `/ergebnis` | POST | Liest die Eingaben, prüft sie, ruft `auswerten()` auf und zeigt das Ergebnis |

### 5.3 Serverseitige Eingabeprüfung

Prüfungen im Browser (`required`, `min`, `max`) können umgangen werden. Deshalb werden alle Eingaben zusätzlich auf dem Server geprüft:

```python
try:
    alter = int(request.form["alter"])
    ...
    erfahrung = float(request.form["erfahrung"])
except (KeyError, ValueError):
    return render_template("formular.html", fehler="Bitte füllen Sie alle Felder korrekt aus."), 400

if alter < 16 or alter > 99:
    return render_template("formular.html", fehler="Bitte geben Sie ein Alter zwischen 16 und 99 an."), 400

for antwort in [wohnsitz, region, abschluss_ausland, abschluss_de]:
    if antwort not in ["ja", "nein"]:
        return render_template("formular.html", fehler="Bitte beantworten Sie alle Fragen mit Ja oder Nein."), 400
```

- `KeyError`: ein Feld fehlt.
- `ValueError`: ein Text kann nicht in eine Zahl umgewandelt werden.
- Ungültige Anfragen erhalten den HTTP-Statuscode **400 (Bad Request)** und eine verständliche Meldung.
- Bei der Ausbildungsdauer und den Ja/Nein-Antworten werden nur erlaubte Werte akzeptiert (**Whitelist**).
- Unbekannte Seiten (404) und falsche Methoden (405) zeigen das Formular mit einem Hinweis statt einer technischen Fehlerseite.

### 5.4 Vorlagen (`templates/`)

Die HTML-Seiten nutzen die Template-Engine **Jinja2**. Die Ergebniskarten werden mit einer Schleife erzeugt:

```html
{% for weg in wege %}
<section class="schritt">
    <h2>&check; {{ titel[weg] }}</h2>
    <p><a class="link" href="{{ kontakte[weg] }}" target="_blank">Zur Informationsseite &rarr;</a></p>
    {% for unterlage in unterlagen[weg] %}
    <label class="option"><input type="checkbox"> {{ unterlage }}</label>
    {% endfor %}
</section>
{% endfor %}
```

Jinja2 maskiert Benutzereingaben (z. B. den Beruf) automatisch. Dadurch wird Cross-Site-Scripting (XSS) verhindert.

### 5.5 Gestaltung (`static/style.css`)

Das Design ist bewusst schlicht: dunkelblauer Kopfbereich, weiße Karten mit Schatten, ein grüner Button für die Hauptaktion. Klassen wie `.schritt`, `.hinweis` und `.fehler` werden in beiden Vorlagen wiederverwendet.

---

## 6 Qualitätssicherung

### 6.1 Automatisierte Tests

| Nr. | Datei | Test | Prüft |
|---|---|---|---|
| 1 | test_logik.py | test_auslaendischer_abschluss_mit_erfahrung | Anerkennung, Externenprüfung und Validierung werden vorgeschlagen |
| 2 | test_logik.py | test_zu_wenig_erfahrung | Nur Ausbildung wird vorgeschlagen |
| 3 | test_logik.py | test_unter_25_keine_validierung | Unter 25 keine Validierung |
| 4 | test_logik.py | test_kein_wohnsitz_keine_validierung | Ohne Wohnsitz keine Validierung |
| 5 | test_logik.py | test_deutscher_abschluss | Nur Weiterbildung |
| 6 | test_app.py | test_startseite_laedt | Startseite liefert Status 200 |
| 7 | test_app.py | test_ergebnis_zeigt_wege | Gültiges Formular zeigt die Wege |
| 8 | test_app.py | test_fehlende_felder | Fehlende Felder führen zu 400 mit Meldung |
| 9 | test_app.py | test_alter_ist_text | Text statt Zahl führt zu 400 |
| 10 | test_app.py | test_negative_erfahrung | Negative Erfahrung führt zu 400 |
| 11 | test_app.py | test_unbekannte_seite | Unbekannte Seite führt zu 404 |

Tests 1–5 sind **Unit-Tests**, Tests 6–11 sind **Integrationstests**. Tests 8–11 sind **Negativtests**.

**Ergebnis:** `11 passed in 0.08s`

### 6.2 Manuelle Tests

- Kompletter Durchlauf im Browser mit einem Standard-Testfall (31 Jahre, ausländischer Abschluss, 4,5 Jahre Erfahrung bei 3 Jahren Ausbildungsdauer). Erwartet und erhalten: drei Wege.
- Test auf einem Smartphone über das Mobilfunknetz
- Aufruf einer nicht vorhandenen Seite

### 6.3 Gefundene Fehler

| Fehler | Auswirkung | Gefunden durch |
|---|---|---|
| `render_remplate` statt `render_template` | Absturz (500) bei negativer Berufserfahrung | Negativtest |
| `if antwort in ...` statt `for antwort in ...` | Absturz (500) bei **jedem** Absenden des Formulars | Integrationstest |
| Zeile `css` am Anfang von `style.css` | Schriftart und Layout wurden nicht angewendet | Manueller Test im Browser |
| `.gitignore` enthielt `*` | Git hätte alle Dateien ignoriert | Kontrolle in VS Code |
| Frage zur Ausbildungsdauer missverständlich (als eigene Ausbildung verstanden) | Benutzer könnten falsche Angaben machen | Manueller Test (Usability) |
| Tippfehler in Texten (z. B. „Beruferfahrung“, „Detanschutz“) | Unprofessioneller Eindruck | Manueller Test |

Besonders der zweite Fehler zeigt den Nutzen der Tests: Ohne den Integrationstest wäre die Webseite mit einem Fehler veröffentlicht worden, der jede Auswertung verhindert hätte.

Beim Durchspielen aus Sicht eines Benutzers zeigte sich, dass die Frage nach der Ausbildungsdauer missverständlich sein kann: Sie lässt sich als Frage nach der eigenen Ausbildung lesen. Eine naheliegende Lösung wäre eine zusätzliche Option „0 Jahre“ gewesen. Diese habe ich geprüft und verworfen, weil dann für jeden Beruf 0 Jahre Erfahrung ausreichen würden und die Auswertung fachlich falsch wäre. Die richtige Lösung war eine klarere Frage mit Hilfetext und Beispiel.

---

## 7 Einführung und Deployment

### 7.1 Versionsverwaltung

Jeder Entwicklungsschritt wurde mit Git gesichert und auf GitHub veröffentlicht:

| Commit |
|---|
| first commit |
| Refactoring: Logik in logik.py ausgelagert |
| Flask-Umgebung eingerichtet |
| Weboberfläche mit Flask erstellt |
| Automatisierte Tests mit pytest hinzugefügt |
| Serverseitige Eingabeprüfung und Fehlerseiten ergänzt |
| Datenschutzhinweis ergänzt und README aktualisiert |
| README korrigiert |
| Tippfehler im Datenschutzhinweis korrigiert |
| Hilfetext zur Ausbildungsdauer ergänzt |
| Projektdokumentation hinzugefügt |

Die Datei `.gitignore` verhindert, dass die virtuelle Umgebung (`.venv/`) und temporäre Dateien (`__pycache__/`) hochgeladen werden. Die benötigten Pakete stehen in `requirements.txt`.

### 7.2 Deployment auf PythonAnywhere

1. Quellcode per `git clone` von GitHub auf den Server holen
2. Virtuelle Umgebung erstellen und Flask installieren
3. Webanwendung mit „Manual configuration“ und Python 3.13 anlegen
4. Pfade für Quellcode, virtuelle Umgebung und statische Dateien eintragen
5. WSGI-Datei anpassen
6. HTTPS erzwingen und die Anwendung neu laden

Die **WSGI-Datei** verbindet den Webserver mit der Flask-Anwendung:

```python
import sys

path = "/home/sercansimsek/berufskompass"
if path not in sys.path:
    sys.path.insert(0, path)

from app import app as application
```

### 7.3 Aktualisierungsprozess

```mermaid
flowchart LR
    M["Mac: ändern, pytest"] --> G["GitHub: commit und push"]
    G --> P["PythonAnywhere: git pull"]
    P --> R["Web-App: Reload"]
```

### 7.4 Betrieb

Im kostenlosen Tarif muss die Laufzeit der Webanwendung einmal im Monat über die Schaltfläche „Run until 1 month from today“ verlängert werden. PythonAnywhere erinnert eine Woche vorher per E-Mail.

---

## 8 Fazit

### 8.1 Soll-Ist-Vergleich

| Phase | Geplant (h) | Tatsächlich (h) |
|---|---|---|
| Analyse | 1 | 1 |
| Entwurf | 1 | 1 |
| Implementierung Konsole | 3 | 4 |
| Implementierung Web | 3 | 4 |
| Tests | 1 | 1,5 |
| Eingabeprüfung | 1 | 1 |
| Deployment | 1 | 1 |
| Dokumentation | 2 | 2,5 |
| **Summe** | **13** | **16** |

Die Mehrzeit von etwa 3 Stunden entstand vor allem bei der Weboberfläche (CSS-Fehler, Tippfehler in den Vorlagen), beim Einrichten der Entwicklungsumgebung und bei der Fehlersuche in den Tests. Alle funktionalen und nichtfunktionalen Anforderungen aus Kapitel 3.5 wurden erfüllt.

### 8.2 Lessons Learned

- **Kleine Schritte lohnen sich.** Weil jede Version lauffähig war und mit Git gesichert wurde, konnte ich Fehler schnell eingrenzen.
- **Tests finden Fehler, die man beim Ausprobieren übersieht.** Zwei Fehler hätten auf dem Server zu Abstürzen geführt.
- **Fehlermeldungen genau lesen.** Python nennt Datei, Zeile und oft sogar die Lösung („Did you mean …?“).
- **Logik von Darstellung trennen.** Die Funktion `auswerten()` musste für die Weboberfläche nicht geändert werden.
- **Eingaben immer auf dem Server prüfen.** Browser-Prüfungen allein reichen nicht.
- **Fragen aus Sicht der Benutzer formulieren.** Beim Testen aus Benutzersicht fiel auf, dass die Frage zur Ausbildungsdauer missverständlich war. Ein Hilfetext mit Beispiel löst das Problem besser als eine zusätzliche Antwortoption, die die Auswertung verfälschen würde.
- **Sorgfalt bei Befehlen.** Ein Leerzeichen in `python3 -m venv . venv` hat falsche Ordner erzeugt.

### 8.3 Ausblick

- Sonderregel der Validierung abbilden (mindestens die Hälfte der Berufserfahrung in Deutschland)
- Berufsliste mit automatisch hinterlegter Ausbildungsdauer
- Mehrsprachigkeit (Deutsch, Türkisch, Englisch)
- Zusammenfassung als PDF zum Herunterladen
- Gemeinsame Basisvorlage (`base.html`) mit Template-Vererbung, damit Kopf- und Fußbereich nur einmal gepflegt werden
- Automatische Ausführung der Tests bei jedem Push (GitHub Actions)
- Prüfung der Barrierefreiheit

---

## 9 Anhang

### A.1 Screenshots

**Formular**

![Formular](img/formular.png)

**Ergebnis**

![Ergebnis](img/ergebnis.png)

### A.2 Projektstruktur

```
berufskompass/
├── app.py              Webanwendung (Routen, Eingabeprüfung)
├── logik.py            Geschäftslogik (Auswertung, Daten)
├── kompass.py          Konsolenversion
├── templates/
│   ├── formular.html
│   └── ergebnis.html
├── static/
│   └── style.css
├── test_app.py         Integrationstests
├── test_logik.py       Unit-Tests
├── requirements.txt    Benötigte Pakete
├── .gitignore
├── README.md
└── docs/
    └── Projektdokumentation.md
```

### A.3 Testausgabe

```
collected 11 items

test_app.py ......        [ 54%]
test_logik.py .....       [100%]

============ 11 passed in 0.08s ============
```

### A.4 Quellen

- Berufsbildungsgesetz (BBiG), § 45 Abs. 2 und § 50b
- Anerkennung in Deutschland: https://www.anerkennung-in-deutschland.de
- IHK FOSA: https://www.ihk-fosa.de
- IHK Rhein-Neckar: https://www.ihk.de/rhein-neckar
- Flask-Dokumentation: https://flask.palletsprojects.com
- pytest-Dokumentation: https://docs.pytest.org
- PythonAnywhere-Hilfe: https://help.pythonanywhere.com
