
"""Sincronización de usuarios con la base de datos operativa."""

from sqlalchemy import select

from modules.usuarios.models.usuario import Usuario
from modules.usuarios.models.usuario_referencia import UsuarioReferencia


def sync_user_reference(user, operational_session):
    """
    Sincroniza la identidad de un usuario en volquetas.db.

    Conserva el mismo ID y nunca copia credenciales.
    """

    reference = operational_session.get(
        UsuarioReferencia,
        user.id,
    )

    existing_username = operational_session.scalar(
        select(UsuarioReferencia).where(
            UsuarioReferencia.nombre_usuario == user.nombre_usuario,
            UsuarioReferencia.id != user.id,
        )
    )

    if existing_username is not None:
        raise ValueError(
            "Existe un conflicto entre los identificadores de usuario "
            "de las dos bases de datos."
        )

    if reference is None:
        reference = UsuarioReferencia(
            id=user.id,
            nombre_usuario=user.nombre_usuario,
            nombre_completo=user.nombre_completo,
            activo=user.activo,
        )
        operational_session.add(reference)
    else:
        reference.nombre_usuario = user.nombre_usuario
        reference.nombre_completo = user.nombre_completo
        reference.activo = user.activo

    operational_session.flush()

    return reference


def sync_all_user_references(auth_session, operational_session):
    """
    Sincroniza todos los usuarios de usuarios.db hacia volquetas.db.

    No elimina referencias existentes, porque pueden estar vinculadas
    mediante claves foráneas a registros operativos o de auditoría.

    Retorna la cantidad de usuarios sincronizados.
    """

    users = auth_session.scalars(
        select(Usuario).order_by(Usuario.id)
    ).all()

    try:
        for user in users:
            sync_user_reference(user, operational_session)

        operational_session.flush()

        return len(users)

    except Exception:
        operational_session.rollback()
        raise
