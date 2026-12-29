
import csv
from pathlib import Path


def charger_graphe(chemin):
    """
    Charge un graphe non orienté à partir d'un fichier.
    Retourne un dictionnaire : sommet -> ensemble de voisins.
    """

    chemin = Path(chemin)
    graphe = {}

    with chemin.open("r", encoding="utf-8-sig", newline="") as fichier:

        if chemin.suffix.lower() == ".csv":
            lignes = csv.reader(fichier)
        else:
            lignes = fichier

        premiere_ligne = True

        for ligne in lignes:

            if isinstance(ligne, str):
                ligne = ligne.strip()

                if not ligne or ligne.startswith("#"):
                    continue

                elements = ligne.split()
            else:
                elements = [element.strip() for element in ligne]

                if not elements or not any(elements):
                    continue

            if len(elements) < 2:
                continue

            try:
                sommet1 = int(elements[0])
                sommet2 = int(elements[1])

            except ValueError:
                if premiere_ligne:
                    premiere_ligne = False
                    continue

                raise ValueError(
                    f"Ligne invalide dans le fichier {chemin}: {elements}"
                )

            premiere_ligne = False

            # Conserver les sommets, même en cas de boucle
            graphe.setdefault(sommet1, set())
            graphe.setdefault(sommet2, set())

            # Ignorer les boucles
            if sommet1 == sommet2:
                continue

            # Ajouter les arêtes dans les deux sens
            graphe[sommet1].add(sommet2)
            graphe[sommet2].add(sommet1)

    return graphe
