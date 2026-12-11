from PySide6.QtCore import Qt, QSettings, Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QDialog,
    QFormLayout,
    QFrame,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
)
from PySide6.QtGui import QPixmap
from pathlib import Path


APP_STYLE = """
QDialog { background: #EEF2F7; }
QFrame#loginCard { background: white; border: 1px solid #D9E1EA; border-radius: 10px; }
QFrame#brandPanel { background: #0C2746; border: 0; border-radius: 7px; }
QLabel { color: #26384D; font-size: 13px; }
QLineEdit { background: #FFFFFF; border: 1px solid #C8D3DF; border-radius: 5px; padding: 9px; min-height: 20px; }
QLineEdit:focus { border: 1px solid #2876B9; }
QPushButton { background: #1E5E98; color: white; border: 0; border-radius: 5px; padding: 10px; font-weight: 600; }
QPushButton:hover { background: #174A78; }
QPushButton#adminButton { background: transparent; color: #1E5E98; border: 1px solid #B8C8D9; }
QPushButton#adminButton:hover { background: #EAF1F8; }
QCheckBox { color: #526477; spacing: 6px; }
"""


class LoginDialog(QDialog):
    admin_requested = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.username = ""
        self.password = ""
        self.settings = QSettings("PyT-Minas", "PyT-Minas")

        self.setWindowTitle("Iniciar sesión - PyT-Minas")
        self.setFixedSize(500, 560)
        self.setWindowFlag(Qt.WindowContextHelpButtonHint, False)
        self._crear_interfaz()
        self._cargar_usuario_recordado()
        self._conectar_eventos()
        self.setStyleSheet(APP_STYLE)

    def _crear_interfaz(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(24, 24, 24, 24)

        card = QFrame()
        card.setObjectName("loginCard")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(26, 24, 26, 24)
        layout.setSpacing(13)

        brand = QFrame()
        brand.setObjectName("brandPanel")
        brand_layout = QVBoxLayout(brand)
        brand_layout.setContentsMargins(10, 12, 10, 12)
        logo = QLabel()
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_path = Path(__file__).resolve().parent / "resources" / "pyt_minas_logo.png"
        if logo_path.exists():
            pixmap = QPixmap(str(logo_path))
            logo.setPixmap(pixmap.scaled(
                410, 135,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            ))
        else:
            logo.setText("PyT-Minas\nSistema de gestión y control")
            logo.setStyleSheet("color: white; font-size: 25px; font-weight: bold;")
        brand_layout.addWidget(logo)
        layout.addWidget(brand)

        title = QLabel("INICIO DE SESIÓN")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 17px; font-weight: 700; color: #173D64;")
        layout.addWidget(title)

        form = QFormLayout()
        form.setSpacing(12)
        self.nombre_usuario = QLineEdit()
        self.nombre_usuario.setPlaceholderText("Nombre de usuario")
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setPlaceholderText("Contraseña")
        form.addRow("Usuario:", self.nombre_usuario)
        form.addRow("Contraseña:", self.password_input)
        layout.addLayout(form)

        self.mostrar_password = QCheckBox("Mostrar contraseña")
        self.recordar_usuario = QCheckBox("Recordar usuario")
        layout.addWidget(self.mostrar_password)
        layout.addWidget(self.recordar_usuario)
        layout.addSpacing(5)

        self.boton_ingresar = QPushButton("INGRESAR")
        self.boton_ingresar.setMinimumHeight(42)
        layout.addWidget(self.boton_ingresar)

        self.boton_administrar = QPushButton("Administrar usuarios")
        self.boton_administrar.setObjectName("adminButton")
        self.boton_administrar.setMinimumHeight(38)
        layout.addWidget(self.boton_administrar)

        outer.addWidget(card)

    def _conectar_eventos(self):
        self.boton_ingresar.clicked.connect(self._aceptar_credenciales)
        self.password_input.returnPressed.connect(self._aceptar_credenciales)
        self.mostrar_password.toggled.connect(self._alternar_visibilidad)
        self.boton_administrar.clicked.connect(self.admin_requested.emit)

    def _cargar_usuario_recordado(self):
        username = self.settings.value("login/username", "", type=str)
        if username:
            self.nombre_usuario.setText(username)
            self.recordar_usuario.setChecked(True)
            self.password_input.setFocus()
        else:
            self.nombre_usuario.setFocus()

    def _alternar_visibilidad(self, mostrar):
        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Normal if mostrar else QLineEdit.EchoMode.Password
        )

    def _aceptar_credenciales(self):
        username = self.nombre_usuario.text().strip()
        password = self.password_input.text()
        if not username or not password:
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.warning(self, "Datos incompletos", "Introduce tu usuario y contraseña.")
            return
        self.username = username
        self.password = password
        self.accept()

    def guardar_preferencia_usuario(self):
        if self.recordar_usuario.isChecked():
            self.settings.setValue("login/username", self.username)
        else:
            self.settings.remove("login/username")
