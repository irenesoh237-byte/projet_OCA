
from pathlib import Path
import time
import csv

from src.chargement import charger_graphe
from src.parametres import calculer_parametres
from src.composantes import trouver_composantes
from src.degres import calculer_distribution_degres
from src.degenerescence import (
    calculer_degenerescence,
    calculer_taille_k_core
)
from src.triangles import (
    compter_triangles_methode_naive,
    compter_triangles_methode_orientee,
    calculer_clustering_global
)
from src.distances import (
    calculer_diametre_exact,
    calculer_borne_inferieure
)
from src.graphes_aleatoires import (
    generer_graphe_avec_m_aretes,
    calculer_probabilite,
    calculer_statistiques
)
from src.visualisation import (
    tracer_distributions_reelles,
    comparer_distributions_degres
)


DOSSIER_DATA = Path(__file__).resolve().parent.parent / "data"
DOSSIER_RESULTATS = (
    Path(__file__).resolve().parent.parent / "resultats"
)

FICHIERS = [
    "CA-GrQc.txt",
    "FacebookSites.csv",
    "GitHub.csv",
    "twitchDE.csv",
    "Wikipedia1.csv"
]

# Diamètre exact demandé pour ces deux graphes.
GRAPHES_DIAMETRE_EXACT = {
    "CA-GrQc.txt",
    "Wikipedia1.csv"
}


def analyser_graphe(nom_fichier, indice):
    """
    Exécute les analyses sur un graphe réel et son
    équivalent aléatoire.
    """

    print("\n" + "=" * 65)
    print(f"ANALYSE : {nom_fichier}")
    print("=" * 65)

    # 1. Chargement
    graphe = charger_graphe(DOSSIER_DATA / nom_fichier)

    # 2. Paramètres fondamentaux
    parametres = calculer_parametres(graphe)

    print("\n--- Paramètres fondamentaux ---")
    for cle, valeur in parametres.items():
        print(f"{cle} : {valeur}")

    # 3. Composantes connexes
    composantes = trouver_composantes(graphe)

    plus_grande = max(
        composantes,
        key=len,
        default=set()
    )

    print("\n--- Composantes connexes ---")
    print(f"Nombre de composantes : {len(composantes)}")
    print(f"Taille de la plus grande composante : {len(plus_grande)}")

    # 4. Distribution des degrés
    distribution = calculer_distribution_degres(graphe)

    print("\n--- Distribution des degrés ---")
    print(distribution)
    tracer_distributions_reelles(
        graphe,
        nom_fichier.replace(".txt", "").replace(".csv", ""),
        DOSSIER_RESULTATS
    )

    # 5. Dégénérescence et k-core

    debut = time.perf_counter()

    degenerescence, ordre = calculer_degenerescence(graphe)

    temps_degenerescence = time.perf_counter() - debut

    debut = time.perf_counter()

    taille_core = calculer_taille_k_core(
        graphe,
        degenerescence
    )

    temps_k_core = time.perf_counter() - debut

    print("\n--- Dégénérescence et k-core ---")
    print(f"Dégénérescence : {degenerescence}")
    print(f"Taille du {degenerescence}-core : {taille_core}")
    print(f"Longueur de l'ordre : {len(ordre)}")
    print(f"Temps de calcul de la dégénérescence : {temps_degenerescence:.6f} s")
    print(f"Temps de calcul du k-core : {temps_k_core:.6f} s")

    # 6. Triangles et clustering

    debut = time.perf_counter()

    triangles_naifs = compter_triangles_methode_naive(graphe)

    temps_naif = time.perf_counter() - debut

    debut = time.perf_counter()

    triangles_orientes = compter_triangles_methode_orientee(
        graphe,
        ordre
    )

    temps_oriente = time.perf_counter() - debut

    clustering = calculer_clustering_global(
        graphe,
        triangles_orientes
    )

    print("\n--- Triangles et clustering ---")
    print(f"Triangles méthode naïve : {triangles_naifs}")
    print(f"Temps méthode naïve : {temps_naif:.6f} s")
    print(f"Triangles méthode orientée : {triangles_orientes}")
    print(f"Temps méthode orientée : {temps_oriente:.6f} s")
    print(f"Clustering global : {clustering:.6f}")

    assert triangles_naifs == triangles_orientes

    # 7. Distances
    borne = calculer_borne_inferieure(graphe)

    print("\n--- Distances ---")
    print(f"Borne inférieure du diamètre : {borne}")
    diametre = None
    if nom_fichier in GRAPHES_DIAMETRE_EXACT:
        diametre = calculer_diametre_exact(graphe)
        print(f"Diamètre exact : {diametre}")
        assert borne <= diametre

    # 8. Génération et analyse du graphe aléatoire
    nombre_sommets = parametres["nombre_sommets"]
    nombre_aretes = parametres["nombre_aretes"]

    probabilite = calculer_probabilite(
        nombre_sommets,
        nombre_aretes
    )

    graphe_aleatoire = generer_graphe_avec_m_aretes(
        nombre_sommets,
        nombre_aretes,
        graine=indice + 42
    )

    comparer_distributions_degres(
        graphe,
        graphe_aleatoire,
        nom_fichier.replace(".txt", "").replace(".csv", ""),
        DOSSIER_RESULTATS
    )

    statistiques_aleatoires = calculer_statistiques(
        graphe_aleatoire
    )

    print("\n--- Comparaison avec le graphe aléatoire ---")
    print(f"Probabilité théorique p : {probabilite:.8f}")

    print(
        f"{'Caractéristique':<25}"
        f"{'Graphe réel':>15}"
        f"{'Aléatoire':>15}"
    )

    print("-" * 55)

    comparaisons = [
        ("Degré maximal", parametres["degre_maximal"],
         statistiques_aleatoires["degre_maximal"]),

        ("Dégénérescence", degenerescence,
         statistiques_aleatoires["degenerescence"]),

        ("Clustering", clustering,
         statistiques_aleatoires["clustering"]),

        ("Borne du diamètre", borne,
         statistiques_aleatoires["borne_diametre"])
    ]

    for nom, reel, aleatoire in comparaisons:
        print(f"{nom:<25}{reel:>15.4f}{aleatoire:>15.4f}")

    return {
        "graphe": nom_fichier,
        "nombre_sommets": nombre_sommets,
        "nombre_aretes": nombre_aretes,
        "degre_maximal": parametres["degre_maximal"],
        "degre_moyen": parametres["degre_moyen"],
        "nombre_composantes": len(composantes),
        "taille_plus_grande_composante": len(plus_grande),
        "degenerescence": degenerescence,
        "taille_k_core": taille_core,
        "temps_degenerescence": temps_degenerescence,
        "temps_k_core": temps_k_core,
        "triangles_naifs": triangles_naifs,
        "temps_naif": temps_naif,
        "triangles_orientes": triangles_orientes,
        "temps_oriente": temps_oriente,
        "clustering": clustering,
        "borne_diametre": borne,
        "diametre_exact": diametre,
        "probabilite": probabilite,
        "degre_maximal_aleatoire": statistiques_aleatoires["degre_maximal"],
        "degenerescence_aleatoire": statistiques_aleatoires["degenerescence"],
        "clustering_aleatoire": statistiques_aleatoires["clustering"],
        "borne_diametre_aleatoire": statistiques_aleatoires["borne_diametre"]
    }


def main():
    """
    Point d'entrée du programme.
    Exécute les analyses et sauvegarde les résultats dans un CSV.
    """

    print("PROJET OCA - ANALYSE DE GRAPHES")
    print("Analyse des graphes réels et comparaison aléatoire")

    resultats = []

    for indice, nom_fichier in enumerate(FICHIERS):
        resultat = analyser_graphe(nom_fichier, indice)
        resultats.append(resultat)

    # Création du dossier de résultats si nécessaire
    DOSSIER_RESULTATS.mkdir(parents=True, exist_ok=True)

    # Sauvegarde des mesures dans un fichier CSV
    chemin_csv = DOSSIER_RESULTATS / "mesures.csv"

    with chemin_csv.open(
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as fichier:

        colonnes = resultats[0].keys()

        redacteur = csv.DictWriter(
            fichier,
            fieldnames=colonnes,
            delimiter=";"
        )

        redacteur.writeheader()
        redacteur.writerows(resultats)

    print("\n" + "=" * 65)
    print("TOUTES LES ANALYSES SONT TERMINÉES")
    print(f"Résultats sauvegardés dans : {chemin_csv}")
    print("=" * 65)


if __name__ == "__main__":
    main()
