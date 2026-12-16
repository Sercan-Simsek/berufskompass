# Berufsabschluss-Kompass Rhein-Neckar
# Version 1 - Konsolenversion 

print("=== Berufsabschluss-Kompass Rhein-Neckar ===")
print("Unverbindliche Orientierung - kein offizielles Angebot der IHK.")
print()

# --- Hilfsfunktionen --- 
 
def frage_ja_nein(frage):
    antwort = input(frage + " (ja/nein) ").strip().lower()
    while antwort != "ja" and antwort != "nein":
        print("Bitte nur 'ja' oder 'nein' eingeben.")
        antwort = input(frage + " (ja/nein) ").strip().lower()
    return antwort


def frage_zahl(frage): 
    while True:
        antwort = input(frage + " ").replace(",", ".")
        try:
            return float(antwort)
        except ValueError:
            print("Bitte eine Zahl eingeben, z. B. 3 oder 4.5")

alter = int(frage_zahl("Wie alt sind Sie "))
wohnsitz = frage_ja_nein("Wohnen Sie in Deutschland? ")
region = frage_ja_nein("Wohnen oder arbeiten Sie in der Region Rhein-Neckar? ")
abschluss_ausland = frage_ja_nein("Haben Sie einen Berufabschluss aus dem Ausland? ")
abschluss_de = frage_ja_nein("Haben Sie in Ihrem Beruf schon einen deutschen oder anerkannten Abschluss? ")
beruf = input("In welchem Beruf haben Sie erfahrung? ")
dauer = frage_zahl("Wie viele Jahre dauert die Ausbildung in diesem Beruf? (2, 3 oder 3.5) ")
erfahrung = frage_zahl("Wie viele Jahre Beruferfahrung haben Sie in diesem Beruf? ")

print()
print(f"Danke! Beruf: {beruf}, Erfahrung: {erfahrung} Jahre")

# --- Auswertung --- 
benoetigt = dauer * 1.5 
empfehlungen = []

if abschluss_ausland == "ja":
    empfehlungen.append("Anerkennung Ihres ausländischen Abschlusses (IHK FOSA)")
if abschluss_de == "ja":
    empfehlungen.append("Weiterbildung, z. B. Fachwirt oder Meister") 
if abschluss_de == "nein" and erfahrung >= benoetigt:
    empfehlungen.append("Externenprüfung (Abschlussprüfung ohne Ausbildung)")
    if alter >= 25 and wohnsitz == "ja":
        empfehlungen.append("Validierungsverfahren (Feststellungsverfahren)")

if abschluss_de == "nein" and erfahrung < benoetigt:
    empfehlungen.append("Ausbildung (duale Berufsausbildung)")

print()
print(f"Benötigte Berufserfahrung: {benoetigt} Jahre")
print("Mögliche Wege für Sie:")
for weg in empfehlungen: 
    print("-", weg)

# --- Weiterleitung ---
kontakte = {
    "Anerkunnung": "IHK FOSA: https://www.ihk-fosa.de",
    "Weiterbildung": "IHK Rhein-Neckar: https://www.ihk.de/rhein-neckar",
    "Externenprüfung": "IHK Rhein-Neckar: https://www.ihk.de/rhein-neckar",
    "Validierungsverfahren": "IHK Rhein-Neckar: https://www.ihk.de/rhein-neckar/ausbildung-weiterbildung/ausbildung/quereinstieg-ausbildung/zertifizierung-von-beruflichen-kompetenzen/validierungsverfahren-4294324",
    "Ausbildung": "IHK-Lehrstellenbörse: https://www.ihk-lehrstellenboerse.de",
}

print()
print("Hier finden Sie weitere Informationen:")
for weg in empfehlungen:
    for name in kontakte:
        if name in weg:
            print("-", kontakte[name])

if region == "nein":
    print()
    print("Hinweis: Sie wohnen nicht in der Region Rhein-Neckar.")
    print("Ihre zuständige IHK finden Sie unter https://www.ihk.de")

print()
print("Unverbindliche Orientierung - für eine verbindliche Auskunft wenden Sie sich an Ihre IHK.")     


# --- Checkliste Unterlagen ---
unterlagen = {
    "Anerkennung": [
        "Abschlusszeugnis aus dem Ausland (Kopie)",
        "Übersetzung durch vereidigte Übersetzer",
        "Tabellarischer Lebenlauf",
        "Nachweise über Berufserfahrung",
        "Identitätsnachweis (Pass)",
    ],
    "Validierungsverfahren": [
        "Lebenslauf mit Angaben zur Berufserfahrung",
        "Arbeitszeugnisse oder Arbeitsbescheinigungen",
        "Nachweise über Weiterbildungen",
        "Identitätsnachweis (Pass)",
        "Nachweis über den Wohnsitz in Deutschland",
    ],
    "Externenprüfung": [
        "Lebenslauf",
        "Nachweise über Berufserfahrung",
        "Identitätsnachweis (Pass)",
    ],
    "Ausbildung": [
        "Bewerbungsschreiben",
        "Lebenslauf",
        "Schulzeugnisse",
    ],
    "Weiterbildung": [
        "Abschlusszeugnis der Berufsausbildung",
        "Nachweise über Berufspraxis",
    ],
}

print()
print("Checkliste - diese Unterlagen sollten Sie vorbereiten:")
for weg in empfehlungen:
    for name in unterlagen:
        if name in weg:
            print()
            print(name + ":")
            for dokument in unterlagen [name]:
                print(" [ ]", dokument)



