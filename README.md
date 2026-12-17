# Berufsabschluss-Kompass Rhein-Neckar

Eine kleine Webanwendung, die Menschen ohne deutschen Berufsabschluss zeigt,
welche Wege zu einem anerkannten Abschluss für sie in Frage kommen - 
z. B. Anerkennung, Externenprüfung oder Validierungsverfahren.

**Live-Version:** https://sercansimsek.pythonanywhere.com

> Hinweis: Unverbindliche Orientierung - kein offizielles Angebot der IHK. 

## Funktionen 

- Fragebogen in drei Schritten 
- Auswertung nach den gesetzlichen Voraussetzungen 
  (z. B. 1,5-fache Ausbildungsdauer als Berufserfahrung, Mindestalter 25 für die Validierung)
- Links zu den offiziellen Informationsseiten 
- Checkliste der benötigten Unterlagen
- Serverseitige Prüfung aller Eingaben mit verständlichen Fehlermeldungen 
- Keine Speicherung von Eingaben 

## Technologien

- Python 3, Flask, Jinja2
- HTML, CSS
- pytest (11 automatisierte Tests)
- Git, Github, PythonAnywhere 

## Projektstruktur

'''
app.py.           Webanwendung (Routen, Eingabenprüfung)    
logik.py          Geschäftslogik (Auswertung, Daten)
kompass.py        Konsolenversion
templates/        HTML-Vorlagen
static/style.css  Design
test_app.py       Tests der Weboberfläche
test_logik.py     Tests der Geschäftslogik
'''

## Lokal starten

'''
python3 -m venv .venv
source .venv/bin/activate 
pip install -r requirements.txt
python app.py
'''

Danach im Browser öffnen: https://127.0.0.1:5001

## Tests ausführen

'''
pytest 
'''

## Datenschutz

Die Anwendung speichert keine Eingaben und setzt keine Cookies. 

## Autor 

Sercan Simsek - Projekt im Bereich Anwendungsentwicklung
