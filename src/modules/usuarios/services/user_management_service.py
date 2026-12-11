from sqlalchemy import select

from modules.usuarios.models.usuario import Usuario
from modules.usuarios.services.authentication_service import (
    hash_password,
    verify_password,
)


MIN_PASSWORD_LENGTH = 12


def require_admin(actor: Usuario) -> None:
    if actor is None or not actor.activo or not actor.es_administrador:
        raise PermissionError("Esta operación requiere una cuenta administradora activa.")


def _validate_password(password: str) -> None:
    if not password or len(password) < MIN_PASSWORD_LENGTH:
        raise ValueError(
            f"La contraseña debe tener al menos {MIN_PASSWORD_LENGTH} caracteres."
        )


def list_users(session):
    return session.scalars(
        select(Usuario).order_by(Usuario.nombre_usuario)
    ).all()


def create_user(
    session,
    actor: Usuario,
    username: str,
    full_name: str,
    password: str,
    is_admin: bool = False,
) -> Usuario:
    require_admin(actor)
    username = (username or "").strip()
    full_name = (full_name or "").strip()

    if not username:
        raise ValueError("El nombre de usuario es obligatorio.")
    if len(username) > 50:
        raise ValueError("El nombre de usuario no puede superar 50 caracteres.")
    if not full_name:
        raise ValueError("El nombre completo es obligatorio.")
    if len(full_name) > 150:
        raise ValueError("El nombre completo no puede superar 150 caracteres.")
    _validate_password(password)

    exists = session.scalar(
        select(Usuario.id).where(Usuario.nombre_usuario == username)
    )
    if exists is not None:
        raise ValueError("Ese nombre de usuario ya está registrado.")

    user = Usuario(
        nombre_usuario=username,
        nombre_completo=full_name,
        password_hash=hash_password(password),
        es_administrador=bool(is_admin),
        activo=True,
        debe_cambiar_password=False,
    )
    session.add(user)
    session.flush()
    return user


def change_own_password(
    session,
    user_id: int,
    current_password: str,
    new_password: str,
) -> Usuario:
    user = session.get(Usuario, user_id)
    if user is None or not user.activo:
        raise ValueError("La cuenta no está disponible.")
    if not verify_password(current_password, user.password_hash):
        raise ValueError("La contraseña actual es incorrecta.")
    _validate_password(new_password)
    if verify_password(new_password, user.password_hash):
        raise ValueError("La nueva contraseña debe ser diferente a la actual.")

    user.password_hash = hash_password(new_password)
    user.debe_cambiar_password = False
    session.flush()
    return user


def reset_user_password(
    session,
    actor: Usuario,
    target_user_id: int,
    new_password: str,
) -> Usuario:
    require_admin(actor)
    _validate_password(new_password)

    target = session.get(Usuario, target_user_id)
    if target is None:
        raise ValueError("No se encontró el usuario seleccionado.")

    target.password_hash = hash_password(new_password)
    target.debe_cambiar_password = True
    session.flush()
    return target


def set_user_active(
    session,
    actor: Usuario,
    target_user_id: int,
    active: bool,
) -> Usuario:
    require_admin(actor)

    target = session.get(Usuario, target_user_id)
    if target is None:
        raise ValueError("No se encontró el usuario seleccionado.")

    if target.id == actor.id and not active:
        raise ValueError("No puedes inactivar tu propia cuenta mientras estás conectado.")

    if target.es_administrador and target.activo and not active:
        active_admins = session.scalars(
            select(Usuario).where(
                Usuario.es_administrador.is_(True),
                Usuario.activo.is_(True),
            )
        ).all()
        if len(active_admins) <= 1:
            raise ValueError("No puedes inactivar al último administrador activo.")

    target.activo = bool(active)
    session.flush()
    return target
