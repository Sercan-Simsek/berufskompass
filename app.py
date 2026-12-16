from flask import Flask, render_template, request
from logik import TITEL, KONTAKTE, UNTERLAGEN, auswerten

app = Flask(__name__)

@app.route("/")
def startseite():
    return render_template("formular.html")



@app.route("/ergebnis", methods=["POST"])
def ergebnis():
    alter = int(request.form["alter"])
    wohnsitz = request.form["wohnsitz"]
    region = request.form["region"]
    beruf = request.form["beruf"]
    abschluss_ausland = request.form["abschluss_ausland"]
    abschluss_de = request.form["abschluss_de"]
    dauer = float(request.form["dauer"])
    erfahrung = float(request.form["erfahrung"])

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


if __name__== "__main__":
    app.run(debug=True, port=5001)


    