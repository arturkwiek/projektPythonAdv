from __future__ import annotations

import os
import sys

# Upewniamy się, że katalog projektu (z folderem "src") jest na sys.path,
# żeby importy typu `from src...` działały w testach uruchamianych przez pytest.
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)
