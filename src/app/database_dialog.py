
from pathlib import Path
import sqlite3

from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QFileDialog, QMessageBox

from database.connection import PROJECT_ROOT, open_existing_database


AUTH_DATABASE_PATH = PROJECT_ROOT / "data" / "usuarios.db"
DEFAULT_OPERATIONAL_PATH = (
    Path.home() / "Documents" / "BASES" / "PyT-Minas.db"
)

OPERATIONAL_DATABASE_KEY = "database/operational_path"


def _validate_schema(database_path: Path, database_type: str) -> None:
    """Comprueba que el archivo corresponde a la base esperada."""

    with sqlite3.connect(str(database_path)) as connection:
        tables = {
            row[0]
            for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            ).fetchall()
        }

    if database_type == "auth":
        required = {"usuarios", "alembic_version_auth"}
    else:
        required = {
            "usuarios_referencia",
            "alembic_version_operational",
            "auditoria",
            "empresas",
            "volqueta_incorporaciones",
        }

    missing = required - tables

    if missing:
        raise ValueError(
            "El archivo seleccionado no corresponde a la base de datos "
            f"{'de usuarios' if database_type == 'auth' else 'operativa'} "
            f"de PyT-Minas.\n\nTablas faltantes: "
            f"{', '.join(sorted(missing))}"
        )


def _open_valid_database(database_path: Path, database_type: str):
    """Abre una base existente y verifica su estructura."""

    engine, SessionLocal = open_existing_database(database_path)

    try:
        _validate_schema(database_path, database_type)
        return engine, SessionLocal, str(database_path.resolve())
    except Exception:
        engine.dispose()
        raise


def open_auth_database(parent=None):
    """Abre exclusivamente la base fija data/usuarios.db."""

    if not AUTH_DATABASE_PATH.is_file():
        QMessageBox.critical(
            parent,
            "Base de usuarios no encontrada",
            "No se encontró la base de datos de usuarios:\n\n"
            f"{AUTH_DATABASE_PATH}\n\n"
            "Esta base debe existir antes de iniciar PyT-Minas.",
        )
        return None

    try:
        return _open_valid_database(AUTH_DATABASE_PATH, "auth")
    except Exception as error:
        QMessageBox.critical(
            parent,
            "Error en la base de usuarios",
            str(error),
        )
        return None


def _get_saved_operational_path():
    settings = QSettings("PyT-Minas", "PyT-Minas")
    saved = settings.value(OPERATIONAL_DATABASE_KEY, "", type=str)

    if saved:
        return Path(saved).expanduser()

    return DEFAULT_OPERATIONAL_PATH


def _save_operational_path(database_path: str) -> None:
    settings = QSettings("PyT-Minas", "PyT-Minas")
    settings.setValue(OPERATIONAL_DATABASE_KEY, database_path)


def open_operational_database(parent=None):
    """
    Abre la base operativa existente.

    Primero intenta la última ubicación guardada.
    Si no está disponible o no es válida, permite localizar
    una base operativa existente.
    Nunca crea una base de datos.
    """

    saved_path = _get_saved_operational_path()

    candidates = [saved_path]

    if DEFAULT_OPERATIONAL_PATH != saved_path:
        candidates.append(DEFAULT_OPERATIONAL_PATH)

    for candidate in candidates:
        if not candidate.is_file():
            continue

        try:
            result = _open_valid_database(candidate, "operational")
            _save_operational_path(result[2])
            return result
        except Exception as error:
            QMessageBox.warning(
                parent,
                "No se pudo abrir la base de datos",
                f"No se pudo utilizar:\n{candidate}\n\n{error}",
            )

    while True:
        selected_path, _ = QFileDialog.getOpenFileName(
            parent,
            "Localizar base de datos operativa de PyT-Minas",
            str(DEFAULT_OPERATIONAL_PATH.parent),
            "Bases de datos SQLite (*.db *.sqlite *.sqlite3)",
        )

        if not selected_path:
            return None

        try:
            result = _open_valid_database(
                Path(selected_path),
                "operational",
            )
            _save_operational_path(result[2])
            return result

        except Exception as error:
            QMessageBox.warning(
                parent,
                "Base de datos no válida",
                str(error),
            )
