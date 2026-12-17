from logik import auswerten 



def test_auslaendischer_abschluss_mit_erfahrung():
    wege, benoetigt = auswerten(31, "ja", "ja", "nein", 3, 4.5)
    assert wege == ["Anerkennung", "Externenprüfung", "Validierungsverfahren"]
    assert benoetigt == 4.5



def test_zu_wenig_erfahrung():
    wege, benoetigt = auswerten(22, "ja", "nein", "nein", 3, 2)
    assert wege == ["Ausbildung"]



def test_unter_25_keine_validierung():
    wege, benoetigt = auswerten(24, "ja", "nein", "nein", 3, 5)
    assert "Externenprüfung" in wege
    assert "Validierungsverfahren" not in wege 


def test_kein_wohnsitz_keine_validierung():
    wege, benoetigt = auswerten(30, "nein", "nein", "nein", 3, 5)
    assert "Validierungsverfahren" not in wege 


def test_deutscher_abschluss():
    wege, benoetigt = auswerten(35, "ja", "nein", "ja", 3, 5)
    assert wege == ["Weiterbildung"] 

