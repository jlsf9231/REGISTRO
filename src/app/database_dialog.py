
from pathlib import Path

from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QFileDialog, QMessageBox

from database.connection import open_existing_database


DATABASE_FILENAME = "PyT-Minas.db"
DATABASE_FOLDER_KEY = "database/folder"
LEGACY_DATABASE_PATH_KEY = "database/path"


def _get_settings():
    return QSettings("PyT-Minas", "PyT-Minas")


def _get_saved_folder(settings):
    folder = settings.value(DATABASE_FOLDER_KEY, "", type=str)

    if folder:
        return Path(folder)

    # Compatibilidad con la configuración anterior.
    old_path = settings.value(LEGACY_DATABASE_PATH_KEY, "", type=str)

    if old_path:
        return Path(old_path).parent

    return None


def open_default_database(parent=None):
    settings = _get_settings()
    folder = _get_saved_folder(settings)

    while True:
        if folder is not None:
            database_path = folder / DATABASE_FILENAME

            if database_path.is_file():
                try:
                    engine, SessionLocal = open_existing_database(
                        str(database_path)
                    )

                    settings.setValue(DATABASE_FOLDER_KEY, str(folder))
                    settings.remove(LEGACY_DATABASE_PATH_KEY)
                    settings.sync()

                    return engine, SessionLocal, str(database_path)

                except Exception as error:
                    QMessageBox.warning(
                        parent,
                        "Base de datos no disponible",
                        f"No se pudo abrir la base de datos:\n"
                        f"{database_path}\n\n"
                        f"Detalle: {error}\n\n"
                        "Selecciona otra carpeta que contenga "
                        f"{DATABASE_FILENAME}."
                    )
            else:
                QMessageBox.warning(
                    parent,
                    "Base de datos no encontrada",
                    f"No se encontró {DATABASE_FILENAME} en:\n"
                    f"{folder}\n\n"
                    "Selecciona la carpeta donde se encuentra "
                    "la base de datos existente."
                )

        selected_folder = QFileDialog.getExistingDirectory(
            parent,
            "Seleccionar carpeta de la base de datos",
            str(folder) if folder and folder.exists() else "",
        )

        if not selected_folder:
            return None

        folder = Path(selected_folder)

        if not folder.is_dir():
            QMessageBox.warning(
                parent,
                "Carpeta no válida",
                "La ubicación seleccionada no es una carpeta válida."
            )
            continue

        database_path = folder / DATABASE_FILENAME

        if not database_path.is_file():
            QMessageBox.warning(
                parent,
                "Base de datos no encontrada",
                f"La carpeta seleccionada no contiene:\n"
                f"{DATABASE_FILENAME}\n\n"
                "No se creará una base de datos automáticamente."
            )
            continue
