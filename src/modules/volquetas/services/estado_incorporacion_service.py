
"""Servicio de anulación y reincorporación de volquetas."""

from datetime import datetime, timezone

from sqlalchemy.orm import Session

from modules.usuarios.models.usuario_referencia import UsuarioReferencia
from modules.auditoria.models.entrada import EntradaAuditoria

from modules.volquetas.models.incorporacion import VolquetaIncorporacion
from modules.volquetas.models.evento_incorporacion import EventoIncorporacion


class EstadoIncorporacionService:

    @staticmethod
    def anular(
        session: Session,
        *,
        incorporacion_id: int,
        usuario_id: int,
        motivo: str,
    ) -> VolquetaIncorporacion:

        motivo = motivo.strip()

        if not motivo:
            raise ValueError("El motivo de anulación es obligatorio.")

        with (
            session.begin_nested()
            if session.in_transaction()
            else session.begin()
        ):
            incorporacion = session.get(
                VolquetaIncorporacion,
                incorporacion_id,
            )

            if incorporacion is None:
                raise ValueError("La incorporación no existe.")

            usuario = session.get(UsuarioReferencia, usuario_id)

            if usuario is None or not usuario.activo:
                raise ValueError("El usuario no existe o está inactivo.")

            if incorporacion.fecha_anulacion is not None:
                raise ValueError("La incorporación ya está anulada.")

            ahora = datetime.now(timezone.utc)

            incorporacion.fecha_anulacion = ahora
            incorporacion.motivo_anulacion = motivo
            incorporacion.usuario_anulacion_id = usuario_id

            session.add(
                EventoIncorporacion(
                    incorporacion_id=incorporacion_id,
                    tipo_evento="anulacion",
                    motivo=motivo,
                    usuario_id=usuario_id,
                )
            )

            session.add(
                EntradaAuditoria(
                    usuario_id=usuario_id,
                    entidad="volqueta_incorporaciones",
                    registro_id=incorporacion_id,
                    operacion="ANULACION",
                    campo="estado",
                    valor_anterior="activa",
                    valor_nuevo="anulada",
                    motivo=motivo,
                )
            )

            session.flush()

            return incorporacion

    @staticmethod
    def reincorporar(
        session: Session,
        *,
        incorporacion_id: int,
        usuario_id: int,
        motivo: str,
    ) -> VolquetaIncorporacion:

        motivo = motivo.strip()

        if not motivo:
            raise ValueError(
                "El motivo de reincorporación es obligatorio."
            )

        with (
            session.begin_nested()
            if session.in_transaction()
            else session.begin()
        ):
            incorporacion = session.get(
                VolquetaIncorporacion,
                incorporacion_id,
            )

            if incorporacion is None:
                raise ValueError("La incorporación no existe.")

            usuario = session.get(UsuarioReferencia, usuario_id)

            if usuario is None or not usuario.activo:
                raise ValueError("El usuario no existe o está inactivo.")

            if incorporacion.fecha_anulacion is None:
                raise ValueError("La incorporación no está anulada.")

            incorporacion.fecha_anulacion = None
            incorporacion.motivo_anulacion = None
            incorporacion.usuario_anulacion_id = None

            session.add(
                EventoIncorporacion(
                    incorporacion_id=incorporacion_id,
                    tipo_evento="reincorporacion",
                    motivo=motivo,
                    usuario_id=usuario_id,
                )
            )

            session.add(
                EntradaAuditoria(
                    usuario_id=usuario_id,
                    entidad="volqueta_incorporaciones",
                    registro_id=incorporacion_id,
                    operacion="REINCORPORACION",
                    campo="estado",
                    valor_anterior="anulada",
                    valor_nuevo="activa",
                    motivo=motivo,
                )
            )

            session.flush()

            return incorporacion
