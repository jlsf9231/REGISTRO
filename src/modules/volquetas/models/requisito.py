"""
Catálogo de requisitos de PyT-Minas.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base

if TYPE_CHECKING:
    from modules.volquetas.models.requisito_empresa import RequisitoEmpresa


class Requisito(Base):
    __tablename__ = "requisitos"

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

    configuraciones_empresa: Mapped[list["RequisitoEmpresa"]] = relationship(
        back_populates="requisito",
    )

    def __repr__(self) -> str:
        return (
            f"Requisito("
            f"id={self.id}, "
            f"codigo={self.codigo!r}, "
            f"nombre={self.nombre!r})"
        )