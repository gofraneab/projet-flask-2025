from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

# Charger le modèle sauvegardé
model = joblib.load("modele_retard_projet_realiste.pkl")

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Récupérer les données JSON envoyées par le frontend
        data = request.get_json()

        # Extraire les features (doivent correspondre à l'ordre utilisé à l'entraînement)
        features = [
            data.get("nb_taches", 0),
            data.get("taille_equipe", 0),
            data.get("nb_taches_faible", 0),
            data.get("nb_taches_moyenne", 0),
            data.get("nb_taches_forte", 0),
            data.get("pct_terminees", 0),
            data.get("jours_prevus", 0),
        ]

        # Transformer en tableau numpy 2D
        features_array = np.array([features])

        # Faire la prédiction
        prediction = model.predict(features_array)[0]

        return jsonify({"retard": int(prediction)})

    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(port=5000, debug=True)
