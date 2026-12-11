"""
Modelo de empresa de PyT-Minas.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base

if TYPE_CHECKING:
    from modules.volquetas.models.incorporacion import VolquetaIncorporacion
    from modules.volquetas.models.requisito_empresa import RequisitoEmpresa
    from modules.volquetas.models.campo_dinamico_empresa import CampoDinamicoEmpresa


class Empresa(Base):
    __tablename__ = "empresas"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    nombre: Mapped[str] = mapped_column(
        String(150, collation="NOCASE"),
        nullable=False,
        unique=True,
    )

    # Incorporaciones de volquetas asociadas a esta empresa.
    incorporaciones: Mapped[list["VolquetaIncorporacion"]] = relationship(
        back_populates="empresa",
    )

    # Requisitos configurados para esta empresa.
    requisitos_configurados: Mapped[list["RequisitoEmpresa"]] = relationship()

    # Campos dinámicos configurados para esta empresa.
    campos_dinamicos_configurados: Mapped[list["CampoDinamicoEmpresa"]] = relationship()

    def __repr__(self) -> str:
        return f"Empresa(id={self.id}, nombre={self.nombre!r})"