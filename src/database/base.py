
"""
Bases declarativas independientes de PyT-Minas.

SecurityBase: modelos almacenados en usuarios.db.
OperationalBase: modelos almacenados en volquetas.db.

Base se conserva temporalmente como alias de OperationalBase
para mantener compatibilidad con los modelos existentes.
"""

from sqlalchemy.orm import DeclarativeBase


class SecurityBase(DeclarativeBase):
    """Base de los modelos de seguridad y autenticación."""
    pass


class OperationalBase(DeclarativeBase):
    """Base de los modelos operativos."""
    pass


# Compatibilidad temporal con los modelos operativos existentes.
Base = OperationalBase
