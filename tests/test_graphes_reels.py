
from time import perf_counter

from src.chargement import charger_graphe
from src.degenerescence import (
    calculer_degenerescence,
    calculer_taille_k_core
)

fichiers = [
    "CA-GrQc.txt",
    "FacebookSites.csv",
    "GitHub.csv",
    "twitchDE.csv",
    "Wikipedia1.csv"
]

for nom in fichiers:

    print(f"\n========== {nom} ==========")

    graphe = charger_graphe(f"data/{nom}")

    n = len(graphe)
    m = sum(len(v) for v in graphe.values()) // 2

    debut = perf_counter()
    degenerescence, ordre = calculer_degenerescence(graphe)
    temps_degenerescence = perf_counter() - debut

    debut = perf_counter()
    taille_core = calculer_taille_k_core(graphe, degenerescence)
    temps_core = perf_counter() - debut

    print(f"Sommets : {n}")
    print(f"Arêtes : {m}")
    print(f"Dégénérescence : {degenerescence}")
    print(f"Taille du {degenerescence}-core : {taille_core}")
    print(f"Ordre calculé : {len(ordre)} sommets")
    print(f"Temps dégénérescence : {temps_degenerescence:.4f} s")
    print(f"Temps k-core : {temps_core:.4f} s")
    taille_core_suivant = calculer_taille_k_core(
        graphe, degenerescence + 1
    )

    print(f"Taille du {degenerescence + 1}-core : {taille_core_suivant}")
