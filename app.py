from flask import Flask, render_template, request
from logik import TITEL, KONTAKTE, UNTERLAGEN, auswerten

app = Flask(__name__)

@app.route("/")
def startseite():
    return render_template("formular.html")



@app.route("/ergebnis", methods=["POST"])
def ergebnis():
    try:
        alter = int(request.form["alter"])
        wohnsitz = request.form["wohnsitz"]
        region = request.form["region"]
        beruf = request.form["beruf"].strip()
        abschluss_ausland = request.form["abschluss_ausland"]
        abschluss_de = request.form["abschluss_de"]
        dauer = float(request.form["dauer"])
        erfahrung = float(request.form["erfahrung"])
    except (KeyError, ValueError):
        return render_template("formular.html", fehler="Bitte füllen Sie alle Felder korrekt aus."), 400

    if alter < 16 or alter > 99: 
        return render_template("formular.html", fehler="Bitte geben Sie ein Alter zwischen 16 und 99 an."), 400

    if erfahrung < 0 or erfahrung > 50: 
        return render_template("formular.html", fehler="Bitte geben Sie zwischen 0 und 50 Jahren Berufserfahrung an."), 400

    if dauer not in [2, 3, 3.5]:
        return render_template("formular.html", fehler="Bitte wählen Sie eine gültige Ausbildungdauer."), 400

    for antwort in [wohnsitz, region, abschluss_ausland, abschluss_de]:
        if antwort not in ["ja", "nein"]:
            return render_template("formular.html", fehler="Bitte beantworten Sie alle Fragen mit Ja oder Nein."), 400

    if beruf == "":
        return render_template("formular.html", fehler="Bitte geben Sie einen Beruf an."), 400    

    wege, benoetigt = auswerten(alter, wohnsitz, abschluss_ausland, abschluss_de, dauer, erfahrung)

    return render_template(
        "ergebnis.html",
        wege=wege,
        benoetigt=benoetigt,
        erfahrung=erfahrung,
        beruf=beruf,
        region=region,
        titel=TITEL,
        kontakte=KONTAKTE,
        unterlagen=UNTERLAGEN,
    )

@app.errorhandler(404)
@app.errorhandler(405)
def seite_nicht_gefunden(fehler):
    return render_template("formular.html", fehler="Diese Seite gibt es nicht. Bitte starten Sie hier neu."), 404

if __name__== "__main__":
    app.run(debug=True, port=5001)


