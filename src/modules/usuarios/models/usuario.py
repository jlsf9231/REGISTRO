from datetime import datetime, timezone

from sqlalchemy import Boolean, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column

from database.base import Base


class Usuario(Base):
    """
    Usuario del sistema REGISTRO.

    Cada operación queda asociada al usuario que la realizó.
    Las contraseñas se almacenan mediante hashes,
    nunca como texto plano.
    """

    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    nombre_usuario: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        unique=True,
    )

    nombre_completo: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    es_administrador: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
    )

    activo: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )

    debe_cambiar_password: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
    )

    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )