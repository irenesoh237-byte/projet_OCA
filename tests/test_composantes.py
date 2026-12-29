
from src.composantes import trouver_composantes


graphe = {
    1: {2},
    2: {1},
    3: {4},
    4: {3},
    5: set(),
    6: {7},
    7: {6}
}

composantes = trouver_composantes(graphe)

print("Composantes trouvées :")

for i, composante in enumerate(composantes, start=1):
    print(f"Composante {i} : {sorted(composante)}")

assert len(composantes) == 4
assert {1, 2} in composantes
assert {3, 4} in composantes
assert {5} in composantes
assert {6, 7} in composantes

print("\nTous les tests sont réussis !")
