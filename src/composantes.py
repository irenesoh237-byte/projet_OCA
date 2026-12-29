
from collections import deque


def trouver_composantes(graphe):
    """
    Identifie toutes les composantes connexes d'un graphe non orienté.

    Retourne une liste d'ensembles de sommets.
    """

    visites = set()
    composantes = []

    for depart in graphe:

        if depart in visites:
            continue

        composante = set()
        file = deque([depart])
        visites.add(depart)

        while file:

            sommet = file.popleft()
            composante.add(sommet)

            for voisin in graphe[sommet]:

                if voisin not in visites:
                    visites.add(voisin)
                    file.append(voisin)

        composantes.append(composante)

    return composantes
