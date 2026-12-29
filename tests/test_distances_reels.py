
from pathlib import Path
from time import perf_counter

from src.chargement import charger_graphe
from src.distances import (
    extraire_plus_grande_composante,
    calculer_diametre_exact,
    calculer_borne_inferieure
)


FICHIERS = [
    "CA-GrQc.txt",
    "FacebookSites.csv",
    "GitHub.csv",
    "twitchDE.csv",
    "Wikipedia1.csv"
]

DOSSIER_DATA = Path("data")

GRAPHE_DIAMETRE_EXACT = {
    "CA-GrQc.txt",
    "Wikipedia1.csv"
}


for nom_fichier in FICHIERS:

    graphe = charger_graphe(DOSSIER_DATA / nom_fichier)

    composante = extraire_plus_grande_composante(graphe)

    # Calcul de la borne inférieure
    debut = perf_counter()
    borne = calculer_borne_inferieure(graphe)
    temps_borne = perf_counter() - debut

    print(f"\n========== {nom_fichier} ==========")
    print(f"Sommets du graphe : {len(graphe)}")
    print(f"Sommets de la plus grande composante : {len(composante)}")
    print(f"Borne inférieure : {borne}")
    print(f"Temps double balayage : {temps_borne:.6f} s")

    # Diamètre exact uniquement pour les deux graphes demandés
    if nom_fichier in GRAPHE_DIAMETRE_EXACT:

        debut = perf_counter()
        diametre = calculer_diametre_exact(graphe)
        temps_exact = perf_counter() - debut

        print(f"Diamètre exact : {diametre}")
        print(f"Temps diamètre exact : {temps_exact:.6f} s")

        assert borne <= diametre

        print(f"Écart entre diamètre et borne : {diametre - borne}")

print("\nTous les calculs sont terminés !")
