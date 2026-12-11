
from pathlib import Path

from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QFileDialog, QMessageBox

from database.connection import open_existing_database


DATABASE_SETTINGS_KEY = "database/path"

DATABASE_FILTER = (
    "Bases de datos SQLite (*.db *.sqlite *.sqlite3)"
)


def open_default_database(parent=None):
    """
    Abre la base de datos predeterminada.

    Si la ubicación guardada no existe o no puede abrirse,
    permite seleccionar una base de datos existente.

    Nunca crea una base de datos nueva.

    Returns:
        tuple: (engine, SessionLocal, database_path)
        None: si el usuario cancela la selección.
    """

    settings = QSettings(
        "PyT-Minas",
        "PyT-Minas",
    )

    saved_path = settings.value(
        DATABASE_SETTINGS_KEY,
        "",
        type=str,
    )

    # Intentar abrir silenciosamente la ubicación predeterminada.
    if saved_path:
        path = Path(saved_path)

        if path.is_file():
            try:
                engine, SessionLocal = open_existing_database(
                    str(path)
                )

                return engine, SessionLocal, str(path.resolve())

            except Exception as error:
                QMessageBox.warning(
                    parent,
                    "Base de datos no disponible",
                    "No se pudo abrir la base de datos "
                    "predeterminada.\n\n"
                    f"Ubicación:\n{saved_path}\n\n"
                    f"Detalle:\n{error}\n\n"
                    "Selecciona la ubicación de una base "
                    "de datos existente.",
                )
        else:
            QMessageBox.warning(
                parent,
                "No se encontró la base de datos",
                "La base de datos predeterminada no está "
                "disponible.\n\n"
                f"Última ubicación:\n{saved_path}\n\n"
                "Selecciona la nueva ubicación de la "
                "base de datos existente.",
            )

    else:
        QMessageBox.information(
            parent,
            "Ubicación de la base de datos",
            "Todavía no se ha configurado una base de datos "
            "predeterminada.\n\n"
            "Selecciona la base de datos existente de "
            "PyT-Minas.",
        )

    # Solicitar una ubicación alternativa.
    while True:
        initial_directory = (
            str(Path(saved_path).parent)
            if saved_path
            else ""
        )

        selected_path, _ = QFileDialog.getOpenFileName(
            parent,
            "Localizar base de datos de PyT-Minas",
            initial_directory,
            DATABASE_FILTER,
        )

        if not selected_path:
            return None

        try:
            engine, SessionLocal = open_existing_database(
                selected_path
            )

            database_path = str(
                Path(selected_path).resolve()
            )

            # Guardar solamente después de abrir correctamente.
            settings.setValue(
                DATABASE_SETTINGS_KEY,
                database_path,
            )
            settings.sync()

            return engine, SessionLocal, database_path

        except Exception as error:
            QMessageBox.critical(
                parent,
                "Base de datos no válida",
                "No fue posible abrir la base de datos "
                "seleccionada.\n\n"
                f"{error}\n\n"
                "Selecciona otra base de datos existente.",
            )
