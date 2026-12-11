"""
Modelo de contratos asociados a incorporaciones de volquetas.
"""

from __future__ import annotations

from datetime import date, datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy import (
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base

if TYPE_CHECKING:
    from modules.volquetas.models.incorporacion import VolquetaIncorporacion


class Contrato(Base):
    __tablename__ = "contratos"

    __table_args__ = (
        CheckConstraint(
            "fecha_vigencia_hasta IS NULL "
            "OR fecha_vigencia_desde IS NULL "
            "OR fecha_vigencia_hasta >= fecha_vigencia_desde",
            name="ck_contrato_fechas_vigencia",
        ),
        Index(
            "ix_contratos_incorporacion_vencimiento",
            "incorporacion_id",
            "fecha_vigencia_hasta",
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    incorporacion_id: Mapped[int] = mapped_column(
        ForeignKey("volqueta_incorporaciones.id"),
        nullable=False,
    )

    fecha_contrato: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    fecha_firma: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    fecha_vigencia_desde: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    fecha_vigencia_hasta: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    observaciones: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    documento_ruta: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    usuario_creacion_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios_referencia.id"),
        nullable=False,
    )

    usuario_modificacion_id: Mapped[int | None] = mapped_column(
        ForeignKey("usuarios_referencia.id"),
        nullable=True,
    )

    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    fecha_modificacion: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    incorporacion: Mapped["VolquetaIncorporacion"] = relationship(
        back_populates="contratos",
    )

    def __repr__(self) -> str:
        return (
            f"Contrato("
            f"id={self.id}, "
            f"incorporacion_id={self.incorporacion_id}, "
            f"fecha_vigencia_hasta={self.fecha_vigencia_hasta})"
        )