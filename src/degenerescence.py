from collections import deque


def calculer_degenerescence(graphe):

    n = len(graphe)

    if n == 0:
        return 0, []

    # 1. Calcul des degrés initiaux
    degres = {
        sommet: len(graphe[sommet])
        for sommet in graphe
    }

    degre_max = max(degres.values())

    # 2. Comptage des sommets par degré
    debut = [0] * (degre_max + 1)

    for sommet in graphe:
        debut[degres[sommet]] += 1

    # 3. Calcul des positions de début des buckets
    position_debut = 0

    for d in range(degre_max + 1):
        nombre = debut[d]
        debut[d] = position_debut
        position_debut += nombre

    # 4. Placement des sommets dans le tableau
    sommets = [None] * n
    position = {}

    for sommet in graphe:
        d = degres[sommet]
        position[sommet] = debut[d]
        sommets[debut[d]] = sommet
        debut[d] += 1

    # 5. Restauration des positions de début des buckets
    for d in range(degre_max, 0, -1):
        debut[d] = debut[d - 1]

    debut[0] = 0

    # 6. Parcours des sommets dans l'ordre des degrés
    degenerescence = 0

    for i in range(n):

        sommet = sommets[i]
        degenerescence = max(degenerescence, degres[sommet])

        # Mise à jour des degrés des voisins
        for voisin in graphe[sommet]:

            if degres[voisin] > degres[sommet]:

                d = degres[voisin]

                p_voisin = position[voisin]
                p_premier = debut[d]

                premier = sommets[p_premier]

                # Échange des positions
                sommets[p_voisin] = premier
                sommets[p_premier] = voisin

                position[voisin] = p_premier
                position[premier] = p_voisin

                # Mise à jour du début du bucket
                debut[d] += 1

                # Diminution du degré
                degres[voisin] -= 1

    return degenerescence, sommets



def calculer_taille_k_core(graphe, k):

    if k <= 0:
        return len(graphe)

    # Calcul des degrés
    degres = {
        sommet: len(graphe[sommet])
        for sommet in graphe
    }

    # Sommets encore présents
    restants = set(graphe.keys())

    # File des sommets ayant un degré inférieur à k
    file = deque(
        sommet for sommet in graphe
        if degres[sommet] < k
    )

    # Suppression progressive des sommets
    while file:

        sommet = file.popleft()

        if sommet not in restants:
            continue

        restants.remove(sommet)

        for voisin in graphe[sommet]:

            if voisin in restants:
                degres[voisin] -= 1

                if degres[voisin] < k:
                    file.append(voisin)

    return len(restants)
