# Projet OCA — Analyse et comparaison de graphes

## 1. Présentation

Ce projet est réalisé dans le cadre du cours **Outils pour la conception d'algorithmes (OCA)**.

Il consiste à analyser cinq graphes réels et à comparer leurs propriétés avec celles de graphes aléatoires.

Les fonctionnalités implémentées sont :

1. Chargement et représentation de graphes non orientés simples.
2. Calcul des paramètres fondamentaux : nombre de sommets, nombre d'arêtes, degré maximal et degré moyen.
3. Recherche des composantes connexes.
4. Calcul et représentation des distributions de degrés.
5. Calcul de la dégénérescence, de l'ordre de dégénérescence et de la taille du k-core.
6. Comptage des triangles avec deux méthodes et calcul du clustering global.
7. Calcul du diamètre exact pour certains graphes et d'une borne inférieure par double balayage pour les autres.
8. Génération et comparaison de graphes aléatoires.
9. Production de tableaux et de graphiques.

## 2. Organisation du projet

```text
projet_OCA/
├── data/                   # Jeux de données
├── src/                    # Modules du programme
│   ├── __init__.py
│   ├── chargement.py
│   ├── parametres.py
│   ├── composantes.py
│   ├── degres.py
│   ├── degenerescence.py
│   ├── triangles.py
│   ├── distances.py
│   ├── graphes_aleatoires.py
│   ├── visualisation.py
│   └── main.py
├── tests/                  # Scripts de validation
├── resultats/              # Résultats numériques et graphiques
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## 3. Environnement et bibliothèques

Le projet utilise Python 3.

Les bibliothèques utilisées sont :

- **Matplotlib** : génération des représentations graphiques.
- **Pytest** : exécution des tests.
- **CSV**, **Pathlib**, **Collections**, **Itertools**, **Random**, **Time**, **OS**, **Subprocess**, **Sys** : bibliothèques standard de Python utilisées pour la manipulation des données, les calculs, les fichiers et l'exécution des tests.

Les dépendances externes sont indiquées dans `requirements.txt`.

Installation :

```bash
python -m pip install -r requirements.txt
```

## 4. Exécution du programme

Depuis la racine du projet :

```bash
python -m src.main
```

Le programme analyse les cinq graphes et enregistre les résultats dans le dossier `resultats/`.

## 5. Exemple d'utilisation sur un petit graphe

On peut représenter un graphe non orienté à l'aide d'un dictionnaire Python dans lequel chaque sommet est associé à l'ensemble de ses voisins.

Exemple :

```python
from src.parametres import calculer_parametres

graphe = {
    1: {2, 3},
    2: {1, 3},
    3: {1, 2, 4},
    4: {3}
}

parametres = calculer_parametres(graphe)

print(parametres)
```

Résultat attendu :

```text
{
    'nombre_sommets': 4,
    'nombre_aretes': 4,
    'degre_maximal': 3,
    'degre_moyen': 2.0
}
```

## 6. Exécution des tests

Les tests sont regroupés dans le dossier `tests/`.

Pour exécuter l'ensemble des tests :

```bash
python -m pytest -v
```

La configuration de pytest est définie dans `pytest.ini`.

## 7. Jeux de données étudiés

Les cinq graphes analysés sont :

- `CA-GrQc.txt`
- `FacebookSites.csv`
- `GitHub.csv`
- `twitchDE.csv`
- `Wikipedia1.csv`

Les fichiers correspondants sont stockés dans le dossier `data/`.

## 8. Résultats produits

Le dossier `resultats/` contient :

- `mesures.csv` : tableau récapitulatif des indicateurs calculés.
- Des graphiques de distribution des degrés en échelle linéaire.
- Des graphiques de distribution des degrés en échelle logarithmique.
- Des graphiques comparant les distributions des graphes réels et aléatoires.