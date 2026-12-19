"""Crea la base local y las cuentas ficticias. Ejecutar desde cualquier carpeta."""
import os
import sqlite3
from pathlib import Path

import django
from django.core.management import call_command

BASE_DIR = Path(__file__).resolve().parent
DB = BASE_DIR / "gpon_alert.sqlite3"
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")


def main():
    django.setup()
    from django.contrib.auth import get_user_model

    with sqlite3.connect(DB) as db:
        existe = db.execute(
            "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'olt'"
        ).fetchone()
        if not existe:
            db.executescript((BASE_DIR / "crear_bd.sql").read_text(encoding="utf-8"))

    call_command("migrate", interactive=False, verbosity=0)
    for nombre in ("operador.demo", "tecnico.demo", "supervisor.demo"):
        usuario, creado = get_user_model().objects.get_or_create(username=nombre)
        if creado:
            usuario.set_password("GponDemo2026!")
            usuario.save(update_fields=["password"])
    print(f"Base de demostración lista: {DB.name}")


if __name__ == "__main__":
    main()
