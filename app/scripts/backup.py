import sqlite3
from pathlib import Path
from datetime import datetime
from contextlib import closing

BASE_DIR = Path(__file__).resolve().parent.parent.parent

DATABASE = BASE_DIR / "task_manager.db"
BACKUP_DIR = BASE_DIR / "backups"

BACKUP_DIR.mkdir(exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

backup_file = BACKUP_DIR / f"backup_{timestamp}.db"

if not DATABASE.is_file():
    raise FileNotFoundError("Base de données introuvable")

with closing(sqlite3.connect(DATABASE)) as source:
    with closing(sqlite3.connect(backup_file)) as destination:
        source.backup(destination)

        result = destination.execute(
            "PRAGMA integrity_check"
        ).fetchone()

        if result[0] != "ok":
            raise RuntimeError("Sauvegarde invalide")

print(f"Sauvegarde réussie : {backup_file}")