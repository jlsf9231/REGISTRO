"""
Catálogo de campos dinámicos de PyT-Minas.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, CheckConstraint, DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base

if TYPE_CHECKING:
    from modules.volquetas.models.campo_dinamico_empresa import CampoDinamicoEmpresa
    from modules.volquetas.models.valor_campo_dinamico import ValorCampoDinamico


class CampoDinamico(Base):
    __tablename__ = "campos_dinamicos"

    __table_args__ = (
        CheckConstraint(
            "tipo_dato IN ('texto', 'numero', 'fecha', 'booleano')",
            name="ck_campo_dinamico_tipo_dato",
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    codigo: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        unique=True,
    )

    nombre: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    descripcion: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    tipo_dato: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    activo: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )

    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    configuraciones_empresa: Mapped[list["CampoDinamicoEmpresa"]] = relationship(
        back_populates="campo_dinamico",
    )

    valores: Mapped[list["ValorCampoDinamico"]] = relationship(
        back_populates="campo_dinamico",
    )

    def __repr__(self) -> str:
        return (
            f"CampoDinamico("
            f"id={self.id}, "
            f"codigo={self.codigo!r}, "
            f"nombre={self.nombre!r}, "
            f"tipo_dato={self.tipo_dato!r})"
        )