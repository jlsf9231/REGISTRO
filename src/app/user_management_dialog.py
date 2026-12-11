from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QCheckBox,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from modules.usuarios.models.usuario import Usuario
from modules.usuarios.services.authentication_service import authenticate
from modules.usuarios.services.user_management_service import (
    change_own_password,
    create_user,
    list_users,
    reset_user_password,
    set_user_active,
)
from modules.usuarios.services.user_reference_service import sync_all_user_references


APP_STYLE = """
QDialog, QWidget { background: #F3F6FA; color: #24364B; font-size: 13px; }
QLabel#pageTitle { color: #163A63; font-size: 21px; font-weight: 700; }
QLabel#muted { color: #718096; }
QLineEdit { background: white; border: 1px solid #C9D3DF; border-radius: 5px; padding: 8px; }
QPushButton { background: #1D5D96; color: white; border: 0; border-radius: 5px; padding: 8px 14px; }
QPushButton:hover { background: #174A79; }
QPushButton:disabled { background: #AAB7C5; }
QTableWidget { background: white; border: 1px solid #D6DEE8; gridline-color: #E5EAF0; }
QHeaderView::section { background: #E7EDF4; color: #29445F; padding: 8px; border: 0; font-weight: 600; }
QCheckBox { spacing: 7px; }
"""


class PasswordFieldsDialog(QDialog):
    def __init__(self, title="Establecer contraseña", parent=None, require_current=False):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setMinimumWidth(390)
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.current = QLineEdit()
        self.current.setEchoMode(QLineEdit.EchoMode.Password)
        self.current.setPlaceholderText("Contraseña actual")
        if require_current:
            form.addRow("Contraseña actual:", self.current)

        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        self.password.setPlaceholderText("Mínimo 12 caracteres")
        self.confirm = QLineEdit()
        self.confirm.setEchoMode(QLineEdit.EchoMode.Password)
        self.confirm.setPlaceholderText("Repite la contraseña")

        self.show_password = QCheckBox("Mostrar contraseñas")
        self.show_password.toggled.connect(self._toggle_passwords)

        form.addRow("Nueva contraseña:", self.password)
        form.addRow("Confirmar contraseña:", self.confirm)
        layout.addLayout(form)
        layout.addWidget(self.show_password)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self._validate)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

    def _toggle_passwords(self, visible):
        mode = QLineEdit.EchoMode.Normal if visible else QLineEdit.EchoMode.Password
        self.password.setEchoMode(mode)
        self.confirm.setEchoMode(mode)
        self.current.setEchoMode(mode)

    def _validate(self):
        if len(self.password.text()) < 12:
            QMessageBox.warning(self, "Contraseña no válida", "Debe tener al menos 12 caracteres.")
            return
        if self.password.text() != self.confirm.text():
            QMessageBox.warning(self, "No coinciden", "Las contraseñas ingresadas no coinciden.")
            return
        self.accept()


class AdminAuthenticationDialog(QDialog):
    """Autenticación separada para abrir la administración desde el login."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Autenticación administrativa")
        self.setMinimumWidth(380)
        self.username = ""
        self.password = ""

        layout = QVBoxLayout(self)
        title = QLabel("Acceso administrativo")
        title.setObjectName("pageTitle")
        layout.addWidget(title)
        layout.addWidget(QLabel("Ingresa las credenciales de una cuenta administradora."))

        form = QFormLayout()
        self.username_input = QLineEdit()
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.returnPressed.connect(self._accept_values)
        form.addRow("Usuario:", self.username_input)
        form.addRow("Contraseña:", self.password_input)
        layout.addLayout(form)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self._accept_values)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
        self.setStyleSheet(APP_STYLE)

    def _accept_values(self):
        self.username = self.username_input.text().strip()
        self.password = self.password_input.text()
        if not self.username or not self.password:
            QMessageBox.warning(self, "Datos incompletos", "Ingresa usuario y contraseña.")
            return
        self.accept()


class CreateUserDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Crear usuario")
        self.setMinimumWidth(430)
        layout = QVBoxLayout(self)
        title = QLabel("Nuevo usuario")
        title.setObjectName("pageTitle")
        layout.addWidget(title)

        form = QFormLayout()
        self.username = QLineEdit()
        self.full_name = QLineEdit()
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        self.confirm = QLineEdit()
        self.confirm.setEchoMode(QLineEdit.EchoMode.Password)
        self.admin = QCheckBox("Conceder permisos de administrador")
        form.addRow("Nombre de usuario:", self.username)
        form.addRow("Nombre completo:", self.full_name)
        form.addRow("Contraseña inicial:", self.password)
        form.addRow("Confirmar contraseña:", self.confirm)
        layout.addLayout(form)
        layout.addWidget(self.admin)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self._validate)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
        self.setStyleSheet(APP_STYLE)

    def _validate(self):
        if not self.username.text().strip() or not self.full_name.text().strip():
            QMessageBox.warning(self, "Datos incompletos", "Completa usuario y nombre completo.")
            return
        if len(self.password.text()) < 12:
            QMessageBox.warning(self, "Contraseña no válida", "Debe tener al menos 12 caracteres.")
            return
        if self.password.text() != self.confirm.text():
            QMessageBox.warning(self, "No coinciden", "Las contraseñas no coinciden.")
            return
        self.accept()


class ChangePasswordDialog(PasswordFieldsDialog):
    def __init__(self, auth_session, user_id, parent=None, force=False):
        super().__init__(
            "Cambio de contraseña obligatorio" if force else "Cambiar mi contraseña",
            parent,
            require_current=True,
        )
        self.auth_session = auth_session
        self.user_id = user_id
        self.force = force
        if force:
            self.setWindowTitle("Debes cambiar tu contraseña")
            label = QLabel("Por seguridad, cambia tu contraseña antes de continuar.")
            self.layout().insertWidget(1, label)

    def accept(self):
        try:
            change_own_password(
                self.auth_session,
                self.user_id,
                self.current.text(),
                self.password.text(),
            )
            self.auth_session.commit()
        except Exception as error:
            self.auth_session.rollback()
            QMessageBox.warning(self, "No se pudo cambiar", str(error))
            return
        super().accept()


class UserManagementDialog(QDialog):
    def __init__(
        self,
        auth_session,
        operational_session,
        administrator: Usuario,
        parent=None,
    ):
        super().__init__(parent)
        self.auth_session = auth_session
        self.operational_session = operational_session
        self.administrator = administrator
        self.setWindowTitle("Administración de usuarios - PyT-Minas")
        self.resize(850, 520)
        self.setStyleSheet(APP_STYLE)

        layout = QVBoxLayout(self)
        title = QLabel("Administración de usuarios")
        title.setObjectName("pageTitle")
        layout.addWidget(title)
        subtitle = QLabel("Crea cuentas, restablece contraseñas y controla el estado de acceso.")
        subtitle.setObjectName("muted")
        layout.addWidget(subtitle)

        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(
            ["ID", "Usuario", "Nombre completo", "Tipo de cuenta", "Estado"]
        )
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setColumnHidden(0, True)
        layout.addWidget(self.table)

        actions = QHBoxLayout()
        self.create_button = QPushButton("Crear usuario")
        self.reset_button = QPushButton("Restablecer contraseña")
        self.toggle_button = QPushButton("Activar / inactivar")
        self.refresh_button = QPushButton("Actualizar")
        actions.addWidget(self.create_button)
        actions.addWidget(self.reset_button)
        actions.addWidget(self.toggle_button)
        actions.addStretch()
        actions.addWidget(self.refresh_button)
        layout.addLayout(actions)

        self.create_button.clicked.connect(self._create_user)
        self.reset_button.clicked.connect(self._reset_password)
        self.toggle_button.clicked.connect(self._toggle_active)
        self.refresh_button.clicked.connect(self.refresh)
        self.table.itemSelectionChanged.connect(self._update_actions)
        self.refresh()

    def _selected_user(self):
        row = self.table.currentRow()
        if row < 0:
            return None
        return self.auth_session.get(Usuario, int(self.table.item(row, 0).text()))

    def _update_actions(self):
        user = self._selected_user()
        self.reset_button.setEnabled(user is not None)
        self.toggle_button.setEnabled(user is not None)

    def refresh(self):
        users = list_users(self.auth_session)
        self.table.setRowCount(len(users))
        for row, user in enumerate(users):
            values = [
                str(user.id),
                user.nombre_usuario,
                user.nombre_completo,
                "Administrador" if user.es_administrador else "Usuario",
                "Activo" if user.activo else "Inactivo",
            ]
            for col, value in enumerate(values):
                item = QTableWidgetItem(value)
                item.setTextAlignment(
                    Qt.AlignmentFlag.AlignVCenter
                    | (Qt.AlignmentFlag.AlignLeft if col in (1, 2) else Qt.AlignmentFlag.AlignCenter)
                )
                self.table.setItem(row, col, item)
        self.table.resizeColumnsToContents()
        self.table.setColumnHidden(0, True)
        self._update_actions()

    def _save_and_sync(self):
        self.auth_session.flush()
        sync_all_user_references(self.auth_session, self.operational_session)
        self.auth_session.commit()
        self.operational_session.commit()

    def _create_user(self):
        dialog = CreateUserDialog(self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        try:
            create_user(
                self.auth_session,
                self.administrator,
                dialog.username.text(),
                dialog.full_name.text(),
                dialog.password.text(),
                dialog.admin.isChecked(),
            )
            self._save_and_sync()
            self.refresh()
            QMessageBox.information(self, "Usuario creado", "La cuenta se creó correctamente.")
        except Exception as error:
            self.auth_session.rollback()
            self.operational_session.rollback()
            QMessageBox.warning(self, "No se pudo crear", str(error))

    def _reset_password(self):
        user = self._selected_user()
        if user is None:
            return
        dialog = PasswordFieldsDialog(
            f"Restablecer contraseña: {user.nombre_usuario}", self
        )
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        try:
            reset_user_password(
                self.auth_session,
                self.administrator,
                user.id,
                dialog.password.text(),
            )
            self._save_and_sync()
            QMessageBox.information(
                self,
                "Contraseña restablecida",
                "La contraseña fue restablecida. El usuario deberá cambiarla al ingresar.",
            )
        except Exception as error:
            self.auth_session.rollback()
            self.operational_session.rollback()
            QMessageBox.warning(self, "No se pudo restablecer", str(error))

    def _toggle_active(self):
        user = self._selected_user()
        if user is None:
            return
        new_state = not user.activo
        action = "activar" if new_state else "inactivar"
        answer = QMessageBox.question(
            self,
            "Confirmar cambio",
            f"¿Deseas {action} la cuenta de {user.nombre_usuario}?",
        )
        if answer != QMessageBox.StandardButton.Yes:
            return
        try:
            set_user_active(
                self.auth_session,
                self.administrator,
                user.id,
                new_state,
            )
            self._save_and_sync()
            self.refresh()
        except Exception as error:
            self.auth_session.rollback()
            self.operational_session.rollback()
            QMessageBox.warning(self, "No se pudo cambiar el estado", str(error))
