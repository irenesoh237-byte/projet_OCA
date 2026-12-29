
from src.parametres import calculer_parametres


graphe = {
    1: {2, 3},
    2: {1, 3},
    3: {1, 2, 4},
    4: {3},
    5: set()
}

resultat = calculer_parametres(graphe)

print("Résultats obtenus :")
for cle, valeur in resultat.items():
    print(f"{cle} : {valeur}")

# Vérification automatique
assert resultat["nombre_sommets"] == 5
assert resultat["nombre_aretes"] == 4
assert resultat["degre_maximal"] == 3
assert resultat["degre_moyen"] == 1.6

print("\nTous les tests sont réussis !")
