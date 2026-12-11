
import sys

from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QMessageBox,
)

from app.database_dialog import open_default_database
from app.login_dialog import LoginDialog
from app.main_window import MainWindow

from modules.usuarios.services.authentication_service import (
    authenticate,
)


def main():
    application = QApplication(sys.argv)

    application.setApplicationName("PyT-Minas")
    application.setOrganizationName("PyT-Minas")

    engine = None
    session = None
    window = None

    try:
        # 1. Mostrar primero el inicio de sesión.
        while True:
            login_dialog = LoginDialog()

            if login_dialog.exec() != QDialog.DialogCode.Accepted:
                return 0

            # 2. Localizar y abrir la base predeterminada.
            resultado = open_default_database(login_dialog)

            if resultado is None:
                return 0

            engine, SessionLocal, database_path = resultado
            session = SessionLocal()

            # 3. Validar las credenciales.
            try:
                usuario = authenticate(
                    session,
                    login_dialog.username,
                    login_dialog.password,
                )

            except Exception:
                session.close()
                session = None

                engine.dispose()
                engine = None

                QMessageBox.critical(
                    login_dialog,
                    "Error de autenticación",
                    "No se pudo verificar el usuario.\n\n"
                    "Comprueba que la base de datos "
                    "seleccionada sea válida.",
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
                    "El usuario o la contraseña son "
                    "incorrectos, o la cuenta está inactiva.",
                )

                # Volver a solicitar las credenciales.
                continue

            # 4. Guardar la preferencia del usuario.
            login_dialog.guardar_preferencia_usuario()

            # 5. Credenciales correctas: continuar.
            break

        # 6. Abrir la ventana principal.
        window = MainWindow(
            username=usuario.nombre_completo,
            database_path=database_path,
        )

        window.showMaximized()

        return application.exec()

    except Exception as error:
        QMessageBox.critical(
            None,
            "Error al iniciar PyT-Minas",
            "No se pudo iniciar la aplicación.\n\n"
            f"{error}",
        )
        return 1

    finally:
        if session is not None:
            session.close()

        if engine is not None:
            engine.dispose()


if __name__ == "__main__":
    sys.exit(main())
