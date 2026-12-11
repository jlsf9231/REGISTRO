
import sys

from PySide6.QtWidgets import (
    QApplication,
    QMessageBox,
    QDialog,
)
from PySide6.QtCore import QEventLoop

from app.database_dialog import (
    open_auth_database,
    open_operational_database,
)
from app.login_dialog import LoginDialog
from app.main_window import MainWindow
from app.user_management_dialog import (
    AdminAuthenticationDialog,
    ChangePasswordDialog,
    UserManagementDialog,
)
from modules.usuarios.models.usuario import Usuario
from modules.usuarios.services.authentication_service import authenticate
from modules.usuarios.services.user_reference_service import (
    sync_all_user_references,
)


def _open_admin_from_login(parent, auth_session):
    credentials = AdminAuthenticationDialog(parent)

    if credentials.exec() != QDialog.DialogCode.Accepted:
        return

    administrator = authenticate(
        auth_session,
        credentials.username,
        credentials.password,
    )
    credentials.password = ""

    if administrator is None or not administrator.es_administrador:
        QMessageBox.warning(
            parent,
            "Acceso denegado",
            "Las credenciales no corresponden a una cuenta administradora activa.",
        )
        return

    operational_database = None
    operational_session = None
    operational_engine = None

    try:
        operational_database = open_operational_database()

        if operational_database is None:
            return

        operational_engine, SessionLocal, _ = operational_database
        operational_session = SessionLocal()

        dialog = UserManagementDialog(
            auth_session,
            operational_session,
            administrator,
            parent,
        )
        dialog.exec()

    except Exception as error:
        if operational_session is not None:
            operational_session.rollback()

        QMessageBox.critical(
            parent,
            "Administración de usuarios",
            str(error),
        )

    finally:
        if operational_session is not None:
            operational_session.close()

        if operational_engine is not None:
            operational_engine.dispose()


def _login(auth_session):
    while True:
        login_dialog = LoginDialog()

        login_dialog.admin_requested.connect(
            lambda dialog=login_dialog:
            _open_admin_from_login(dialog, auth_session)
        )

        if login_dialog.exec() != QDialog.DialogCode.Accepted:
            return None

        usuario = authenticate(
            auth_session,
            login_dialog.username,
            login_dialog.password,
        )

        login_dialog.password = ""

        if usuario is None:
            QMessageBox.warning(
                None,
                "Acceso denegado",
                "Usuario o contraseña incorrectos, o cuenta inactiva.",
            )
            continue

        login_dialog.guardar_preferencia_usuario()

        usuario = auth_session.get(Usuario, usuario.id)

        if usuario is None or not usuario.activo:
            QMessageBox.warning(
                None,
                "Acceso denegado",
                "La cuenta ya no está activa.",
            )
            continue

        if usuario.debe_cambiar_password:
            password_dialog = ChangePasswordDialog(
                auth_session,
                usuario.id,
                force=True,
            )

            if password_dialog.exec() != QDialog.DialogCode.Accepted:
                return None

            usuario = auth_session.get(Usuario, usuario.id)

            if usuario is None or not usuario.activo:
                return None

        return usuario


def _run_user_session(application, auth_session, usuario):
    operational_database = None
    operational_engine = None
    operational_session = None
    main_window = None

    try:
        operational_database = open_operational_database()

        if operational_database is None:
            return "exit"

        (
            operational_engine,
            OperationalSessionLocal,
            operational_path,
        ) = operational_database

        operational_session = OperationalSessionLocal()

        sync_all_user_references(
            auth_session,
            operational_session,
        )
        operational_session.commit()

        main_window = MainWindow(
            username=usuario.nombre_completo,
            database_path=operational_path,
            session=operational_session,
            user_id=usuario.id,
            auth_session=auth_session,
            administrator=usuario.es_administrador,
        )

        session_loop = QEventLoop()
        resultado = {"tipo": "logout"}

        def cerrar_por_logout():
            resultado["tipo"] = "logout"
            session_loop.quit()

        def cerrar_ventana():
            resultado["tipo"] = "exit"
            session_loop.quit()

        main_window.logout_requested.connect(cerrar_por_logout)
        main_window.window_closed.connect(cerrar_ventana)

        main_window.showMaximized()

        session_loop.exec()

        return resultado["tipo"]

    except Exception as error:
        if operational_session is not None:
            operational_session.rollback()

        QMessageBox.critical(
            None,
            "Error de PyT-Minas",
            f"No se pudo iniciar la sesión:\n\n{error}",
        )

        return "exit"

    finally:
        if main_window is not None:
            main_window.close()
            main_window.deleteLater()

        if operational_session is not None:
            operational_session.close()

        if operational_engine is not None:
            operational_engine.dispose()


def main():
    application = QApplication(sys.argv)
    application.setApplicationName("PyT-Minas")
    application.setOrganizationName("PyT-Minas")

    # La aplicación permanece activa mientras se cambia de usuario.
    application.setQuitOnLastWindowClosed(False)

    auth_engine = None
    auth_session = None

    try:
        auth_database = open_auth_database()

        if auth_database is None:
            return 0

        auth_engine, AuthSessionLocal, _ = auth_database
        auth_session = AuthSessionLocal()

        while True:
            usuario = _login(auth_session)

            if usuario is None:
                break

            resultado = _run_user_session(
                application,
                auth_session,
                usuario,
            )

            if resultado != "logout":
                break

        return 0

    except Exception as error:
        QMessageBox.critical(
            None,
            "Error de PyT-Minas",
            f"No se pudo iniciar la aplicación:\n\n{error}",
        )
        return 1

    finally:
        if auth_session is not None:
            auth_session.close()

        if auth_engine is not None:
            auth_engine.dispose()


if __name__ == "__main__":
    sys.exit(main())
