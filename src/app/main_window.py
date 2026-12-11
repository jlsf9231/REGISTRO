
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDockWidget,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)


class TaskBlock(QFrame):
    """Bloque visual de tareas compartidas."""

    def __init__(self, title: str, color: str):
        super().__init__()

        self.setFrameShape(QFrame.Shape.StyledPanel)
        self.setStyleSheet(
            f"""
            QFrame {{
                border: 1px solid #D9DEE7;
                border-top: 4px solid {color};
                border-radius: 6px;
                background-color: white;
            }}
            """
        )

        layout = QVBoxLayout(self)

        heading = QLabel(title)
        heading.setStyleSheet(
            "font-size: 15px; font-weight: bold; color: #263445;"
        )

        self.notes = QLabel("No hay notas registradas.")
        self.notes.setStyleSheet("color: #778292;")

        layout.addWidget(heading)
        layout.addWidget(self.notes)
        layout.addStretch()


class HomePage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 20)
        layout.setSpacing(18)

        title = QLabel("Inicio")
        title.setStyleSheet(
            "font-size: 25px; font-weight: bold; color: #23364D;"
        )
        layout.addWidget(title)

        subtitle = QLabel(
            "Panel general de gestión y control de PyT-Minas"
        )
        subtitle.setStyleSheet("color: #718096; font-size: 13px;")
        layout.addWidget(subtitle)

        indicators = QHBoxLayout()
        indicators.setSpacing(12)

        for name in ("Volquetas", "Maquinaria", "Alertas"):
            card = QFrame()
            card.setStyleSheet(
                """
                QFrame {
                    background: white;
                    border: 1px solid #DDE3EB;
                    border-radius: 7px;
                }
                """
            )

            card_layout = QVBoxLayout(card)

            number = QLabel("—")
            number.setStyleSheet(
                "font-size: 25px; font-weight: bold; color: #2876B9;"
            )

            label = QLabel(name)
            label.setStyleSheet("color: #64748B;")

            card_layout.addWidget(number)
            card_layout.addWidget(label)
            indicators.addWidget(card)

        layout.addLayout(indicators)

        tasks_title = QLabel("Tareas compartidas")
        tasks_title.setStyleSheet(
            "font-size: 18px; font-weight: bold; color: #263445;"
        )
        layout.addWidget(tasks_title)

        tasks = QHBoxLayout()
        tasks.setSpacing(12)

        tasks.addWidget(TaskBlock("Hechas", "#269B65"))
        tasks.addWidget(TaskBlock("Pendientes", "#E3AA32"))
        tasks.addWidget(TaskBlock("Bloqueadas", "#D9534F"))

        layout.addLayout(tasks)
        layout.addStretch()


class MainWindow(QMainWindow):

    def __init__(
        self,
        username: str,
        database_path: str,
        session,
        user_id: int,
    ):
        super().__init__()

        self.username = username
        self.database_path = str(Path(database_path).resolve())
        self.session = session
        self.user_id = user_id

        self.setWindowTitle("PyT-Minas")
        self.setMinimumSize(1100, 700)

        self.setStyleSheet(
            """
            QMainWindow {
                background-color: #F3F5F8;
            }

            QTabWidget::pane {
                border: 1px solid #DCE2EA;
                background: white;
            }

            QTabBar::tab {
                background: #E8EDF3;
                color: #34445A;
                padding: 9px 18px;
                margin-right: 2px;
            }

            QTabBar::tab:selected {
                background: white;
                border-top: 3px solid #2876B9;
                font-weight: bold;
            }

            QPushButton {
                text-align: left;
                padding: 10px;
                border: none;
                border-radius: 4px;
                color: #34445A;
                background: transparent;
            }

            QPushButton:hover {
                background: #E5EDF6;
            }
            """
        )

        self._create_central_area()
        self._create_navigation()
        self._create_view_menu()
        self._create_status_bar()

    def _create_central_area(self):
        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self._close_tab)

        self.setCentralWidget(self.tabs)

        self.home_page = HomePage()
        self.tabs.addTab(self.home_page, "Inicio")

    def _create_navigation(self):
        self.navigation = QDockWidget("Navegación", self)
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

        self.navigation.setMinimumWidth(180)
        self.navigation.setMaximumWidth(420)

        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(10, 12, 10, 12)

        logo = QLabel("PyT-Minas")
        logo.setStyleSheet(
            "font-size: 20px; font-weight: bold; color: #2876B9;"
        )
        layout.addWidget(logo)

        layout.addSpacing(15)

        sections = {
            "GENERAL": ["Inicio"],
            "BASES DE DATOS": [
                "Volquetas",
                "Maquinaria",
                "Precios",
            ],
            "OPERACIONES": [
                "Operaciones",
                "Reportes",
            ],
            "ADMINISTRACIÓN": [
                "Empresas",
                "Usuarios",
                "Requisitos",
                "Configuración",
            ],
        }

        for section, items in sections.items():
            heading = QLabel(section)
            heading.setStyleSheet(
                """
                color: #8793A3;
                font-size: 10px;
                font-weight: bold;
                padding-top: 12px;
                """
            )
            layout.addWidget(heading)

            for item in items:
                button = QPushButton(item)
                button.clicked.connect(
                    lambda checked=False, name=item:
                    self.open_section(name)
                )
                layout.addWidget(button)

        layout.addStretch()

        self.navigation.setWidget(panel)

        self.addDockWidget(
            Qt.DockWidgetArea.LeftDockWidgetArea,
            self.navigation,
        )

        self.resizeDocks(
            [self.navigation],
            [260],
            Qt.Orientation.Horizontal,
        )

    def _create_view_menu(self):
        view_menu = self.menuBar().addMenu("Ver")

        self.navigation_action = (
            self.navigation.toggleViewAction()
        )
        self.navigation_action.setText(
            "Mostrar/ocultar navegación"
        )

        view_menu.addAction(self.navigation_action)

    def _create_status_bar(self):
        self.statusBar().showMessage(
            f"Usuario: {self.username}  |  "
            f"Base de datos: {self.database_path}"
        )

    def _close_tab(self, index: int):
        page = self.tabs.widget(index)

        if page is self.home_page:
            return

        self.tabs.removeTab(index)
        page.deleteLater()

    def open_section(self, name: str):
        if name == "Inicio":
            self.tabs.setCurrentWidget(self.home_page)
            return

        for index in range(self.tabs.count()):
            if self.tabs.tabText(index) == name:
                self.tabs.setCurrentIndex(index)
                return

        page = QWidget()
        layout = QVBoxLayout(page)

        title = QLabel(name)
        title.setStyleSheet(
            "font-size: 24px; font-weight: bold; color: #23364D;"
        )

        message = QLabel(
            "Módulo pendiente de implementación."
        )
        message.setStyleSheet("color: #718096;")

        layout.addWidget(title)
        layout.addWidget(message)
        layout.addStretch()

        self.tabs.addTab(page, name)
        self.tabs.setCurrentWidget(page)
