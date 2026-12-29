
import random

from src.degenerescence import calculer_degenerescence
from src.triangles import (
    compter_triangles_methode_orientee,
    calculer_clustering_global
)
from src.distances import calculer_borne_inferieure


def generer_graphe_aleatoire(n, p, graine=None):
    """
    Génère un graphe aléatoire G(n,p).

    Chaque paire de sommets distincts est reliée avec
    une probabilité p.

    Retourne un dictionnaire : sommet -> ensemble de voisins.
    """

    if n < 0:
        raise ValueError("Le nombre de sommets doit être positif.")

    if not 0 <= p <= 1:
        raise ValueError("La probabilité p doit être comprise entre 0 et 1.")

    generateur = random.Random(graine)

    graphe = {
        sommet: set()
        for sommet in range(n)
    }

    for u in range(n):
        for v in range(u + 1, n):

            if generateur.random() < p:
                graphe[u].add(v)
                graphe[v].add(u)

    return graphe


def generer_graphe_avec_m_aretes(n, m, graine=None):
    """
    Génère un graphe aléatoire simple avec exactement m arêtes.

    Cette méthode est une approximation pratique de G(n,p)
    pour les grands graphes.

    Les arêtes sont choisies uniformément parmi les paires
    possibles de sommets.
    """

    nombre_max_aretes = n * (n - 1) // 2

    if n < 0:
        raise ValueError("Le nombre de sommets doit être positif.")

    if m < 0 or m > nombre_max_aretes:
        raise ValueError("Le nombre d'arêtes demandé est invalide.")

    generateur = random.Random(graine)

    graphe = {
        sommet: set()
        for sommet in range(n)
    }

    aretes = set()

    while len(aretes) < m:

        u = generateur.randrange(n)
        v = generateur.randrange(n)

        if u == v:
            continue

        if u > v:
            u, v = v, u

        if (u, v) not in aretes:
            aretes.add((u, v))
            graphe[u].add(v)
            graphe[v].add(u)

    return graphe


def calculer_statistiques(graphe):
    """
    Calcule les principales caractéristiques d'un graphe.
    """

    nombre_sommets = len(graphe)

    nombre_aretes = sum(
        len(voisins)
        for voisins in graphe.values()
    ) // 2

    degre_maximal = max(
        (len(voisins) for voisins in graphe.values()),
        default=0
    )

    # Dégénérescence et ordre de dégénérescence
    degenerescence, ordre = calculer_degenerescence(graphe)

    # Nombre de triangles avec la méthode orientée
    nombre_triangles = compter_triangles_methode_orientee(
        graphe,
        ordre
    )

    # Coefficient de clustering
    clustering = calculer_clustering_global(
        graphe,
        nombre_triangles
    )

    # Borne inférieure du diamètre
    borne_diametre = calculer_borne_inferieure(graphe)

    return {
        "sommets": nombre_sommets,
        "aretes": nombre_aretes,
        "degre_maximal": degre_maximal,
        "degenerescence": degenerescence,
        "clustering": clustering,
        "borne_diametre": borne_diametre
    }

def calculer_probabilite(n, m):
    """
    Calcule la probabilité p correspondant à n sommets
    et m arêtes dans le modèle G(n,p).
    """

    if n < 2:
        return 0.0

    return (2 * m) / (n * (n - 1))
