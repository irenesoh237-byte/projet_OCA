
from pathlib import Path
from time import perf_counter

from src.chargement import charger_graphe
from src.degenerescence import calculer_degenerescence
from src.triangles import (
    compter_triangles_methode_naive,
    compter_triangles_methode_orientee,
    calculer_clustering_global
)


FICHIERS = [
    "CA-GrQc.txt",
    "FacebookSites.csv",
    "GitHub.csv",
    "twitchDE.csv",
    "Wikipedia1.csv"
]

DOSSIER_DATA = Path("data")


for nom_fichier in FICHIERS:
    graphe = charger_graphe(DOSSIER_DATA / nom_fichier)

    _, ordre = calculer_degenerescence(graphe)

    debut = perf_counter()
    triangles1 = compter_triangles_methode_naive(graphe)
    temps1 = perf_counter() - debut

    debut = perf_counter()
    triangles2 = compter_triangles_methode_orientee(graphe, ordre)
    temps2 = perf_counter() - debut

    assert triangles1 == triangles2, (
        f"Résultats différents pour {nom_fichier}"
    )

    clustering = calculer_clustering_global(graphe, triangles2)

    acceleration = temps1 / temps2 if temps2 > 0 else float("inf")

    print(f"\n========== {nom_fichier} ==========")
    print(f"Sommets : {len(graphe)}")
    print(f"Triangles : {triangles1}")
    print(f"Temps méthode naïve : {temps1:.6f} s")
    print(f"Temps méthode orientée : {temps2:.6f} s")
    print(f"Accélération : {acceleration:.2f}x")
    print(f"Clustering global : {clustering:.6f}")

print("\nTous les graphes ont été vérifiés avec succès !")
