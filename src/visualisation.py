
from pathlib import Path
import matplotlib.pyplot as plt

from src.degres import calculer_distribution_degres


def tracer_distributions_reelles(graphe, nom_graphe, dossier_sortie):
    """
    Produit deux graphiques de distribution des degrés :
    - axes linéaires ;
    - axes logarithmiques.
    """

    dossier_sortie = Path(dossier_sortie)
    dossier_sortie.mkdir(parents=True, exist_ok=True)

    distribution = calculer_distribution_degres(graphe)

    degres = list(distribution.keys())
    effectifs = list(distribution.values())

    # Graphique avec axes linéaires
    plt.figure(figsize=(9, 6))
    plt.plot(degres, effectifs, marker="o", markersize=3)
    plt.xlabel("Degré")
    plt.ylabel("Nombre de sommets")
    plt.title(f"Distribution des degrés - {nom_graphe}")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    chemin = dossier_sortie / f"{nom_graphe}_lineaire.png"
    plt.savefig(chemin, dpi=300)
    plt.close()

    # Graphique avec axes logarithmiques
    # Le degré 0 et les effectifs nuls sont exclus.
    donnees_log = [
        (d, nombre)
        for d, nombre in distribution.items()
        if d > 0 and nombre > 0
    ]

    plt.figure(figsize=(9, 6))

    if donnees_log:
        x, y = zip(*donnees_log)
        plt.loglog(x, y, marker="o", linestyle="-")

    plt.xlabel("Degré (échelle logarithmique)")
    plt.ylabel("Nombre de sommets (échelle logarithmique)")
    plt.title(f"Distribution logarithmique - {nom_graphe}")
    plt.grid(True, which="both", alpha=0.3)
    plt.tight_layout()

    chemin = dossier_sortie / f"{nom_graphe}_logarithmique.png"
    plt.savefig(chemin, dpi=300)
    plt.close()


def comparer_distributions_degres(
    graphe_reel,
    graphe_aleatoire,
    nom_graphe,
    dossier_sortie
):
    """
    Compare les distributions des degrés du graphe réel
    et du graphe aléatoire sur un même graphique.
    """

    dossier_sortie = Path(dossier_sortie)
    dossier_sortie.mkdir(parents=True, exist_ok=True)

    distribution_reelle = calculer_distribution_degres(graphe_reel)
    distribution_aleatoire = calculer_distribution_degres(graphe_aleatoire)

    # Degrés strictement positifs présents dans les deux distributions
    degres = sorted(
        (set(distribution_reelle) | set(distribution_aleatoire)) - {0}
    )

    effectifs_reels = [
        distribution_reelle.get(d, 0)
        for d in degres
    ]

    effectifs_aleatoires = [
        distribution_aleatoire.get(d, 0)
        for d in degres
    ]

    plt.figure(figsize=(10, 6))

    plt.loglog(
        degres,
        effectifs_reels,
        marker="o",
        markersize=3,
        label="Graphe réel"
    )

    plt.loglog(
        degres,
        effectifs_aleatoires,
        marker="s",
        markersize=3,
        label="Graphe aléatoire"
    )

    plt.xlabel("Degré (échelle logarithmique)")
    plt.ylabel("Nombre de sommets (échelle logarithmique)")
    plt.title(f"Comparaison des distributions - {nom_graphe}")
    plt.legend()
    plt.grid(True, which="both", alpha=0.3)
    plt.tight_layout()

    chemin = dossier_sortie / f"{nom_graphe}_comparaison.png"
    plt.savefig(chemin, dpi=300)
    plt.close()
