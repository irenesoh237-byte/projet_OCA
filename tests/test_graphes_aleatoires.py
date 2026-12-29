
from pathlib import Path

from src.chargement import charger_graphe
from src.graphes_aleatoires import (
    generer_graphe_avec_m_aretes,
    calculer_statistiques,
    calculer_probabilite
)


FICHIERS = [
    "CA-GrQc.txt",
    "FacebookSites.csv",
    "GitHub.csv",
    "twitchDE.csv",
    "Wikipedia1.csv"
]

DOSSIER_DATA = Path("data")


for indice, nom_fichier in enumerate(FICHIERS):

    print(f"\n========== {nom_fichier} ==========")

    graphe_reel = charger_graphe(DOSSIER_DATA / nom_fichier)

    n = len(graphe_reel)

    m = sum(
        len(voisins)
        for voisins in graphe_reel.values()
    ) // 2

    p = calculer_probabilite(n, m)

    # Le graphe aléatoire possède le même nombre de sommets
    # et le même nombre d'arêtes que le graphe réel.
    graphe_aleatoire = generer_graphe_avec_m_aretes(
        n,
        m,
        graine=indice + 42
    )

    stats_reel = calculer_statistiques(graphe_reel)
    stats_aleatoire = calculer_statistiques(graphe_aleatoire)

    print(f"Nombre de sommets : {n}")
    print(f"Nombre d'arêtes : {m}")
    print(f"Probabilité p : {p:.8f}")

    print("\nCaractéristique          Réel          Aléatoire")
    print("-" * 52)

    for cle, nom in [
        ("degre_maximal", "Degré maximal"),
        ("degenerescence", "Dégénérescence"),
        ("clustering", "Clustering global"),
        ("borne_diametre", "Borne du diamètre")
    ]:

        print(
            f"{nom:<24} "
            f"{stats_reel[cle]:>10.4f} "
            f"{stats_aleatoire[cle]:>14.4f}"
        )

print("\nComparaison terminée !")
