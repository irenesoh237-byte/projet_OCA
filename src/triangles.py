from itertools import combinations


def compter_triangles_methode_naive(graphe):
    """
    Compte les triangles en testant toutes les paires
    de voisins de chaque sommet.

    Chaque triangle est compté trois fois.
    """

    compteur = 0

    for sommet in graphe:
        voisins = list(graphe[sommet])

        for u, v in combinations(voisins, 2):
            if v in graphe[u]:
                compteur += 1

    return compteur // 3


def compter_triangles_methode_orientee(graphe, ordre_degenerescence):
    """
    Compte les triangles en orientant les arêtes vers
    les sommets qui apparaissent plus tard dans l'ordre
    de dégénérescence.

    Chaque triangle est compté une seule fois.
    Complexité : O(m * k).
    """

    rang = {
        sommet: indice
        for indice, sommet in enumerate(ordre_degenerescence)
    }

    sortants = {
        sommet: set()
        for sommet in graphe
    }

    # Orientation des arêtes
    for sommet in graphe:
        for voisin in graphe[sommet]:
            if rang[sommet] < rang[voisin]:
                sortants[sommet].add(voisin)

    compteur = 0

    # Recherche des triangles orientés
    for sommet in graphe:
        voisins = list(sortants[sommet])

        for u, v in combinations(voisins, 2):
            if v in sortants[u] or u in sortants[v]:
                compteur += 1

    return compteur


def calculer_clustering_global(graphe, nombre_triangles):
    """
    Calcule le coefficient de clustering global :

    C = 3 * T / nombre de chemins de longueur 2.
    """

    triplets = sum(
        len(voisins) * (len(voisins) - 1) // 2
        for voisins in graphe.values()
    )

    if triplets == 0:
        return 0.0

    return (3 * nombre_triangles) / triplets