from app import app



def test_startseite_laedt():
    client = app.test_client()
    antwort = client.get("/")
    assert antwort.status_code == 200
    assert "Berufsabschluss-Kompass" in antwort.get_data(as_text=True)



def test_ergebnis_zeigt_wege():
    client = app.test_client()
    daten = {
        "alter": "31",
        "wohnsitz": "ja",
        "region": "ja",
        "beruf": "Fachinformatiker",
        "abschluss_ausland": "ja",
        "abschluss_de": "nein",
        "dauer": "3",
        "erfahrung": "4.5",
    }
    antwort = client.post("/ergebnis", data=daten)
    assert antwort.status_code == 200
    assert "Validierungsverfahren" in antwort.get_data(as_text=True)


