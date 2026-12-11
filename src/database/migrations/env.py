
from logging.config import fileConfig

from alembic import context

from database.base import Base
import database.models  # Registra todos los modelos


config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)


# Metadatos de todos los modelos de REGISTRO.
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Genera migraciones sin abrir una conexión."""

    url = config.get_main_option("sqlalchemy.url")

    if not url:
        raise RuntimeError(
            "No se ha configurado una base de datos."
        )

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
        render_as_batch=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """
    Ejecuta migraciones utilizando exclusivamente
    la conexión proporcionada por la aplicación.
    """

    connection = config.attributes.get("connection")

    if connection is None:
        raise RuntimeError(
            "No existe una conexión con la base de datos. "
            "REGISTRO debe abrir o crear explícitamente "
            "la base seleccionada por el usuario."
        )

    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        compare_type=True,
        render_as_batch=True,
    )

    with context.begin_transaction():
        context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
