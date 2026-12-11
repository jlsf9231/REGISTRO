"""
Modelo de incorporaciÃ³n de volquetas de PyT-Minas.
"""

from __future__ import annotations

from datetime import date, datetime, timezone
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import (
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    String,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base

if TYPE_CHECKING:
    from modules.volquetas.models.empresa import Empresa
    from modules.volquetas.models.version import VolquetaVersion
    from modules.volquetas.models.valor_campo_dinamico import ValorCampoDinamico
    from modules.volquetas.models.contrato import Contrato
    from modules.volquetas.models.certificado import Certificado
    from modules.volquetas.models.evento_incorporacion import EventoIncorporacion


class VolquetaIncorporacion(Base):
    __tablename__ = "volqueta_incorporaciones"

    __table_args__ = (
        UniqueConstraint(
            "empresa_id",
            "placa",
            "numero_interno",
            "capacidad",
            name="uq_volqueta_identidad",
        ),
        CheckConstraint(
            "capacidad > 0",
            name="ck_volqueta_capacidad_positiva",
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    empresa_id: Mapped[int] = mapped_column(
        ForeignKey("empresas.id"),
        nullable=False,
        index=True,
    )

    placa: Mapped[str] = mapped_column(
        String(20, collation="NOCASE"),
        nullable=False,
    )

    numero_interno: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    capacidad: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    fecha_alta: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    fecha_importacion: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    fecha_anulacion: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    motivo_anulacion: Mapped[str | None] = mapped_column(
        String(1000),
        nullable=True,
    )

    usuario_anulacion_id: Mapped[int | None] = mapped_column(
        ForeignKey("usuarios_referencia.id"),
        nullable=True,
    )

    # Relaciones principales.
    empresa: Mapped["Empresa"] = relationship(
        back_populates="incorporaciones",
    )

    versiones: Mapped[list["VolquetaVersion"]] = relationship(
        back_populates="incorporacion",
    )

    valores_campos_dinamicos: Mapped[list["ValorCampoDinamico"]] = relationship(
        back_populates="incorporacion",
    )

    contratos: Mapped[list["Contrato"]] = relationship(
        back_populates="incorporacion",
    )

    certificados: Mapped[list["Certificado"]] = relationship(
        back_populates="incorporacion",
    )

    eventos: Mapped[list["EventoIncorporacion"]] = relationship(
        back_populates="incorporacion",
        order_by="EventoIncorporacion.fecha_hora",
    )

    def __repr__(self) -> str:
        return (
            f"VolquetaIncorporacion("
            f"id={self.id}, "
            f"placa={self.placa!r}, "
            f"numero_interno={self.numero_interno})"
        )