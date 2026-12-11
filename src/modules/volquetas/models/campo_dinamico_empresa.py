"""
Configuración de campos dinámicos para cada empresa.
"""

from __future__ import annotations

from datetime import date, datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base

if TYPE_CHECKING:
    from modules.volquetas.models.campo_dinamico import CampoDinamico
    from modules.volquetas.models.empresa import Empresa


class CampoDinamicoEmpresa(Base):
    __tablename__ = "campos_dinamicos_empresas"

    __table_args__ = (
        UniqueConstraint(
            "campo_dinamico_id",
            "empresa_id",
            name="uq_campo_dinamico_empresa",
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    campo_dinamico_id: Mapped[int] = mapped_column(
        ForeignKey("campos_dinamicos.id"),
        nullable=False,
    )

    empresa_id: Mapped[int] = mapped_column(
        ForeignKey("empresas.id"),
        nullable=False,
    )

    activo: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )

    obligatorio: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
    )

    fecha_obligatoriedad: Mapped[date | None] = mapped_column(
        Date,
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

    campo_dinamico: Mapped["CampoDinamico"] = relationship(
        back_populates="configuraciones_empresa",
    )

    empresa: Mapped["Empresa"] = relationship(
        back_populates="campos_dinamicos_configurados",
    )

    def __repr__(self) -> str:
        return (
            f"CampoDinamicoEmpresa("
            f"campo_dinamico_id={self.campo_dinamico_id}, "
            f"empresa_id={self.empresa_id}, "
            f"activo={self.activo}, "
            f"obligatorio={self.obligatorio})"
        )