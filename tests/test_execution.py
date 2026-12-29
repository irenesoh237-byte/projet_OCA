import os
import subprocess
import sys
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent

SCRIPTS = [
    "test_chargement.py",
    "test_parametres.py",
    "test_composantes.py",
    "test_degres.py",
    "test_degenerescence.py",
    "test_distances.py",
    "test_triangles.py",
    "test_graphes_aleatoires.py",
    "test_graphes_reels.py",
    "test_distances_reels.py",
    "test_triangles_reels.py",
]


@pytest.mark.parametrize("script", SCRIPTS)
def test_script_validation(script):
    environnement = os.environ.copy()
    chemin_python = str(RACINE)
    ancien_chemin = environnement.get("PYTHONPATH", "")

    environnement["PYTHONPATH"] = os.pathsep.join(
        filtre for filtre in [chemin_python, ancien_chemin] if filtre
    )

    resultat = subprocess.run(
        [sys.executable, str(RACINE / "tests" / script)],
        cwd=RACINE,
        capture_output=True,
        text=True,
        timeout=180,
        env=environnement
    )

    assert resultat.returncode == 0, (
        f"Échec du script {script}\n"
        f"Sortie standard :\n{resultat.stdout}\n"
        f"Erreurs :\n{resultat.stderr}"
    )