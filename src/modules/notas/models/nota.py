from datetime import datetime, timezone

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column

from database.base import OperationalBase


class Nota(OperationalBase):
    """Nota compartida entre todos los usuarios de PyT-Minas."""

    __tablename__ = "notas_compartidas"

    __table_args__ = (
        CheckConstraint(
            "estado IN ('hecha', 'pendiente', 'bloqueada')",
            name="ck_nota_estado",
        ),
        Index("ix_notas_estado_fecha", "estado", "fecha_creacion"),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    contenido: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    estado: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="pendiente",
    )

    usuario_creacion_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios_referencia.id"),
        nullable=False,
        index=True,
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