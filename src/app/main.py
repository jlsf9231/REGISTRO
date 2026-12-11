
import sys

from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QMessageBox,
)

from app.database_dialog import open_default_database
from app.login_dialog import LoginDialog
from app.main_window import MainWindow

from modules.usuarios.services.authentication_service import authenticate


def main():
    application = QApplication(sys.argv)
    application.setApplicationName("PyT-Minas")
    application.setOrganizationName("PyT-Minas")

    engine = None
    session = None

    try:
        while True:
            login_dialog = LoginDialog()

            if login_dialog.exec() != QDialog.DialogCode.Accepted:
                return 0

            resultado = open_default_database(login_dialog)

            if resultado is None:
                return 0

            engine, SessionLocal, database_path = resultado
            session = SessionLocal()

            try:
                usuario = authenticate(
                    session,
                    login_dialog.username,
                    login_dialog.password,
                )

            except Exception as error:
                session.close()
                session = None

                engine.dispose()
                engine = None

                QMessageBox.critical(
                    login_dialog,
                    "Error de autenticación",
                    f"No se pudo verificar el usuario.\n\n{error}",
                )
                return 1

            if usuario is None:
                session.close()
                session = None

                engine.dispose()
                engine = None

                QMessageBox.warning(
                    login_dialog,
                    "Acceso denegado",
                    "El usuario o la contraseña son incorrectos, "
                    "o la cuenta está inactiva.",
                )
                continue

            login_dialog.guardar_preferencia_usuario()
            break

        window = MainWindow(
            username=usuario.nombre_completo,
            database_path=database_path,
            session=session,
        )

        window.showMaximized()

        return application.exec()

    except Exception as error:
        QMessageBox.critical(
            None,
            "Error de PyT-Minas",
            f"No se pudo iniciar la aplicación.\n\n{error}",
        )
        return 1

    finally:
        if session is not None:
            session.close()

        if engine is not None:
            engine.dispose()


if __name__ == "__main__":
    sys.exit(main())
