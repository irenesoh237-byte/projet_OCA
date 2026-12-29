
from src.degenerescence import calculer_degenerescence
from src.triangles import (
    compter_triangles_methode_naive,
    compter_triangles_methode_orientee,
    calculer_clustering_global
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
    "Triangle": {
        0: {1, 2},
        1: {0, 2},
        2: {0, 1}
    },
    "Carré sans diagonale": {
        0: {1, 3},
        1: {0, 2},
        2: {1, 3},
        3: {0, 2}
    },
    "Deux triangles": {
        0: {1, 2},
        1: {0, 2, 3},
        2: {0, 1, 3},
        3: {1, 2}
    }
}

resultats_attendus = {
    "Sommet isolé": 0,
    "Chemin": 0,
    "Triangle": 1,
    "Carré sans diagonale": 0,
    "Deux triangles": 2
}

clustering_attendu = {
    "Sommet isolé": 0.0,
    "Chemin": 0.0,
    "Triangle": 1.0,
    "Carré sans diagonale": 0.0,
    "Deux triangles": 0.75
}

for nom, graphe in graphes.items():
    _, ordre = calculer_degenerescence(graphe)

    resultat1 = compter_triangles_methode_naive(graphe)
    resultat2 = compter_triangles_methode_orientee(graphe, ordre)
    clustering = calculer_clustering_global(graphe, resultat1)

    attendu = resultats_attendus[nom]
    clustering_ref = clustering_attendu[nom]

    print(f"\n{nom}")
    print(f"Méthode naïve : {resultat1}")
    print(f"Méthode orientée : {resultat2}")
    print(f"Résultat attendu : {attendu}")
    print(f"Clustering global : {clustering:.4f}")

    assert resultat1 == attendu
    assert resultat2 == attendu
    assert abs(clustering - clustering_ref) < 1e-9

print("\nTous les tests sont réussis !")

print("\nTous les tests sont réussis !")
