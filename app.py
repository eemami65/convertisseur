from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def accueil():
    return render_template("index.html")

@app.route("/convertir", methods=["POST"])
def convertir():
    data = request.json
    valeur = float(data["valeur"])
    de = data["de"]
    vers = data["vers"]

    # Températures
    if de == "Celsius" and vers == "Fahrenheit":
        resultat = valeur * 9/5 + 32
    elif de == "Fahrenheit" and vers == "Celsius":
        resultat = (valeur - 32) * 5/9
    elif de == "Celsius" and vers == "Kelvin":
        resultat = valeur + 273.15
    elif de == "Kelvin" and vers == "Celsius":
        resultat = valeur - 273.15
    # Distances
    elif de == "Kilomètres" and vers == "Miles":
        resultat = valeur * 0.621371
    elif de == "Miles" and vers == "Kilomètres":
        resultat = valeur * 1.60934
    elif de == "Miles" and vers == "Mètres":
        resultat = valeur * 1609.34
    elif de == "Mètres" and vers == "Pieds":
        resultat = valeur * 3.28084
    elif de == "Mètres" and vers == "Miles":
        resultat = valeur / 1000 * 0.621371
    elif de == "Pieds" and vers == "Mètres":
        resultat = valeur * 0.3048
    # Poids
    elif de == "Kilogrammes" and vers == "Livres":
        resultat = valeur * 2.20462
    elif de == "Livres" and vers == "Kilogrammes":
        resultat = valeur / 2.20462
    elif de == "Kilogrammes" and vers == "Grammes":
        resultat = valeur * 1000
    elif de == "Grammes" and vers == "Kilogrammes":
        resultat = valeur / 1000
    # Vitesse
    elif de == "km/h" and vers == "m/s":
        resultat = valeur / 3.6
    elif de == "m/s" and vers == "km/h":
        resultat = valeur * 3.6
    elif de == "km/h" and vers == "mph":
        resultat = valeur * 0.621371
    elif de == "mph" and vers == "km/h":
        resultat = valeur * 1.60934
    elif de == "km/h" and vers == "Nœuds":
        resultat = valeur * 0.539957
    elif de == "Nœuds" and vers == "km/h":
        resultat = valeur * 1.852
    elif de == "mph" and vers == "m/s":
        resultat = valeur * 0.44704
    elif de == "m/s" and vers == "mph":
        resultat = valeur * 2.23694
    else:
        resultat = valeur  # même unité

    return jsonify({"resultat": round(resultat, 4)})

if __name__ == "__main__":
    app.run(debug=True)