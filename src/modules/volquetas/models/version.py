"""
Modelo de versiones histÃ³ricas de las incorporaciones de volquetas.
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
    from modules.usuarios.models.usuario_referencia import UsuarioReferencia


class VolquetaVersion(Base):
    """
    Conserva los datos historicos versionables de una incorporaciÃ³n.

    Los cambios de empresa, placa, nÃºmero interno o capacidad
    generan una incorporaciÃ³n nueva, no una versiÃ³n.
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

    # AutorizaciÃ³n ANT.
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

    # Inicio de vigencia de esta versiÃ³n.
    vigencia_desde: Mapped[date] = mapped_column(
        Date,
        nullable=False,
        index=True,
    )

    # Momento real de creaciÃ³n.
    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    usuario_creacion_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios_referencia.id"),
        nullable=False,
    )

    # Relaciones.
    incorporacion: Mapped["VolquetaIncorporacion"] = relationship(
        back_populates="versiones",
    )

    usuario_creacion: Mapped["UsuarioReferencia"] = relationship()

    def __repr__(self) -> str:
        return (
            f"VolquetaVersion("
            f"id={self.id}, "
            f"incorporacion_id={self.incorporacion_id}, "
            f"vigencia_desde={self.vigencia_desde})"
        )