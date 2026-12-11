
"""Servicio de consultas de incorporaciones de PyT-Minas."""

from sqlalchemy.orm import Session

from modules.volquetas.models.incorporacion import VolquetaIncorporacion
from modules.volquetas.repositories.incorporacion_repository import (
    IncorporacionRepository,
)


class ConsultaIncorporacionesService:

    @staticmethod
    def obtener(
        session: Session,
        incorporacion_id: int,
    ) -> VolquetaIncorporacion | None:

        return IncorporacionRepository.obtener_por_id(
            session,
            incorporacion_id,
        )

    @staticmethod
    def listar_activas(
        session: Session,
        empresa_id: int | None = None,
    ) -> list[VolquetaIncorporacion]:

        return IncorporacionRepository.listar_activas(
            session,
            empresa_id,
        )

    @staticmethod
    def listar_anuladas(
        session: Session,
        empresa_id: int | None = None,
    ) -> list[VolquetaIncorporacion]:

        return IncorporacionRepository.listar_anuladas(
            session,
            empresa_id,
        )

    @staticmethod
    def listar_por_empresa(
        session: Session,
        empresa_id: int,
    ) -> list[VolquetaIncorporacion]:

        return IncorporacionRepository.listar_por_empresa(
            session,
            empresa_id,
        )
