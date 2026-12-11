
"""
Repositorio de incorporaciones de volquetas de PyT-Minas.

Centraliza las consultas a la base de datos.
No contiene reglas de negocio ni realiza commits.
"""

from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from modules.volquetas.models.incorporacion import VolquetaIncorporacion


class IncorporacionRepository:

    @staticmethod
    def obtener_por_id(
        session: Session,
        incorporacion_id: int,
    ) -> VolquetaIncorporacion | None:

        return session.get(VolquetaIncorporacion, incorporacion_id)

    @staticmethod
    def obtener_por_identidad(
        session: Session,
        empresa_id: int,
        placa: str,
        numero_interno: int,
        capacidad: Decimal,
    ) -> VolquetaIncorporacion | None:

        consulta = select(VolquetaIncorporacion).where(
            VolquetaIncorporacion.empresa_id == empresa_id,
            VolquetaIncorporacion.placa == placa.strip(),
            VolquetaIncorporacion.numero_interno == numero_interno,
            VolquetaIncorporacion.capacidad == Decimal(str(capacidad)),
        )

        return session.scalar(consulta)

    @staticmethod
    def listar_por_empresa(
        session: Session,
        empresa_id: int,
    ) -> list[VolquetaIncorporacion]:

        consulta = (
            select(VolquetaIncorporacion)
            .where(VolquetaIncorporacion.empresa_id == empresa_id)
            .order_by(VolquetaIncorporacion.placa)
        )

        return list(session.scalars(consulta).all())

    @staticmethod
    def listar_activas(
        session: Session,
        empresa_id: int | None = None,
    ) -> list[VolquetaIncorporacion]:

        consulta = select(VolquetaIncorporacion).where(
            VolquetaIncorporacion.fecha_anulacion.is_(None)
        )

        if empresa_id is not None:
            consulta = consulta.where(
                VolquetaIncorporacion.empresa_id == empresa_id
            )

        consulta = consulta.order_by(VolquetaIncorporacion.placa)

        return list(session.scalars(consulta).all())

    @staticmethod
    def listar_anuladas(
        session: Session,
        empresa_id: int | None = None,
    ) -> list[VolquetaIncorporacion]:

        consulta = select(VolquetaIncorporacion).where(
            VolquetaIncorporacion.fecha_anulacion.is_not(None)
        )

        if empresa_id is not None:
            consulta = consulta.where(
                VolquetaIncorporacion.empresa_id == empresa_id
            )

        consulta = consulta.order_by(
            VolquetaIncorporacion.fecha_anulacion.desc()
        )

        return list(session.scalars(consulta).all())
