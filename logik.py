# logik.py - Auswertung und Daten (ohne Ein- und Ausgabe)

TITEL = {
    "Anerkennung": "Anerkennung Ihres ausländischen Abschlusses (IHK FOSA)",
    "Weiterbildung": "Weiterbildung, z. B. Fachwirt oder Meister",
    "Externenprüfung": "Externenprüfung (Abschlussprüfung ohne Ausbildung)",
    "Validierungsverfahren": "Validierungsverfahren (Feststellungsverfahren)",
    "Ausbildung": "Ausbildung (duale Berufsausbildung)",
}

KONTAKTE = {
    "Anerkennung": "https://www.ihk-fosa.de",
    "Weiterbildung": "https://www.ihk.de/rhein-neckar",
    "Externenprüfung": "https://www.ihk.de/rhein-neckar",
    "Validierungsverfahren": "https://www.ihk.de/rhein-neckar/ausbildung-weiterbildung/ausbildung/quereinstieg-ausbildung/zertifizierung-von-beruflichen-kompetenzen/validierungsverfahren-4294324",
    "Ausbildung": "https://www.ihk-lehrstellenboerse.de",
}

UNTERLAGEN = {
    "Anerkennung": ["Abschlusszeugnis aus dem Ausland (Kopie)", "Übersetzung durch vereidigte Übersetzer",
                    "Tabellarischer Lebenslauf", "Nachweise über Berufserfahrung", "Identitätsnachweis (Pass)"],
    "Validierungsverfahren": ["Lebenslauf mit Angaben zur Berufserfahrung", "Arbeitszeugnisse oder Arbeitsbescheinigungen",
                              "Nachweise über Weiterbildungen", "Identitätsnachweis (Pass)",
                              "Nachweis über den Wohnsitz in Deutschland"],
    "Externenprüfung": ["Lebenslauf", "Nachweise über Berufserfahrung", "Identitätsnachweis (Pass)"],
    "Ausbildung": ["Bewerbungsschreiben", "Lebenslauf", "Schulzeugnisse"],
    "Weiterbildung": ["Abschlusszeugnis der Berufsausbildung", "Nachweise über Berufspraxis"],                                        
}

def auswerten(alter, wohnsitz, abschluss_ausland, abschluss_de, dauer, erfahrung):
    """Gibt die passenden Wege (Schlüssel) und die benötige Erfahrung zurück."""
    benoetigt = dauer * 1.5
    wege = []

    if abschluss_ausland == "ja":
        wege.append("Anerkennung")
    if  abschluss_de == "ja":
        wege.append("Weiterbildung")
    if abschluss_de == "nein" and erfahrung >= benoetigt:
        wege.append("Externenprüfung")
        if alter >= 25 and wohnsitz == "ja":
            wege.append("Validierungsverfahren")
    if abschluss_de == "nein" and erfahrung < benoetigt:
        wege.append("Ausbildung")
    return wege, benoetigt




