import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = str(REPO_ROOT / "src")

# Force this submission repo's src path to be first.
if SRC in sys.path:
    sys.path.remove(SRC)
sys.path.insert(0, SRC)

# If an outer mm_baseline was imported by the environment, remove it.
for name in list(sys.modules):
    if name == "mm_baseline" or name.startswith("mm_baseline."):
        del sys.modules[name]
