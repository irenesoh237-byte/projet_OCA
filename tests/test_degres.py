
from src.degres import (
    calculer_distribution_degres,
    calculer_frequences_degres
)


graphe = {
    1: {2, 3},
    2: {1, 3},
    3: {1, 2, 4},
    4: {3},
    5: set()
}

distribution = calculer_distribution_degres(graphe)
frequences = calculer_frequences_degres(graphe)

print("Distribution des degrés :")
print(distribution)

print("\nFréquences des degrés :")
print(frequences)

assert distribution == {
    0: 1,
    1: 1,
    2: 2,
    3: 1
}

assert frequences == {
    0: 0.2,
    1: 0.2,
    2: 0.4,
    3: 0.2
}

print("\nTous les tests sont réussis !")
