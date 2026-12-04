import sqlite3
from pathlib import Path
from contextlib import closing

BASE_DIR = Path(__file__).resolve().parent.parent.parent
BACKUP_DIR = BASE_DIR / "backups"

backups = sorted(BACKUP_DIR.glob("backup_*.db"))

if not backups:
    raise FileNotFoundError("Aucune sauvegarde disponible")

latest_backup = backups[-1]

with closing(sqlite3.connect(latest_backup)) as source:
    with closing(sqlite3.connect(":memory:")) as destination:

        source.backup(destination)

        result = destination.execute(
            "PRAGMA integrity_check"
        ).fetchone()

        if result[0] != "ok":
            raise RuntimeError("Restauration invalide")

        tables = destination.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()

        print("Tables restaurées :", tables)
        print("Restauration réussie")