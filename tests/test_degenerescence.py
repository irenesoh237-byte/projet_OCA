from src.degenerescence import calculer_degenerescence, calculer_taille_k_core

graphes = {
    "Sommet isolé": {
        0: set()
    },

    "Une arête": {
        0: {1},
        1: {0}
    },

    "Chemin de 4 sommets": {
        0: {1},
        1: {0, 2},
        2: {1, 3},
        3: {2}
    },

    "Triangle": {
        0: {1, 2},
        1: {0, 2},
        2: {0, 1}
    },

    "Carré": {
        0: {1, 3},
        1: {0, 2},
        2: {1, 3},
        3: {0, 2}
    },

    "Graphe complet K4": {
        0: {1, 2, 3},
        1: {0, 2, 3},
        2: {0, 1, 3},
        3: {0, 1, 2}
    }
}
graphe_triangle = {
    0: {1, 2},
    1: {0, 2},
    2: {0, 1}
}

print("Triangle, 2-core :", calculer_taille_k_core(graphe_triangle, 2))
print("Triangle, 3-core :", calculer_taille_k_core(graphe_triangle, 3))

resultats_attendus = {
    "Sommet isolé": 0,
    "Une arête": 1,
    "Chemin de 4 sommets": 1,
    "Triangle": 2,
    "Carré": 2,
    "Graphe complet K4": 3
}

tailles_k_core_attendues = {
    "Sommet isolé": {1: 0},
    "Une arête": {1: 2, 2: 0},
    "Chemin de 4 sommets": {1: 4, 2: 0},
    "Triangle": {2: 3, 3: 0},
    "Carré": {2: 4, 3: 0},
    "Graphe complet K4": {3: 4, 4: 0}
}

for nom, graphe in graphes.items():
    degenerescence, ordre = calculer_degenerescence(graphe)

    attendu = resultats_attendus[nom]

    print(f"\n{nom}")
    print(f"Dégénérescence obtenue : {degenerescence}")
    print(f"Dégénérescence attendue : {attendu}")
    print(f"Ordre de retrait : {ordre}")

    assert degenerescence == attendu, f"Erreur pour {nom}"

    for k, taille_attendue in tailles_k_core_attendues[nom].items():
        taille_obtenue = calculer_taille_k_core(graphe, k)

        print(f"{k}-core : {taille_obtenue} (attendu : {taille_attendue})")

        assert taille_obtenue == taille_attendue, (
            f"Erreur pour le {k}-core de {nom}"
        )

print("\nTous les tests sont réussis !")