
from sqlalchemy import Boolean, String
from sqlalchemy.orm import Mapped, mapped_column

from database.base import OperationalBase


class UsuarioReferencia(OperationalBase):
    """
    Réplica identificativa del usuario en volquetas.db.

    No almacena contraseñas ni credenciales.
    El ID debe coincidir con el usuario de usuarios.db.
    """

    __tablename__ = "usuarios_referencia"

    id: Mapped[int] = mapped_column(
        primary_key=True,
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

    activo: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )
