
from src.chargement import charger_graphe
from pathlib import Path
from tempfile import TemporaryDirectory

fichiers = [
    "CA-GrQc.txt",
    "FacebookSites.csv",
    "GitHub.csv",
    "twitchDE.csv",
    "Wikipedia1.csv"
]

for nom in fichiers:

    graphe = charger_graphe(f"data/{nom}")

    n = len(graphe)
    m = sum(len(voisins) for voisins in graphe.values()) // 2

    print(f"\n{nom}")
    print(f"Nombre de sommets : {n}")
    print(f"Nombre d'arêtes : {m}")
    print(f"Graphe symétrique : {all(s in graphe[v] for s in graphe for v in graphe[s])}")

    # Vérifier que le graphe n'est pas vide
    assert n > 0
    assert m > 0

    # Vérifier la symétrie du graphe
    assert all(
        sommet in graphe[voisin]
        for sommet, voisins in graphe.items()
        for voisin in voisins
    )

    # Vérifier l'absence de boucles
    assert all(
        sommet not in voisins
        for sommet, voisins in graphe.items()
    )

with TemporaryDirectory() as dossier:
    chemin = Path(dossier) / "test.txt"

    chemin.write_text(
        "# Commentaire\n"
        "1 2\n"
        "2 1\n"
        "3 4\n"
        "5 5\n",
        encoding="utf-8"
    )

    graphe = charger_graphe(chemin)

    assert graphe == {
        1: {2},
        2: {1},
        3: {4},
        4: {3},
        5: set()
    }

print("\nTous les tests de chargement sont réussis !")