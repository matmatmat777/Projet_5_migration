# tests/conftest.py
from pathlib import Path
import sys

# Ajoute le répertoire "src" au PYTHONPATH pendant les tests
ROOT = Path(__file__).resolve().parents[1]  # dossier du projet
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))
