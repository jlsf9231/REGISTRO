"""
Configuración de requisitos aplicables a cada empresa.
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
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base

if TYPE_CHECKING:
    from modules.volquetas.models.requisito import Requisito
    from modules.volquetas.models.empresa import Empresa


class RequisitoEmpresa(Base):
    __tablename__ = "requisitos_empresas"

    __table_args__ = (
        UniqueConstraint(
            "requisito_id",
            "empresa_id",
            name="uq_requisito_empresa",
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    requisito_id: Mapped[int] = mapped_column(
        ForeignKey("requisitos.id"),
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

    requisito: Mapped["Requisito"] = relationship(
        back_populates="configuraciones_empresa",
    )

    empresa: Mapped["Empresa"] = relationship(
        back_populates="requisitos_configurados",
    )

    def __repr__(self) -> str:
        return (
            f"RequisitoEmpresa("
            f"requisito_id={self.requisito_id}, "
            f"empresa_id={self.empresa_id}, "
            f"activo={self.activo})"
        )