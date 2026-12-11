
import sqlite3
from pathlib import Path

from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine, event
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker


def _validate_database_path(database_path: str | Path) -> Path:
    """Valida la ruta y extensión de una base SQLite."""

    path = Path(database_path).expanduser().resolve()

    if path.suffix.lower() not in (".db", ".sqlite", ".sqlite3"):
        raise ValueError(
            "El archivo debe tener una extensión SQLite válida."
        )

    if not path.parent.exists():
        raise FileNotFoundError(
            f"No existe la carpeta seleccionada: {path.parent}"
        )

    return path


def _create_engine(database_path: Path):
    """Crea el motor SQLAlchemy y activa las claves foráneas."""

    database_url = URL.create(
        "sqlite",
        database=str(database_path),
    )

    engine = create_engine(
        database_url,
        connect_args={"check_same_thread": False},
        echo=False,
    )

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    return engine


def _create_session_factory(engine):
    """Prepara las sesiones de trabajo con la base de datos."""

    return sessionmaker(
        bind=engine,
        autoflush=False,
        expire_on_commit=False,
    )


def open_existing_database(database_path: str | Path):
    """
    Abre una base SQLite existente.

    No crea archivos ni directorios automáticamente.
    """

    path = _validate_database_path(database_path)

    if not path.exists():
        raise FileNotFoundError(
            f"No existe la base de datos: {path}"
        )

    if not path.is_file():
        raise ValueError(
            "La ruta seleccionada no corresponde a un archivo."
        )

    try:
        connection = sqlite3.connect(
            path.as_uri() + "?mode=ro",
            uri=True,
        )

        result = connection.execute(
            "PRAGMA quick_check"
        ).fetchone()

        connection.close()

        if result is None or result[0] != "ok":
            raise ValueError(
                "La base de datos SQLite presenta errores."
            )

    except sqlite3.Error as error:
        raise ValueError(
            f"No se pudo abrir la base SQLite: {error}"
        ) from error

    engine = _create_engine(path)
    SessionLocal = _create_session_factory(engine)

    return engine, SessionLocal


def create_new_database(database_path: str | Path):
    """
    Crea una base SQLite nueva en la ubicación seleccionada.

    Ejecuta automáticamente las migraciones de Alembic.
    No sobrescribe archivos existentes.
    """

    path = _validate_database_path(database_path)

    if path.exists():
        raise FileExistsError(
            f"Ya existe un archivo en esta ubicación: {path}"
        )

    engine = _create_engine(path)

    try:
        # Ejecutar la migración inicial en la base seleccionada.
        project_root = Path(__file__).resolve().parents[2]

        alembic_config = Config(
            str(project_root / "alembic.ini")
        )

        with engine.begin() as connection:
            alembic_config.attributes["connection"] = connection

            command.upgrade(
                alembic_config,
                "head",
            )

    except Exception:
        engine.dispose()

        if path.exists():
            path.unlink()

        raise

    SessionLocal = _create_session_factory(engine)

    return engine, SessionLocal
