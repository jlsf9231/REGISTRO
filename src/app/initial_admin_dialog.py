
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QCheckBox,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QVBoxLayout,
)

from modules.usuarios.services.authentication_service import (
    create_initial_admin,
)


class InitialAdminDialog(QDialog):
    """Ventana para crear el primer administrador de PyT-Minas."""

    def __init__(self, session, parent=None):
        super().__init__(parent)

        self.session = session
        self.usuario_creado = None

        self.setWindowTitle("Configuración inicial - PyT-Minas")
        self.setFixedSize(440, 390)
        self.setWindowFlag(Qt.WindowContextHelpButtonHint, False)

        self._crear_interfaz()
        self._conectar_eventos()

    def _crear_interfaz(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 25, 30, 25)
        layout.setSpacing(15)

        titulo = QLabel("Crear administrador")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet(
            "font-size: 22px; font-weight: bold;"
        )

        descripcion = QLabel(
            "Esta base de datos todavía no tiene usuarios.\n"
            "Crea la cuenta del administrador inicial para "
            "comenzar a utilizar PyT-Minas."
        )
        descripcion.setWordWrap(True)
        descripcion.setAlignment(Qt.AlignCenter)

        layout.addWidget(titulo)
        layout.addWidget(descripcion)

        formulario = QFormLayout()
        formulario.setSpacing(12)

        self.nombre_usuario = QLineEdit()
        self.nombre_usuario.setPlaceholderText("Ej. administrador")

        self.nombre_completo = QLineEdit()
        self.nombre_completo.setPlaceholderText(
            "Nombre y apellidos"
        )

        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.Password)
        self.password.setPlaceholderText(
            "Mínimo 12 caracteres"
        )

        self.confirmar_password = QLineEdit()
        self.confirmar_password.setEchoMode(QLineEdit.Password)
        self.confirmar_password.setPlaceholderText(
            "Repite la contraseña"
        )

        formulario.addRow("Nombre de usuario:", self.nombre_usuario)
        formulario.addRow("Nombre completo:", self.nombre_completo)
        formulario.addRow("Contraseña:", self.password)
        formulario.addRow(
            "Confirmar contraseña:",
            self.confirmar_password,
        )

        layout.addLayout(formulario)

        self.mostrar_password = QCheckBox("Mostrar contraseñas")
        layout.addWidget(self.mostrar_password)

        layout.addStretch()

        self.botones = QDialogButtonBox(
            QDialogButtonBox.Ok | QDialogButtonBox.Cancel
        )
        self.botones.button(
            QDialogButtonBox.Ok
        ).setText("Crear administrador")
        self.botones.button(
            QDialogButtonBox.Cancel
        ).setText("Cancelar")

        layout.addWidget(self.botones)

    def _conectar_eventos(self):
        self.botones.accepted.connect(self._crear_administrador)
        self.botones.rejected.connect(self.reject)
        self.mostrar_password.toggled.connect(
            self._alternar_visibilidad
        )

        self.confirmar_password.returnPressed.connect(
            self._crear_administrador
        )

    def _alternar_visibilidad(self, mostrar):
        modo = (
            QLineEdit.Normal
            if mostrar
            else QLineEdit.Password
        )

        self.password.setEchoMode(modo)
        self.confirmar_password.setEchoMode(modo)

    def _crear_administrador(self):
        username = self.nombre_usuario.text().strip()
        full_name = self.nombre_completo.text().strip()
        password = self.password.text()
        confirmation = self.confirmar_password.text()

        if not username or not full_name or not password:
            QMessageBox.warning(
                self,
                "Datos incompletos",
                "Completa todos los campos.",
            )
            return

        if password != confirmation:
            QMessageBox.warning(
                self,
                "Contraseñas diferentes",
                "Las contraseñas no coinciden.",
            )
            self.confirmar_password.clear()
            self.confirmar_password.setFocus()
            return

        try:
            self.usuario_creado = create_initial_admin(
                session=self.session,
                username=username,
                full_name=full_name,
                password=password,
            )

            self.session.commit()

        except ValueError as error:
            self.session.rollback()
            QMessageBox.warning(
                self,
                "No se pudo crear el administrador",
                str(error),
            )
            return

        except Exception:
            self.session.rollback()
            QMessageBox.critical(
                self,
                "Error",
                "Ocurrió un error al crear el administrador. "
                "No se guardaron los cambios.",
            )
            return

        QMessageBox.information(
            self,
            "Configuración completada",
            "El administrador inicial se creó correctamente.",
        )

        self.accept()
