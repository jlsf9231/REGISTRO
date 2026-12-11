"""
Historial de eventos de las incorporaciones de volquetas.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy import (
    CheckConstraint,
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


class EventoIncorporacion(Base):
    __tablename__ = "eventos_incorporacion"

    __table_args__ = (
        CheckConstraint(
            "tipo_evento IN ('anulacion', 'reincorporacion')",
            name="ck_evento_incorporacion_tipo",
        ),
        Index(
            "ix_eventos_incorporacion_fecha",
            "incorporacion_id",
            "fecha_hora",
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

    tipo_evento: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    motivo: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    usuario_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios_referencia.id"),
        nullable=False,
    )

    fecha_hora: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    incorporacion: Mapped["VolquetaIncorporacion"] = relationship(
        back_populates="eventos",
    )

    def __repr__(self) -> str:
        return (
            f"EventoIncorporacion("
            f"id={self.id}, "
            f"incorporacion_id={self.incorporacion_id}, "
            f"tipo_evento={self.tipo_evento!r})"
        )