import requests
import json

# URL de votre API
url = "http://127.0.0.1:5000/predict"

# Données de test
data = {
    "nb_taches": 20,
    "taille_equipe": 5,
    "nb_taches_faible": 8,
    "nb_taches_moyenne": 7,
    "nb_taches_forte": 5,
    "pct_terminees": 50,
    "jours_prevus": 30
}

print("Envoi des données à l'API...")
print("Données:", data)

try:
    # Envoyer la requête POST
    response = requests.post(url, json=data)
    
    print("\n=== RÉSULTAT ===")
    print("Status Code:", response.status_code)
    print("Réponse JSON:", response.json())
    
except requests.exceptions.RequestException as e:
    print("\n=== ERREUR DE CONNEXION ===")
    print("Assurez-vous que le serveur Flask est démarré!")
    print("Erreur:", e)
except json.JSONDecodeError as e:
    print("\n=== ERREUR JSON ===")
    print("Erreur:", e)
    print("Réponse brute:", response.text)
except Exception as e:
    print("\n=== ERREUR INATTENDUE ===")
    print("Erreur:", e)