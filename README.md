# Projet OCA — Analyse de graphes

## 1. Présentation du projet

Ce dépôt contient notre projet réalisé dans le cadre du cours **Outils pour la conception d'algorithmes (OCA)**.

L'objectif est d'étudier plusieurs graphes réels, de programmer différents algorithmes d'analyse et de comparer leurs propriétés avec celles de graphes aléatoires.

Les fonctionnalités prévues sont :

1. Calcul des paramètres fondamentaux des graphes : nombre de sommets, nombre d'arêtes, degrés maximal et moyen.
2. Étude et représentation des distributions de degrés, en échelles linéaire et logarithmique.
3. Calcul de la dégénérescence, de l'ordre de dégénérescence et du nombre de sommets dans le k-core correspondant.
4. Comptage des triangles selon deux méthodes et calcul du coefficient de clustering global.
5. Calcul du diamètre exact pour les graphes demandés et d'une borne inférieure pour les autres.
6. Génération et comparaison de graphes aléatoires (G(n,p)).

## 2. Organisation du projet

```text
projet_OCA/
│
├── data/                       # Jeux de données
│   ├── CA-GrQc.txt
│   ├── FacebookSites.csv
│   ├── GitHub.csv
│   ├── twitchDE.csv
│   └── Wikipedia1.csv
│
├── src/                        # Code source
│   ├── __init__.py
│   ├── main.py
│   ├── chargement.py
│   ├── parametres.py
│   ├── composantes.py
│   ├── degres.py
│   ├── degenerescence.py
│   ├── triangles.py
│   ├── distances.py
│   └── graphes_aleatoires.py
│
├── tests/                      # Tests des fonctionnalités
│   ├── __init__.py
│   ├── test_chargement.py
│   ├── test_parametres.py
│   ├── test_composantes.py
│   ├── test_degres.py
│   ├── test_degenerescence.py
│   ├── test_triangles.py
│   ├── test_distances.py
│   └── test_graphes_aleatoires.py
│
├── results/                    # Résultats numériques
├── figures/                    # Graphiques générés
│
├── .gitignore
├── requirements.txt
└── README.md
```

### Rôle des principaux modules

| Module                  | Responsabilité                                   |
| ----------------------- | ------------------------------------------------ |
| `chargement.py`         | Lecture des fichiers et construction des graphes |
| `parametres.py`         | Calcul des paramètres fondamentaux               |
| `composantes.py`        | Recherche des composantes connexes               |
| `degres.py`             | Calcul et distribution des degrés                |
| `degenerescence.py`     | Dégénérescence, ordre et k-core                  |
| `triangles.py`          | Comptage des triangles et clustering             |
| `distances.py`          | Distances, diamètre et bornes                    |
| `graphes_aleatoires.py` | Génération et analyse des graphes aléatoires     |
| `main.py`               | Point d'entrée pour exécuter le projet           |

Les fichiers de tests permettent de vérifier chaque fonctionnalité indépendamment.

## 3. Prérequis

Avant de commencer, il faut disposer de :

- Git : [https://git-scm.com/downloads](https://git-scm.com/downloads)
- Python 3.12 recommandé : [https://www.python.org/downloads/](https://www.python.org/downloads/)
- Un éditeur de code, par exemple Visual Studio Code : [https://code.visualstudio.com/](https://code.visualstudio.com/)

Pour vérifier les installations :

```bash
git --version
python --version
```

Sous Windows, si la commande `python` ne fonctionne pas, essayer :

```bash
py --version
```

## 4. Récupérer le projet depuis GitHub

Ouvrir un terminal (Git Bash, par exemple).

Se placer dans le dossier où le projet doit être téléchargé :

```bash
cd "Documents/IATIC4/outils pour la conception d'algorithmes"
```

Cloner le dépôt :

```bash
git clone https://github.com/irenesoh237-byte/projet_OCA.git
```

Entrer dans le dossier du projet :

```bash
cd projet_OCA
```

Vérifier que le dépôt est correctement récupéré :

```bash
git status
```

La commande doit indiquer que le dépôt est sur la branche `main` ou sur une autre branche explicitement sélectionnée.

## 5. Créer sa propre branche de travail — OBLIGATOIRE

**Chaque collaboratrice doit travailler sur sa propre branche. Il ne faut pas développer directement sur `main`.**

La branche `main` sert de base commune et contient le travail validé et intégré.

### 5.1. Récupérer les dernières modifications

Avant de créer sa branche :

```bash
git switch main
git pull origin main
```

### 5.2. Créer sa branche personnelle

Chaque personne doit choisir un nom de branche distinct.

Exemple&#x20;

```bash
git switch -c maelle
```

Ces commandes créent une branche locale à partir de `main` et positionnent automatiquement le terminal dessus.

### 5.3. Publier sa branche sur GitHub

La première fois, il faut envoyer la branche sur GitHub :

```bash
git push -u origin maelle
```



L'option `-u` associe la branche locale à sa branche distante. Pour les prochains envois, un simple `git push` suffira.

### 5.4. Vérifier la branche active

À tout moment, utiliser :

```bash
git branch
```

La branche active est précédée d'un astérisque `*`.

Exemple :

```text
  main
* maelle
  victoire
```

**Attention :** avant de modifier un fichier, vérifier que l'on est bien sur sa propre branche.

## 6. Installer les dépendances Python

Chaque personne doit créer son propre environnement virtuel. Celui-ci n'est pas partagé via Git.

Depuis la racine du projet :

### Sous Windows avec Git Bash

Créer l'environnement :

```bash
py -m venv .venv
```

L'activer :

```bash
source .venv/Scripts/activate
```

### Sous Windows avec PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### Sous Linux ou macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Une fois l'environnement activé, installer les dépendances :

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Pour vérifier que l'environnement fonctionne :

```bash
python --version
python -m pip list
```

Le nom `(.venv)` doit apparaître au début de la ligne du terminal lorsque l'environnement est activé.

### Ajouter une nouvelle dépendance

Si une nouvelle bibliothèque est nécessaire au projet, elle doit être installée dans l'environnement virtuel puis ajoutée à `requirements.txt`.

Exemple :

```bash
python -m pip install nom-de-la-bibliotheque
python -m pip freeze > requirements.txt
```

La modification de `requirements.txt` doit être partagée avec l'autre collaboratrice.

## 7. Jeux de données

Les cinq jeux de données utilisés sont :

| Fichier             | Format                                   |
| ------------------- | ---------------------------------------- |
| `CA-GrQc.txt`       | Texte, séparé par espaces ou tabulations |
| `FacebookSites.csv` | CSV                                      |
| `GitHub.csv`        | CSV                                      |
| `twitchDE.csv`      | CSV                                      |
| `Wikipedia1.csv`    | CSV                                      |

Ils doivent être placés dans le dossier `data/` à la racine du projet.

Vérifier leur présence :

```bash
ls -lh data/
```

Les cinq fichiers doivent être visibles.

**Important :** le clonage récupère les jeux de données uniquement s'ils ont été ajoutés et envoyés sur GitHub. Si les fichiers ne sont pas présents dans le dépôt, il faut les télécharger séparément et les placer dans `data/`.

## 8. Conventions de représentation des graphes

Pour garantir la cohérence des résultats, nous adoptons les conventions suivantes :

- Les graphes sont considérés comme non orientés.
- Les identifiants originaux des sommets sont conservés.
- La représentation retenue est une liste d'adjacence basée sur des dictionnaires Python et des ensembles (`set`).
- Les boucles sont supprimées, mais le sommet concerné est conservé.
- Les arêtes en double sont comptabilisées une seule fois.
- Chaque arête est représentée dans les deux sens dans la liste d'adjacence.

Exemple de représentation :

```python
graphe = {
    1: {2, 3},
    2: {1},
    3: {1}
}
```

## 9. Travailler correctement avec Git

### 9.1. Avant de commencer à travailler

Vérifier sa branche :

```bash
git branch
```

Récupérer les dernières modifications de sa branche :

```bash
git pull
```

### 9.2. Enregistrer son travail

Vérifier les fichiers modifiés :

```bash
git status
```

Ajouter les fichiers concernés :

```bash
git add src/ tests/
```

Créer un commit avec un message explicite :

```bash
git commit -m "Ajouter le calcul des paramètres fondamentaux"
```

Envoyer les modifications sur GitHub :

```bash
git push
```

### 9.3. Récupérer les modifications de sa propre branche

```bash
git pull
```

### 9.4. Intégrer le travail dans la branche principale

Quand une fonctionnalité est terminée et testée :

1. Envoyer les commits de sa branche sur GitHub avec `git push`.
2. Ouvrir le dépôt GitHub.
3. Créer une Pull Request (PR) de sa branche vers `main`.
4. Faire relire les modifications par l'autre collaboratrice.
5. Vérifier que les tests passent.
6. Fusionner la Pull Request après validation.

**Ne pas fusionner directement des modifications non testées dans `main`.**

## 10. Organisation du travail en binôme

Nous allons répartir les fonctionnalités entre les deux collaboratrices afin de limiter les modifications simultanées des mêmes fichiers.

Chaque fonctionnalité doit être développée sur une branche personnelle, testée, puis intégrée à `main` par Pull Request.

La répartition précise des tâches sera définie ensemble et pourra évoluer selon l'avancement du projet.

### Règles de collaboration

- Chacune travaille sur sa propre branche.
- Les conventions communes doivent être respectées.
- Toute modification importante doit être communiquée à l'autre personne.
- Les fonctions doivent être testées avant leur intégration.
- Une fonctionnalité ne doit pas être fusionnée si elle casse les fonctionnalités déjà validées.
- Les interfaces entre les modules doivent être discutées avant le développement parallèle.

## 11. Exécuter le projet

Depuis la racine du dépôt, avec l'environnement virtuel activé :

```bash
python -m src.main
```

Le point d'entrée est `src/main.py`.

Au début du développement, tous les modules ne seront pas encore implémentés. Certaines fonctionnalités ne seront donc disponibles qu'après leur réalisation.

## 12. Exécuter les tests

Nous utiliserons `unittest`, qui est intégré à Python.

Pour lancer tous les tests depuis la racine :

```bash
python -m unittest discover -s tests -v
```

Pour lancer les tests d'un seul module, par exemple :

```bash
python -m unittest tests.test_chargement -v
```

Chaque fonctionnalité doit disposer de tests adaptés, notamment pour les cas limites.

## 13. Commandes Git utiles

| Commande                  | Utilité                                            |
| ------------------------- | -------------------------------------------------- |
| `git status`              | Voir les modifications                             |
| `git branch`              | Voir les branches locales                          |
| `git branch -a`           | Voir les branches locales et distantes             |
| `git switch main`         | Revenir sur `main`                                 |
| `git switch nom-branche`  | Changer de branche                                 |
| `git pull`                | Récupérer les modifications de la branche courante |
| `git add .`               | Ajouter toutes les modifications                   |
| `git commit -m "message"` | Créer un commit                                    |
| `git push`                | Envoyer les commits sur GitHub                     |
| `git log --oneline`       | Consulter l'historique des commits                 |

---

## 14. Rappel essentiel

**Avant chaque session de travail :**

1. Ouvrir le dossier du projet.
2. Activer l'environnement virtuel.
3. Vérifier que l'on est sur sa propre branche.
4. Récupérer les dernières modifications de cette branche.
5. Travailler uniquement sur les fonctionnalités attribuées.
6. Tester les modifications.
7. Faire des commits réguliers.
8. Envoyer son travail sur GitHub.

**La branche `main` reste notre base commune : aucun développement quotidien ne doit être effectué directement dessus.**
