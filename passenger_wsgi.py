"""Point d'entrée pour o2switch (cPanel, « Setup Python App »)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.wsgi import application  # noqa: E402, F401
