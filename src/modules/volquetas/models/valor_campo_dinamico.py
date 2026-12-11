"""
Valores de los campos dinÃ¡micos registrados para cada volqueta.
"""

from __future__ import annotations

from datetime import date, datetime, timezone
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base

if TYPE_CHECKING:
    from modules.volquetas.models.incorporacion import VolquetaIncorporacion
    from modules.volquetas.models.campo_dinamico import CampoDinamico


class ValorCampoDinamico(Base):
    __tablename__ = "valores_campos_dinamicos"

    __table_args__ = (
        UniqueConstraint(
            "incorporacion_id",
            "campo_dinamico_id",
            name="uq_valor_campo_incorporacion",
        ),
        CheckConstraint(
            "estado IN ('registrado', 'pendiente', 'no_aplicable')",
            name="ck_valor_campo_estado",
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

    campo_dinamico_id: Mapped[int] = mapped_column(
        ForeignKey("campos_dinamicos.id"),
        nullable=False,
    )

    estado: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="pendiente",
    )

    valor_texto: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    valor_numero: Mapped[Decimal | None] = mapped_column(
        Numeric(15, 4),
        nullable=True,
    )

    valor_fecha: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    valor_booleano: Mapped[bool | None] = mapped_column(
        Boolean,
        nullable=True,
    )

    observacion: Mapped[str | None] = mapped_column(
        Text,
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
        back_populates="valores_campos_dinamicos",
    )

    campo_dinamico: Mapped["CampoDinamico"] = relationship(
        back_populates="valores",
    )

    def __repr__(self) -> str:
        return (
            f"ValorCampoDinamico("
            f"incorporacion_id={self.incorporacion_id}, "
            f"campo_dinamico_id={self.campo_dinamico_id}, "
            f"estado={self.estado!r})"
        )