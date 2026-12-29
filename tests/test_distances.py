
from src.distances import (
    calculer_diametre_exact,
    calculer_borne_inferieure
)


graphes = {
    "Sommet isolé": {
        0: set()
    },

    "Chemin": {
        0: {1},
        1: {0, 2},
        2: {1}
    },

    "Carré": {
        0: {1, 3},
        1: {0, 2},
        2: {1, 3},
        3: {0, 2}
    },

    "Triangle": {
        0: {1, 2},
        1: {0, 2},
        2: {0, 1}
    },

    "Graphe déconnecté": {
        0: {1},
        1: {0, 2},
        2: {1},
        3: {4},
        4: {3}
    }
}


resultats_attendus = {
    "Sommet isolé": 0,
    "Chemin": 2,
    "Carré": 2,
    "Triangle": 1,
    "Graphe déconnecté": 2
}


for nom, graphe in graphes.items():

    diametre = calculer_diametre_exact(graphe)
    borne = calculer_borne_inferieure(graphe)

    print(f"\n{nom}")
    print(f"Diamètre exact : {diametre}")
    print(f"Borne inférieure : {borne}")

    assert diametre == resultats_attendus[nom]
    assert borne <= diametre

print("\nTous les tests sont réussis !")
