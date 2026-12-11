
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTextEdit,
    QDialog,
    QComboBox,
    QMessageBox,
    QScrollArea,
    QFrame,
    QToolButton,
)

from modules.notas.services.notas_service import NotasService
from modules.usuarios.models.usuario_referencia import UsuarioReferencia


ESTADOS = {
    "Hechas": "hecha",
    "Pendientes": "pendiente",
    "Bloqueadas": "bloqueada",
}

COLORES = {
    "hecha": {
        "fondo": "#E5F4EA",
        "borde": "#279B68",
        "texto": "#176B46",
    },
    "pendiente": {
        "fondo": "#FFF5D9",
        "borde": "#E0A52D",
        "texto": "#8A6415",
    },
    "bloqueada": {
        "fondo": "#FBE9E9",
        "borde": "#D9534F",
        "texto": "#A83232",
    },
}


class NotaDialog(QDialog):
    """Ventana para crear o editar una nota."""

    def __init__(self, parent=None, nota=None):
        super().__init__(parent)

        self.nota = nota
        self.setWindowTitle("Editar nota" if nota else "Nueva nota")
        self.setMinimumSize(420, 280)

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Contenido de la nota"))

        self.contenido = QTextEdit()
        self.contenido.setPlaceholderText(
            "Escribe aquí la tarea, pendiente o bloqueo..."
        )

        if nota:
            self.contenido.setPlainText(nota.contenido)

        layout.addWidget(self.contenido)
        layout.addWidget(QLabel("Estado"))

        self.estado = QComboBox()

        for nombre, valor in ESTADOS.items():
            self.estado.addItem(nombre, valor)

        if nota:
            indice = self.estado.findData(nota.estado)
            if indice >= 0:
                self.estado.setCurrentIndex(indice)

        layout.addWidget(self.estado)

        botones = QHBoxLayout()
        botones.addStretch()

        cancelar = QPushButton("Cancelar")
        guardar = QPushButton("Guardar")

        cancelar.clicked.connect(self.reject)
        guardar.clicked.connect(self._guardar)

        botones.addWidget(cancelar)
        botones.addWidget(guardar)
        layout.addLayout(botones)

    def _guardar(self):
        if not self.contenido.toPlainText().strip():
            QMessageBox.warning(
                self,
                "Nota",
                "Debes escribir el contenido de la nota.",
            )
            return

        self.accept()

    def obtener_datos(self):
        return {
            "contenido": self.contenido.toPlainText().strip(),
            "estado": self.estado.currentData(),
        }


class NotaCard(QFrame):
    """Tarjeta visual de una nota."""

    def __init__(
        self,
        nota,
        nombre_usuario,
        editar_callback,
        eliminar_callback,
        parent=None,
    ):
        super().__init__(parent)

        self.nota = nota
        colores = COLORES[nota.estado]

        self.setStyleSheet(
            f"""
            QFrame {{
                background-color: {colores["fondo"]};
                border: 1px solid #D5DCE5;
                border-left: 4px solid {colores["borde"]};
                border-radius: 7px;
            }}
            QLabel {{
                color: #263445;
                border: none;
                background: transparent;
            }}
            QPushButton {{
                background-color: white;
                border: 1px solid #C5CED8;
                border-radius: 5px;
                padding: 5px 9px;
            }}
            QPushButton:hover {{
                background-color: #EDF2F7;
            }}
            """
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 9, 10, 9)
        layout.setSpacing(7)

        contenido = QLabel(nota.contenido)
        contenido.setWordWrap(True)
        contenido.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )
        layout.addWidget(contenido)

        creador = QLabel(f"Creada por: {nombre_usuario}")
        creador.setStyleSheet(
            "font-size: 10px; color: #536273;"
        )
        layout.addWidget(creador)

        botones = QHBoxLayout()
        botones.addStretch()

        editar = QPushButton("Editar")
        eliminar = QPushButton("Eliminar")

        editar.clicked.connect(
            lambda: editar_callback(self.nota)
        )
        eliminar.clicked.connect(
            lambda: eliminar_callback(self.nota)
        )

        botones.addWidget(editar)
        botones.addWidget(eliminar)
        layout.addLayout(botones)


class SeccionNotas(QFrame):
    """Sección desplegable correspondiente a un estado de notas."""

    def __init__(self, titulo, estado, parent=None):
        super().__init__(parent)

        self.estado = estado
        self.tarjetas = []

        colores = COLORES[estado]

        self.setStyleSheet(
            f"""
            QFrame#seccionNotas {{
                background: white;
                border: 1px solid #D9E1EA;
                border-radius: 7px;
            }}
            """
        )
        self.setObjectName("seccionNotas")

        principal = QVBoxLayout(self)
        principal.setContentsMargins(0, 0, 0, 0)
        principal.setSpacing(0)

        self.boton_titulo = QToolButton()
        self.boton_titulo.setCheckable(True)
        self.boton_titulo.setChecked(True)
        self.boton_titulo.setToolButtonStyle(
            Qt.ToolButtonStyle.ToolButtonTextBesideIcon
        )
        self.boton_titulo.setArrowType(
            Qt.ArrowType.DownArrow
        )
        self.boton_titulo.setText(titulo)
        self.boton_titulo.setStyleSheet(
            f"""
            QToolButton {{
                background: {colores["fondo"]};
                color: {colores["texto"]};
                border: none;
                border-left: 4px solid {colores["borde"]};
                border-radius: 6px;
                padding: 10px;
                font-weight: bold;
                text-align: left;
            }}
            """
        )

        self.boton_titulo.toggled.connect(self._alternar)
        principal.addWidget(self.boton_titulo)

        self.contenido = QWidget()
        self.lista = QVBoxLayout(self.contenido)
        self.lista.setContentsMargins(8, 8, 8, 8)
        self.lista.setSpacing(8)
        self.lista.setAlignment(Qt.AlignmentFlag.AlignTop)

        principal.addWidget(self.contenido)
        self.actualizar_contador(0)

    def _alternar(self, expandido):
        self.contenido.setVisible(expandido)
        self.boton_titulo.setArrowType(
            Qt.ArrowType.DownArrow
            if expandido
            else Qt.ArrowType.RightArrow
        )

    def actualizar_contador(self, cantidad):
        self.boton_titulo.setText(
            f"{self.titulo_base} ({cantidad})"
        )

    @property
    def titulo_base(self):
        return {
            "hecha": "Hechas",
            "pendiente": "Pendientes",
            "bloqueada": "Bloqueadas",
        }[self.estado]

    def limpiar(self):
        while self.lista.count():
            elemento = self.lista.takeAt(0)
            widget = elemento.widget()

            if widget is not None:
                widget.deleteLater()

    def agregar_tarjeta(self, tarjeta):
        self.lista.addWidget(tarjeta)


class PanelNotas(QWidget):
    """Panel compartido de notas de PyT-Minas."""

    def __init__(self, session, usuario_id, parent=None):
        super().__init__(parent)

        self.session = session
        self.usuario_id = usuario_id
        self.secciones = {}

        self.setMinimumWidth(260)

        self._crear_interfaz()
        self.actualizar()

    def _crear_interfaz(self):
        principal = QVBoxLayout(self)
        principal.setContentsMargins(9, 9, 9, 9)
        principal.setSpacing(9)

        encabezado = QHBoxLayout()

        titulo = QLabel("Notas compartidas")
        titulo.setStyleSheet(
            "font-size: 16px; font-weight: bold; color: #173B65;"
        )

        actualizar = QPushButton("↻")
        actualizar.setToolTip("Actualizar notas")
        actualizar.setFixedWidth(34)
        actualizar.clicked.connect(self.actualizar)

        encabezado.addWidget(titulo)
        encabezado.addStretch()
        encabezado.addWidget(actualizar)

        principal.addLayout(encabezado)

        agregar = QPushButton("+ Nueva nota")
        agregar.clicked.connect(self._crear_nota)
        principal.addWidget(agregar)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.Shape.NoFrame)

        self.contenedor = QWidget()
        self.lista = QVBoxLayout(self.contenedor)
        self.lista.setContentsMargins(2, 2, 2, 2)
        self.lista.setSpacing(10)
        self.lista.setAlignment(Qt.AlignmentFlag.AlignTop)

        for estado, titulo in [
            ("hecha", "Hechas"),
            ("pendiente", "Pendientes"),
            ("bloqueada", "Bloqueadas"),
        ]:
            seccion = SeccionNotas(titulo, estado)
            self.secciones[estado] = seccion
            self.lista.addWidget(seccion)

        self.scroll.setWidget(self.contenedor)
        principal.addWidget(self.scroll)

    def actualizar(self):
        for seccion in self.secciones.values():
            seccion.limpiar()

        try:
            notas = NotasService.listar(self.session)

            cantidades = {
                "hecha": 0,
                "pendiente": 0,
                "bloqueada": 0,
            }

            for nota in notas:
                if nota.estado not in self.secciones:
                    continue

                usuario = self.session.get(
                    UsuarioReferencia,
                    nota.usuario_creacion_id,
                )

                nombre = (
                    usuario.nombre_completo
                    if usuario
                    else "Usuario desconocido"
                )

                tarjeta = NotaCard(
                    nota,
                    nombre,
                    self._editar_nota,
                    self._eliminar_nota,
                )

                self.secciones[nota.estado].agregar_tarjeta(tarjeta)
                cantidades[nota.estado] += 1

            for estado, seccion in self.secciones.items():
                seccion.actualizar_contador(cantidades[estado])

                if cantidades[estado] == 0:
                    vacio = QLabel("No hay notas.")
                    vacio.setStyleSheet(
                        "color: #8995A3; font-size: 11px; padding: 5px;"
                    )
                    seccion.agregar_tarjeta(vacio)

        except Exception as error:
            QMessageBox.critical(
                self,
                "Notas compartidas",
                str(error),
            )

    def _crear_nota(self):
        dialogo = NotaDialog(self)

        if dialogo.exec() != QDialog.DialogCode.Accepted:
            return

        try:
            NotasService.crear(
                self.session,
                usuario_id=self.usuario_id,
                **dialogo.obtener_datos(),
            )
            self.session.commit()
            self.actualizar()

        except Exception as error:
            self.session.rollback()
            QMessageBox.critical(self, "Error", str(error))

    def _editar_nota(self, nota):
        dialogo = NotaDialog(self, nota)

        if dialogo.exec() != QDialog.DialogCode.Accepted:
            return

        try:
            NotasService.editar(
                self.session,
                nota_id=nota.id,
                usuario_id=self.usuario_id,
                **dialogo.obtener_datos(),
            )
            self.session.commit()
            self.actualizar()

        except Exception as error:
            self.session.rollback()
            QMessageBox.critical(self, "Error", str(error))

    def _eliminar_nota(self, nota):
        respuesta = QMessageBox.question(
            self,
            "Eliminar nota",
            "¿Estás seguro de eliminar esta nota?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
        )

        if respuesta != QMessageBox.StandardButton.Yes:
            return

        try:
            NotasService.eliminar(
                self.session,
                nota_id=nota.id,
                usuario_id=self.usuario_id,
            )
            self.session.commit()
            self.actualizar()

        except Exception as error:
            self.session.rollback()
            QMessageBox.critical(self, "Error", str(error))
