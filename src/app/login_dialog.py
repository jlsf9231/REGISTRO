
from PySide6.QtCore import Qt, QSettings
from PySide6.QtWidgets import (
    QCheckBox,
    QDialog,
    QFormLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
)


class LoginDialog(QDialog):
    """Ventana de inicio de sesión de PyT-Minas."""

    def __init__(self, parent=None):
        super().__init__(parent)

        self.username = ""
        self.password = ""

        self.settings = QSettings(
            "PyT-Minas",
            "PyT-Minas",
        )

        self.setWindowTitle("Iniciar sesión - PyT-Minas")
        self.setFixedSize(400, 350)
        self.setWindowFlag(
            Qt.WindowContextHelpButtonHint,
            False,
        )

        self._crear_interfaz()
        self._cargar_usuario_recordado()
        self._conectar_eventos()

    def _crear_interfaz(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 25, 30, 25)
        layout.setSpacing(15)

        titulo = QLabel("PyT-Minas")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet(
            "font-size: 27px; font-weight: bold;"
        )

        subtitulo = QLabel("Inicio de sesión")
        subtitulo.setAlignment(Qt.AlignCenter)

        layout.addWidget(titulo)
        layout.addWidget(subtitulo)

        formulario = QFormLayout()
        formulario.setSpacing(12)

        self.nombre_usuario = QLineEdit()
        self.nombre_usuario.setPlaceholderText(
            "Nombre de usuario"
        )

        self.password_input = QLineEdit()
        self.password_input.setEchoMode(
            QLineEdit.Password
        )
        self.password_input.setPlaceholderText(
            "Contraseña"
        )

        formulario.addRow(
            "Usuario:",
            self.nombre_usuario,
        )
        formulario.addRow(
            "Contraseña:",
            self.password_input,
        )

        layout.addLayout(formulario)

        self.mostrar_password = QCheckBox(
            "Mostrar contraseña"
        )

        self.recordar_usuario = QCheckBox(
            "Recordar usuario"
        )

        layout.addWidget(self.mostrar_password)
        layout.addWidget(self.recordar_usuario)

        layout.addStretch()

        self.boton_ingresar = QPushButton("Ingresar")
        self.boton_ingresar.setDefault(True)
        self.boton_ingresar.setMinimumHeight(38)

        layout.addWidget(self.boton_ingresar)

    def _conectar_eventos(self):
        self.boton_ingresar.clicked.connect(
            self._aceptar_credenciales
        )

        self.password_input.returnPressed.connect(
            self._aceptar_credenciales
        )

        self.mostrar_password.toggled.connect(
            self._alternar_visibilidad
        )

    def _cargar_usuario_recordado(self):
        username = self.settings.value(
            "login/username",
            "",
            type=str,
        )

        if username:
            self.nombre_usuario.setText(username)
            self.recordar_usuario.setChecked(True)
            self.password_input.setFocus()
        else:
            self.nombre_usuario.setFocus()

    def _alternar_visibilidad(self, mostrar):
        self.password_input.setEchoMode(
            QLineEdit.Normal
            if mostrar
            else QLineEdit.Password
        )

    def _aceptar_credenciales(self):
        username = self.nombre_usuario.text().strip()
        password = self.password_input.text()

        if not username or not password:
            from PySide6.QtWidgets import QMessageBox

            QMessageBox.warning(
                self,
                "Datos incompletos",
                "Introduce tu usuario y contraseña.",
            )
            return

        self.username = username
        self.password = password

        self.accept()

    def guardar_preferencia_usuario(self):
        """Guardar únicamente el nombre de usuario."""

        if self.recordar_usuario.isChecked():
            self.settings.setValue(
                "login/username",
                self.username,
            )
        else:
            self.settings.remove("login/username")
