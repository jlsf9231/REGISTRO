from datetime import datetime, timezone

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from database.base import Base


class EntradaAuditoria(Base):
    """
    Registro permanente de las operaciones realizadas en REGISTRO.

    Las entradas no deben modificarse ni eliminarse.
    Las correcciones se registran mediante nuevas entradas.
    """

    __tablename__ = "auditoria"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    usuario_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios_referencia.id"),
        nullable=False,
        index=True,
    )

    entidad: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    registro_id: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    operacion: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
    )

    campo: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    valor_anterior: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    valor_nuevo: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    motivo: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    fecha_hora: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        index=True,
    )