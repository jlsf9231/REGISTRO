
"""Ventana para crear el administrador inicial de PyT-Minas."""

from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QFormLayout,
    QLineEdit,
    QPushButton,
    QMessageBox,
    QLabel,
)

from modules.usuarios.services.authentication_service import (
    create_initial_admin,
)


class InitialAdminDialog(QDialog):
    """Permite registrar el primer administrador del sistema."""

    def __init__(self, session, parent=None):
        super().__init__(parent)

        self.session = session

        self.setWindowTitle("Crear administrador inicial")
        self.setMinimumWidth(420)

        layout = QVBoxLayout(self)

        title = QLabel("Configuración del administrador")
        layout.addWidget(title)

        form = QFormLayout()

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Nombre de usuario")

        self.full_name_input = QLineEdit()
        self.full_name_input.setPlaceholderText("Nombre completo")

        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setPlaceholderText("Mínimo 12 caracteres")

        self.confirm_password_input = QLineEdit()
        self.confirm_password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )
        self.confirm_password_input.setPlaceholderText(
            "Confirma la contraseña"
        )

        form.addRow("Usuario:", self.username_input)
        form.addRow("Nombre completo:", self.full_name_input)
        form.addRow("Contraseña:", self.password_input)
        form.addRow("Confirmar contraseña:", self.confirm_password_input)

        layout.addLayout(form)

        self.create_button = QPushButton("Crear administrador")
        self.create_button.clicked.connect(self._crear_administrador)
        layout.addWidget(self.create_button)

        self.cancel_button = QPushButton("Cancelar")
        self.cancel_button.clicked.connect(self.reject)
        layout.addWidget(self.cancel_button)

        self.username_input.setFocus()

    def _crear_administrador(self):
        username = self.username_input.text().strip()
        full_name = self.full_name_input.text().strip()
        password = self.password_input.text()
        confirm_password = self.confirm_password_input.text()

        if not username or not full_name or not password:
            QMessageBox.warning(
                self,
                "Datos incompletos",
                "Completa todos los campos.",
            )
            return

        if password != confirm_password:
            QMessageBox.warning(
                self,
                "Contraseñas diferentes",
                "Las contraseñas no coinciden.",
            )
            return

        try:
            create_initial_admin(
                session=self.session,
                username=username,
                full_name=full_name,
                password=password,
            )

            self.session.commit()

            QMessageBox.information(
                self,
                "Administrador creado",
                "El administrador inicial se creó correctamente.",
            )

            self.accept()

        except Exception as error:
            self.session.rollback()

            QMessageBox.critical(
                self,
                "Error",
                str(error),
            )
