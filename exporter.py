"""Crée objectif-c2.zip, à envoyer sur le serveur. Jamais de compte, de clé ni d'enregistrement dedans."""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
KEEP = ["config", "training", "manage.py", "passenger_wsgi.py", "requirements.txt",
        "requirements-postgres.txt", ".env.example"]

with zipfile.ZipFile(ROOT / "objectif-c2.zip", "w", zipfile.ZIP_DEFLATED) as archive:
    for name in KEEP:
        path = ROOT / name
        for file in sorted(path.rglob("*")) if path.is_dir() else [path]:
            if file.is_file() and "__pycache__" not in file.parts and file.suffix != ".part":
                archive.write(file, file.relative_to(ROOT))
    print(f"objectif-c2.zip : {len(archive.namelist())} fichiers")
