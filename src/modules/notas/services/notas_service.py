from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from modules.notas.models.nota import Nota
from modules.usuarios.models.usuario_referencia import UsuarioReferencia
from modules.auditoria.models.entrada import EntradaAuditoria


ESTADOS_VALIDOS = {"hecha", "pendiente", "bloqueada"}


class NotasService:

    @staticmethod
    def _validar_usuario(session, usuario_id):
        usuario = session.get(UsuarioReferencia, usuario_id)

        if usuario is None or not usuario.activo:
            raise ValueError("El usuario no existe o está inactivo.")

        return usuario

    @staticmethod
    def listar(session: Session, estado=None):
        consulta = (
            select(Nota)
            .order_by(Nota.fecha_creacion.desc())
        )

        if estado is not None:
            if estado not in ESTADOS_VALIDOS:
                raise ValueError("Estado de nota inválido.")

            consulta = consulta.where(Nota.estado == estado)

        return list(session.scalars(consulta).all())

    @staticmethod
    def crear(
        session: Session,
        *,
        usuario_id: int,
        contenido: str,
        estado: str = "pendiente",
    ) -> Nota:

        contenido = contenido.strip()

        if not contenido:
            raise ValueError("El contenido de la nota es obligatorio.")

        if estado not in ESTADOS_VALIDOS:
            raise ValueError("Estado de nota inválido.")

        with (
            session.begin_nested()
            if session.in_transaction()
            else session.begin()
        ):
            NotasService._validar_usuario(session, usuario_id)

            ahora = datetime.now(timezone.utc)

            nota = Nota(
                contenido=contenido,
                estado=estado,
                usuario_creacion_id=usuario_id,
                fecha_creacion=ahora,
                fecha_modificacion=ahora,
            )

            session.add(nota)
            session.flush()

            session.add(
                EntradaAuditoria(
                    usuario_id=usuario_id,
                    entidad="notas_compartidas",
                    registro_id=nota.id,
                    operacion="CREACION",
                    campo="contenido",
                    valor_nuevo=contenido,
                )
            )

            return nota

    @staticmethod
    def editar(
        session: Session,
        *,
        nota_id: int,
        usuario_id: int,
        contenido: str,
        estado: str,
    ) -> Nota:

        contenido = contenido.strip()

        if not contenido:
            raise ValueError("El contenido de la nota es obligatorio.")

        if estado not in ESTADOS_VALIDOS:
            raise ValueError("Estado de nota inválido.")

        with (
            session.begin_nested()
            if session.in_transaction()
            else session.begin()
        ):
            NotasService._validar_usuario(session, usuario_id)

            nota = session.get(Nota, nota_id)

            if nota is None:
                raise ValueError("La nota no existe.")

            anterior_contenido = nota.contenido
            anterior_estado = nota.estado

            nota.contenido = contenido
            nota.estado = estado
            nota.usuario_modificacion_id = usuario_id
            nota.fecha_modificacion = datetime.now(timezone.utc)

            session.add(
                EntradaAuditoria(
                    usuario_id=usuario_id,
                    entidad="notas_compartidas",
                    registro_id=nota.id,
                    operacion="EDICION",
                    campo="contenido",
                    valor_anterior=anterior_contenido,
                    valor_nuevo=contenido,
                )
            )

            if anterior_estado != estado:
                session.add(
                    EntradaAuditoria(
                        usuario_id=usuario_id,
                        entidad="notas_compartidas",
                        registro_id=nota.id,
                        operacion="CAMBIO_ESTADO",
                        campo="estado",
                        valor_anterior=anterior_estado,
                        valor_nuevo=estado,
                    )
                )

            session.flush()

            return nota

    @staticmethod
    def eliminar(
        session: Session,
        *,
        nota_id: int,
        usuario_id: int,
    ) -> None:

        with (
            session.begin_nested()
            if session.in_transaction()
            else session.begin()
        ):
            NotasService._validar_usuario(session, usuario_id)

            nota = session.get(Nota, nota_id)

            if nota is None:
                raise ValueError("La nota no existe.")

            session.add(
                EntradaAuditoria(
                    usuario_id=usuario_id,
                    entidad="notas_compartidas",
                    registro_id=nota.id,
                    operacion="ELIMINACION",
                    campo="contenido",
                    valor_anterior=nota.contenido,
                    valor_nuevo=None,
                    motivo="Nota eliminada desde el panel compartido.",
                )
            )

            session.delete(nota)
            session.flush()