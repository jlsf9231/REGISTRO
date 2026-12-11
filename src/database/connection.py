
"""Conexiones y creación de las bases de datos de PyT-Minas."""

import sqlite3
from pathlib import Path

from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine, event
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker


# Directorio raíz del proyecto.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Configuraciones independientes de Alembic.
ALEMBIC_AUTH_CONFIG = PROJECT_ROOT / "alembic_auth.ini"
ALEMBIC_OPERATIONAL_CONFIG = PROJECT_ROOT / "alembic_operational.ini"


def _validate_database_path(database_path: str | Path) -> Path:
    """Valida y normaliza la ruta de una base de datos."""

    path = Path(database_path).expanduser().resolve()

    if path.suffix.lower() not in {".db", ".sqlite", ".sqlite3"}:
        raise ValueError(
            "El archivo debe tener extensión .db, .sqlite o .sqlite3."
        )

    if not path.parent.exists():
        raise FileNotFoundError(
            f"La carpeta seleccionada no existe: {path.parent}"
        )

    if path.exists() and not path.is_file():
        raise ValueError("La ruta seleccionada no corresponde a un archivo.")

    return path


def _create_engine(database_path: Path) -> Engine:
    """Crea un motor SQLAlchemy con claves foráneas activadas."""

    engine = create_engine(
        f"sqlite:///{database_path.as_posix()}",
        connect_args={"check_same_thread": False},
    )

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    return engine


def _create_session_factory(engine: Engine):
    """Crea la fábrica de sesiones SQLAlchemy."""

    return sessionmaker(
        bind=engine,
        autoflush=False,
        expire_on_commit=False,
    )


def _check_database_integrity(database_path: Path) -> None:
    """Comprueba la integridad de una base SQLite existente."""

    connection = sqlite3.connect(
        str(database_path),
        timeout=10,
    )

    try:
        result = connection.execute("PRAGMA quick_check").fetchone()

        if not result or result[0] != "ok":
            raise sqlite3.DatabaseError(
                f"La base de datos presenta problemas de integridad: {result}"
            )
    finally:
        connection.close()


def open_existing_database(database_path: str | Path):
    """
    Abre una base de datos existente.

    Retorna:
        (engine, SessionLocal)
    """

    path = _validate_database_path(database_path)

    if not path.exists():
        raise FileNotFoundError(
            f"No existe la base de datos: {path}"
        )

    _check_database_integrity(path)

    engine = _create_engine(path)
    SessionLocal = _create_session_factory(engine)

    return engine, SessionLocal


def _run_migrations(
    database_path: Path,
    alembic_ini: Path,
) -> None:
    """Ejecuta las migraciones correspondientes a una base de datos."""

    if not alembic_ini.is_file():
        raise FileNotFoundError(
            f"No se encontró la configuración de Alembic: {alembic_ini}"
        )

    config = Config(str(alembic_ini))

    database_url = f"sqlite:///{database_path.as_posix()}"

    # Escapar porcentajes para evitar problemas con ConfigParser.
    config.set_main_option(
        "sqlalchemy.url",
        database_url.replace("%", "%%"),
    )

    command.upgrade(config, "head")


def _create_new_database(
    database_path: str | Path,
    alembic_ini: Path,
):
    """Crea una base nueva aplicando sus migraciones."""

    path = _validate_database_path(database_path)

    if path.exists():
        raise FileExistsError(
            f"Ya existe un archivo en esta ubicación: {path}"
        )

    created = False

    try:
        _run_migrations(path, alembic_ini)
        created = path.exists()

        if not created:
            raise RuntimeError(
                "Alembic terminó sin crear el archivo de base de datos."
            )

        _check_database_integrity(path)

        engine = _create_engine(path)
        SessionLocal = _create_session_factory(engine)

        return engine, SessionLocal

    except Exception:
        if path.exists():
            path.unlink()

        raise


def create_new_auth_database(database_path: str | Path):
    """Crea usuarios.db utilizando exclusivamente sus migraciones."""

    return _create_new_database(
        database_path,
        ALEMBIC_AUTH_CONFIG,
    )


def create_new_operational_database(database_path: str | Path):
    """Crea volquetas.db utilizando exclusivamente sus migraciones."""

    return _create_new_database(
        database_path,
        ALEMBIC_OPERATIONAL_CONFIG,
    )
