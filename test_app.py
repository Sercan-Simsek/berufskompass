from app import app


GUELTIGE_DATEN = {
    "alter": "31",
    "wohnsitz": "ja",
    "region": "ja",
    "beruf": "Fachinformatiker",
    "abschluss_ausland": "ja",
    "abschluss_de": "nein",
    "dauer": "3",
    "erfahrung": "4.5"
}



def test_startseite_laedt():
    client = app.test_client()
    antwort = client.get("/")
    assert antwort.status_code == 200
    assert "Berufsabschluss-Kompass" in antwort.get_data(as_text=True)



def test_ergebnis_zeigt_wege():
    client = app.test_client()
    antwort = client.post("/ergebnis", data=GUELTIGE_DATEN)
    assert antwort.status_code == 200
    assert "Validierungsverfahren" in antwort.get_data(as_text=True)

def test_fehlende_felder():
    client = app.test_client()
    antwort = client.post("/ergebnis", data={"alter": "31"})
    assert antwort.status_code == 400
    assert "Bitte füllen Sie alle Felder" in antwort.get_data(as_text=True)


def test_alter_ist_text():
    client = app.test_client()
    daten = GUELTIGE_DATEN.copy()
    daten["alter"] = "abc"
    antwort = client.post("/ergebnis", data=daten)
    assert antwort.status_code == 400


def test_negative_erfahrung():
    client = app.test_client()
    daten = GUELTIGE_DATEN.copy()
    daten["erfahrung"] = "-5"
    antwort = client.post("/ergebnis", data=daten)
    assert antwort.status_code == 400 


def test_unbekannte_seite():
    client = app.test_client()
    antwort = client.get("/gibt-es-nicht")
    assert antwort.status_code == 404




