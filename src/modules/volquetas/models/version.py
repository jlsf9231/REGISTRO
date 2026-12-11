"""
Modelo de versiones históricas de las incorporaciones de volquetas.
"""

from __future__ import annotations

from datetime import date, datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    String,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base

if TYPE_CHECKING:
    from modules.volquetas.models.incorporacion import VolquetaIncorporacion
    from modules.usuarios.models.usuario import Usuario


class VolquetaVersion(Base):
    """
    Conserva los datos históricos versionables de una incorporación.

    Los cambios de empresa, placa, número interno o capacidad
    generan una incorporación nueva, no una versión.
    """

    __tablename__ = "volqueta_versiones"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    incorporacion_id: Mapped[int] = mapped_column(
        ForeignKey("volqueta_incorporaciones.id"),
        nullable=False,
        index=True,
    )

    # Propietario.
    nombre_propietario: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True,
    )

    ruc_propietario: Mapped[str | None] = mapped_column(
        String(13),
        nullable=True,
    )

    # Empresa de transporte.
    nombre_empresa_transportista: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True,
    )

    ruc_empresa_transportista: Mapped[str | None] = mapped_column(
        String(13),
        nullable=True,
    )

    # Autorización ANT.
    autorizacion_ant: Mapped[bool | None] = mapped_column(
        Boolean,
        nullable=True,
    )

    resolucion_ant: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True,
    )

    fecha_emision_ant: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    fecha_vencimiento_ant: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    ambito_geografico: Mapped[str | None] = mapped_column(
        String(250),
        nullable=True,
    )

    certificado_operacion: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True,
    )

    # Inicio de vigencia de esta versión.
    vigencia_desde: Mapped[date] = mapped_column(
        Date,
        nullable=False,
        index=True,
    )

    # Momento real de creación.
    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    usuario_creacion_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.id"),
        nullable=False,
    )

    # Relaciones.
    incorporacion: Mapped["VolquetaIncorporacion"] = relationship(
        back_populates="versiones",
    )

    usuario_creacion: Mapped["Usuario"] = relationship()

    def __repr__(self) -> str:
        return (
            f"VolquetaVersion("
            f"id={self.id}, "
            f"incorporacion_id={self.incorporacion_id}, "
            f"vigencia_desde={self.vigencia_desde})"
        )