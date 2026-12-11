
from pathlib import Path

from PySide6.QtCore import Qt, QEvent, QTimer, Signal, QSize
from PySide6.QtGui import QPixmap, QCursor
from PySide6.QtWidgets import (
    QDockWidget,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QTabWidget,
    QVBoxLayout,
    QWidget,
    QToolButton,
    QStyle,
    QMenu,
)

from app.user_management_dialog import ChangePasswordDialog, UserManagementDialog
from modules.notas.ui.panel_notas import PanelNotas


CORPORATE_STYLE = """
QMainWindow { background: #EEF2F6; }
QMenuBar { background: #FFFFFF; color: #26384D; border-bottom: 1px solid #D8E0E9; padding: 4px; }
QMenuBar::item:selected, QMenu::item:selected { background: #E7EFF7; }
QTabWidget::pane { border: 1px solid #D7E0E9; background: white; }
QTabBar::tab { background: #E8EDF3; color: #344A60; padding: 10px 18px; margin-right: 2px; }
QTabBar::tab:selected { background: white; border-top: 3px solid #2471B5; font-weight: 700; }
QPushButton#navButton {
    text-align: left;
    padding: 9px 10px;
    border: 0;
    border-radius: 5px;
    color: #DCE7F2;
    background: transparent;
}
QPushButton#navButton:hover { background: #24496D; }
QToolButton#navigationButton {
    color: #DCE7F2;
    background: transparent;
    border: none;
    border-radius: 5px;
    padding: 8px;
    text-align: left;
}
QToolButton#navigationButton:hover { background: #24496D; }
QDockWidget { color: #FFFFFF; font-weight: 600; }
QDockWidget::title { background: #102D4C; padding: 9px; }
QStatusBar { background: #FFFFFF; color: #64748B; border-top: 1px solid #D8E0E9; }
"""


class TaskBlock(QFrame):
    def __init__(self, title: str, color: str):
        super().__init__()
        self.setStyleSheet(
            f"QFrame {{ border: 1px solid #D9E1EA; border-top: 4px solid {color}; "
            "border-radius: 7px; background: white; }}"
        )
        layout = QVBoxLayout(self)
        heading = QLabel(title)
        heading.setStyleSheet("font-size: 15px; font-weight: 700; color: #26384D;")
        self.notes = QLabel("No hay notas registradas.")
        self.notes.setStyleSheet("color: #718096;")
        layout.addWidget(heading)
        layout.addWidget(self.notes)
        layout.addStretch()



class HomePage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(26, 22, 26, 22)
        layout.setSpacing(16)

        title = QLabel("Inicio")
        title.setStyleSheet(
            "font-size: 25px; font-weight: 700; color: #173D64;"
        )
        layout.addWidget(title)

        subtitle = QLabel(
            "Panel general de gestiÃ³n y control de PyT-Minas"
        )
        subtitle.setStyleSheet(
            "font-size: 13px; color: #718096;"
        )
        layout.addWidget(subtitle)

        # Espacio reservado para futuros indicadores,
        # grÃ¡ficos e informaciÃ³n del sistema.
        layout.addStretch()



class MainWindow(QMainWindow):
    logout_requested = Signal()
    window_closed = Signal()

    def __init__(
        self,
        username: str,
        database_path: str,
        session,
        user_id: int,
        auth_session=None,
        administrator: bool = False,
    ):
        super().__init__()

        self.username = username
        self.database_path = str(Path(database_path).resolve())
        self.session = session
        self.auth_session = auth_session
        self.user_id = user_id
        self.administrator = bool(administrator)

        self._closing_for_logout = False

        self._notes_pinned = False
        self._notes_expanded = False

        self._navigation_pinned = False
        self._navigation_expanded = False
        self._navigation_buttons = []
        self._navigation_headings = []

        self.setWindowTitle("PyT-Minas | Sistema de gestiÃ³n y control")
        self.setMinimumSize(1150, 720)
        self.setStyleSheet(CORPORATE_STYLE)

        self._create_menu()
        self._create_header()
        self._create_central_area()
        self._create_navigation()
        self._create_notes_panel()
        self._create_status_bar()

    def _create_menu(self):
        self.account_menu = QMenu(self)

        change_password = self.account_menu.addAction(
            "Cambiar mi contraseÃ±a"
        )
        change_password.triggered.connect(self.change_own_password)

        self.account_menu.addSeparator()

        logout_action = self.account_menu.addAction("Cerrar sesiÃ³n")
        logout_action.triggered.connect(self.request_logout)

        if self.administrator:
            self.account_menu.addSeparator()
            manage_users = self.account_menu.addAction(
                "Administrar usuarios"
            )
            manage_users.triggered.connect(self.manage_users)


    def _create_header(self):
        header = QFrame()
        header.setStyleSheet("background: #0C2746;")

        layout = QHBoxLayout(header)
        layout.setContentsMargins(18, 8, 20, 8)
        layout.setSpacing(14)

        # BotÃ³n circular de cuenta.
        self.account_button = QToolButton()
        self.account_button.setText("ðŸ‘¤")
        self.account_button.setFixedSize(42, 42)
        self.account_button.setPopupMode(
            QToolButton.ToolButtonPopupMode.InstantPopup
        )
        self.account_button.setMenu(self.account_menu)
        self.account_button.setToolTip("Cuenta")

        self.account_button.setStyleSheet(
            """
            QToolButton {
                background: #2471B5;
                color: white;
                border: none;
                border-radius: 21px;
                font-size: 19px;
            }
            QToolButton:hover {
                background: #3286CA;
            }
            QToolButton::menu-indicator {
                image: none;
            }
            """
        )

        layout.addWidget(self.account_button)

        # Logotipo.
        logo = QLabel()
        logo_path = (
            Path(__file__).resolve().parent
            / "resources"
            / "pyt_minas_logo.png"
        )

        if logo_path.exists():
            pixmap = QPixmap(str(logo_path))
            logo.setPixmap(
                pixmap.scaled(
                    380,
                    92,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )
        else:
            logo.setText("PyT-Minas | Sistema de gestiÃ³n y control")
            logo.setStyleSheet(
                "color: white; font-size: 20px; font-weight: 700;"
            )

        layout.addWidget(logo)
        layout.addStretch()

        # Avatar con iniciales del usuario.
        iniciales = "".join(
            parte[0].upper()
            for parte in self.username.strip().split()
            if parte
        )[:2]

        avatar = QLabel(iniciales or "U")
        avatar.setFixedSize(42, 42)
        avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        avatar.setStyleSheet(
            """
            QLabel {
                background-color: #2471B5;
                color: white;
                border-radius: 21px;
                font-size: 15px;
                font-weight: 700;
            }
            """
        )

        layout.addWidget(avatar)

        user_label = QLabel(self.username)
        user_label.setStyleSheet(
            "color: white; font-weight: 600; font-size: 13px;"
        )
        layout.addWidget(user_label)

        self._header_widget = header


    def _create_central_area(self):
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        layout.addWidget(self._header_widget)

        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self._close_tab)
        layout.addWidget(self.tabs)

        self.setCentralWidget(container)

        self.home_page = HomePage()
        self.tabs.addTab(self.home_page, "Inicio")

    def _create_navigation(self):
        self.navigation = QDockWidget("NAVEGACIÃ“N", self)
        self.navigation.setObjectName("navigationDock")
        self.navigation.setAllowedAreas(
            Qt.DockWidgetArea.LeftDockWidgetArea
            | Qt.DockWidgetArea.RightDockWidgetArea
        )
        self.navigation.setFeatures(
            QDockWidget.DockWidgetFeature.DockWidgetMovable
            | QDockWidget.DockWidgetFeature.DockWidgetFloatable
            | QDockWidget.DockWidgetFeature.DockWidgetClosable
        )

        self.navigation_panel = QWidget()
        self.navigation_panel.setMouseTracking(True)
        self.navigation_panel.setStyleSheet("background: #153654;")

        self.navigation_layout = QVBoxLayout(self.navigation_panel)
        self.navigation_layout.setContentsMargins(7, 12, 7, 12)
        self.navigation_layout.setSpacing(4)

        groups = {
            "GENERAL": [
                ("Inicio", QStyle.StandardPixmap.SP_DirHomeIcon),
            ],
            "BASES DE DATOS": [
                ("Volquetas", QStyle.StandardPixmap.SP_ComputerIcon),
                ("Maquinaria", QStyle.StandardPixmap.SP_DriveHDIcon),
                ("Precios", QStyle.StandardPixmap.SP_FileDialogDetailedView),
            ],
            "OPERACIONES": [
                ("Operaciones", QStyle.StandardPixmap.SP_FileDialogContentsView),
                ("Reportes", QStyle.StandardPixmap.SP_FileDialogInfoView),
            ],
            "ADMINISTRACIÃ“N": [
                ("Empresas", QStyle.StandardPixmap.SP_DirIcon),
                ("Usuarios", QStyle.StandardPixmap.SP_FileDialogListView),
                ("Requisitos", QStyle.StandardPixmap.SP_FileIcon),
                ("ConfiguraciÃ³n", QStyle.StandardPixmap.SP_FileDialogDetailedView),
            ],
        }

        for group, items in groups.items():
            heading = QLabel(group)
            heading.setStyleSheet(
                "color: #91A9C0; font-size: 10px; font-weight: 700; "
                "padding: 13px 8px 5px;"
            )
            self.navigation_layout.addWidget(heading)
            self._navigation_headings.append(heading)

            for name, icon_type in items:
                if name == "Usuarios" and not self.administrator:
                    continue

                button = QToolButton()
                button.setObjectName("navigationButton")
                button.setIcon(self.style().standardIcon(icon_type))
                button.setIconSize(QSize(20, 20))
                button.setToolButtonStyle(
                    Qt.ToolButtonStyle.ToolButtonTextBesideIcon
                )
                button.setText(name)
                button.setToolTip(name)
                button.setMinimumHeight(40)
                button.setSizePolicy(
                    button.sizePolicy().Policy.Expanding,
                    button.sizePolicy().Policy.Fixed,
                )
                button.clicked.connect(
                    lambda checked=False, section=name:
                    self.open_section(section)
                )

                self.navigation_layout.addWidget(button)
                self._navigation_buttons.append(button)

        self.navigation_layout.addStretch()

        self.navigation.setWidget(self.navigation_panel)

        title_bar = QWidget()
        title_bar.setStyleSheet("background: #102D4C;")

        title_layout = QHBoxLayout(title_bar)
        title_layout.setContentsMargins(5, 2, 5, 2)
        title_layout.setSpacing(4)

        self.navigation_title_label = QLabel("NAVEGACIÃ“N")
        self.navigation_title_label.setStyleSheet(
            "color: white; font-weight: 700; padding-left: 5px;"
        )
        title_layout.addWidget(self.navigation_title_label)
        title_layout.addStretch()

        self.navigation_pin_button = QToolButton()
        self.navigation_pin_button.setText("ðŸ“Œ")
        self.navigation_pin_button.setToolTip("Fijar menÃº abierto")
        self.navigation_pin_button.setCheckable(True)
        self.navigation_pin_button.setStyleSheet(
            """
            QToolButton {
                color: white;
                background: transparent;
                border: none;
                padding: 5px;
            }
            QToolButton:hover {
                background: #24496D;
                border-radius: 4px;
            }
            """
        )
        self.navigation_pin_button.toggled.connect(
            self._toggle_navigation_pin
        )
        title_layout.addWidget(self.navigation_pin_button)

        self.navigation.setTitleBarWidget(title_bar)

        self.addDockWidget(
            Qt.DockWidgetArea.LeftDockWidgetArea,
            self.navigation,
        )

        self._install_navigation_hover_filters()

        self.navigation_title_label.hide()
        self.navigation.setMinimumWidth(62)
        self.navigation.setMaximumWidth(62)
        self._set_navigation_button_mode(False)

        self._navigation_expanded = False

    def _set_navigation_button_mode(self, expanded):
        for button in self._navigation_buttons:
            if expanded:
                button.setToolButtonStyle(
                    Qt.ToolButtonStyle.ToolButtonTextBesideIcon
                )
                button.setToolTip(button.text())
                button.setMinimumWidth(0)
            else:
                button.setToolButtonStyle(
                    Qt.ToolButtonStyle.ToolButtonIconOnly
                )
                button.setToolTip(button.text())
                button.setMinimumWidth(42)

        for heading in self._navigation_headings:
            heading.setVisible(expanded)

    def _install_navigation_hover_filters(self):
        self.navigation.installEventFilter(self)
        self.navigation_panel.installEventFilter(self)

        for widget in self.navigation_panel.findChildren(QWidget):
            widget.installEventFilter(self)

        title_bar = self.navigation.titleBarWidget()
        title_bar.installEventFilter(self)

        for widget in title_bar.findChildren(QWidget):
            widget.installEventFilter(self)

    def _create_notes_panel(self):
        self.notes_dock = QDockWidget("NOTAS COMPARTIDAS", self)
        self.notes_dock.setObjectName("notesDock")
        self.notes_dock.setAllowedAreas(
            Qt.DockWidgetArea.RightDockWidgetArea
        )
        self.notes_dock.setFeatures(
            QDockWidget.DockWidgetFeature.DockWidgetMovable
            | QDockWidget.DockWidgetFeature.DockWidgetFloatable
            | QDockWidget.DockWidgetFeature.DockWidgetClosable
        )

        self.notes_dock.setMinimumWidth(0)
        self.notes_dock.setMaximumWidth(430)

        self.notes_panel = PanelNotas(
            session=self.session,
            usuario_id=self.user_id,
        )
        self.notes_panel.setMinimumWidth(0)

        self.notes_dock.setWidget(self.notes_panel)

        title_bar = QWidget()
        title_bar.setStyleSheet("background: #102D4C;")

        title_layout = QHBoxLayout(title_bar)
        title_layout.setContentsMargins(5, 2, 5, 2)
        title_layout.setSpacing(4)

        self.notes_title_label = QLabel("NOTAS COMPARTIDAS")
        self.notes_title_label.setStyleSheet(
            "color: white; font-weight: 700; padding-left: 5px;"
        )
        title_layout.addWidget(self.notes_title_label)
        title_layout.addStretch()

        self.notes_pin_button = QToolButton()
        self.notes_pin_button.setText("ðŸ“Œ")
        self.notes_pin_button.setToolTip("Fijar panel abierto")
        self.notes_pin_button.setCheckable(True)
        self.notes_pin_button.setStyleSheet(
            """
            QToolButton {
                color: white;
                background: transparent;
                border: none;
                padding: 5px;
            }
            QToolButton:hover {
                background: #24496D;
                border-radius: 4px;
            }
            """
        )
        self.notes_pin_button.toggled.connect(self._toggle_notes_pin)
        title_layout.addWidget(self.notes_pin_button)

        self.notes_dock.setTitleBarWidget(title_bar)

        self.addDockWidget(
            Qt.DockWidgetArea.RightDockWidgetArea,
            self.notes_dock,
        )

        self._install_notes_hover_filters()

        self.notes_panel.hide()
        self.notes_dock.setMinimumWidth(44)
        self.notes_dock.setMaximumWidth(44)
        self.notes_dock.resize(44, self.height())
        self._notes_expanded = False

    def _install_notes_hover_filters(self):
        self.notes_dock.installEventFilter(self)
        self.notes_dock.widget().installEventFilter(self)

        for widget in self.notes_dock.widget().findChildren(QWidget):
            widget.installEventFilter(self)

        title_bar = self.notes_dock.titleBarWidget()
        title_bar.installEventFilter(self)

        for widget in title_bar.findChildren(QWidget):
            widget.installEventFilter(self)

    def eventFilter(self, watched, event):
        if hasattr(self, "navigation"):
            if (
                watched is self.navigation
                or self.navigation.isAncestorOf(watched)
            ):
                if event.type() == QEvent.Type.Enter:
                    if not self._navigation_pinned:
                        self._expand_navigation()

                elif event.type() == QEvent.Type.Leave:
                    if not self._navigation_pinned:
                        QTimer.singleShot(
                            180,
                            self._check_navigation_hover,
                        )

        if hasattr(self, "notes_dock"):
            if (
                watched is self.notes_dock
                or self.notes_dock.isAncestorOf(watched)
            ):
                if event.type() == QEvent.Type.Enter:
                    if not self._notes_pinned:
                        self._expand_notes_panel()

                elif event.type() == QEvent.Type.Leave:
                    if not self._notes_pinned:
                        QTimer.singleShot(
                            180,
                            self._check_notes_hover,
                        )

        return super().eventFilter(watched, event)

    def _check_navigation_hover(self):
        if self._navigation_pinned or not self.navigation.isVisible():
            return

        cursor_position = self.navigation.mapFromGlobal(QCursor.pos())

        if not self.navigation.rect().contains(cursor_position):
            self._collapse_navigation()

    def _expand_navigation(self):
        if self._navigation_expanded:
            return

        self._navigation_expanded = True
        self._set_navigation_button_mode(True)

        self.navigation_title_label.show()
        self.navigation.setMinimumWidth(205)
        self.navigation.setMaximumWidth(280)

        self.resizeDocks(
            [self.navigation],
            [245],
            Qt.Orientation.Horizontal,
        )

    def _collapse_navigation(self):
        if self._navigation_pinned or not self._navigation_expanded:
            return

        self._navigation_expanded = False
        self._set_navigation_button_mode(False)

        self.navigation_title_label.hide()
        self.navigation.setMinimumWidth(62)
        self.navigation.setMaximumWidth(62)

        self.resizeDocks(
            [self.navigation],
            [62],
            Qt.Orientation.Horizontal,
        )

    def _toggle_navigation_pin(self, fijado):
        self._navigation_pinned = fijado

        if fijado:
            self.navigation_pin_button.setToolTip(
                "Desfijar menÃº"
            )
            self._expand_navigation()
        else:
            self.navigation_pin_button.setToolTip(
                "Fijar menÃº abierto"
            )
            self._check_navigation_hover()

    def _check_notes_hover(self):
        if self._notes_pinned or not self.notes_dock.isVisible():
            return

        cursor_position = self.notes_dock.mapFromGlobal(
            QCursor.pos()
        )

        if not self.notes_dock.rect().contains(cursor_position):
            self._collapse_notes_panel()

    def _expand_notes_panel(self):
        if self._notes_expanded:
            return

        self._notes_expanded = True
        self.notes_panel.show()

        self.notes_dock.setMinimumWidth(280)
        self.notes_dock.setMaximumWidth(430)

        self.resizeDocks(
            [self.notes_dock],
            [340],
            Qt.Orientation.Horizontal,
        )

        self.notes_title_label.show()

    def _collapse_notes_panel(self):
        if self._notes_pinned or not self._notes_expanded:
            return

        self._notes_expanded = False
        self.notes_panel.hide()

        self.notes_dock.setMinimumWidth(44)
        self.notes_dock.setMaximumWidth(44)

        self.resizeDocks(
            [self.notes_dock],
            [44],
            Qt.Orientation.Horizontal,
        )

        self.notes_title_label.hide()

    def _toggle_notes_pin(self, fijado):
        self._notes_pinned = fijado

        if fijado:
            self.notes_pin_button.setToolTip("Desfijar panel")
            self._expand_notes_panel()
        else:
            self.notes_pin_button.setToolTip("Fijar panel abierto")
            self._check_notes_hover()

    def _create_status_bar(self):
        self.statusBar().showMessage(
            f"Usuario: {self.username}   |   "
            f"Base operativa: {self.database_path}"
        )

    def _close_tab(self, index: int):
        page = self.tabs.widget(index)

        if page is self.home_page:
            return

        self.tabs.removeTab(index)
        page.deleteLater()

    def change_own_password(self):
        if self.auth_session is None:
            QMessageBox.warning(
                self,
                "No disponible",
                "No se pudo abrir la sesiÃ³n de usuarios.",
            )
            return

        dialog = ChangePasswordDialog(
            self.auth_session,
            self.user_id,
            self,
        )
        dialog.exec()

    def manage_users(self):
        if not self.administrator or self.auth_session is None:
            QMessageBox.warning(
                self,
                "Acceso denegado",
                "Se requieren permisos de administrador.",
            )
            return

        from modules.usuarios.models.usuario import Usuario

        administrator = self.auth_session.get(
            Usuario,
            self.user_id,
        )

        if (
            administrator is None
            or not administrator.activo
            or not administrator.es_administrador
        ):
            QMessageBox.warning(
                self,
                "Acceso denegado",
                "La cuenta ya no tiene permisos administrativos.",
            )
            return

        dialog = UserManagementDialog(
            self.auth_session,
            self.session,
            administrator,
            self,
        )
        dialog.exec()

    def open_section(self, name: str):
        if name == "Inicio":
            self.tabs.setCurrentWidget(self.home_page)
            return

        if name == "Usuarios":
            self.manage_users()
            return

        for index in range(self.tabs.count()):
            if self.tabs.tabText(index) == name:
                self.tabs.setCurrentIndex(index)
                return

        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(26, 22, 26, 22)

        title = QLabel(name)
        title.setStyleSheet(
            "font-size: 24px; font-weight: 700; color: #173D64;"
        )

        message = QLabel("MÃ³dulo pendiente de implementaciÃ³n.")
        message.setStyleSheet("color: #718096;")

        layout.addWidget(title)
        layout.addWidget(message)
        layout.addStretch()

        self.tabs.addTab(page, name)
        self.tabs.setCurrentWidget(page)

    def request_logout(self):
        respuesta = QMessageBox.question(
            self,
            "Cerrar sesiÃ³n",
            "Â¿Deseas cerrar la sesiÃ³n actual?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if respuesta == QMessageBox.StandardButton.Yes:
            self._closing_for_logout = True
            self.logout_requested.emit()
            self.close()

    def closeEvent(self, event):
        if not self._closing_for_logout:
            self.window_closed.emit()

        event.accept()
