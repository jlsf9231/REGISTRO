
import hashlib
import hmac
import secrets

from sqlalchemy import select

from modules.usuarios.models.usuario import Usuario


# Número de iteraciones para proteger las contraseñas.
PBKDF2_ITERATIONS = 600_000
HASH_ALGORITHM = "sha256"


def hash_password(password: str) -> str:
    """Genera un hash seguro de una contraseña."""

    if not password:
        raise ValueError("La contraseña no puede estar vacía.")

    salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        HASH_ALGORITHM,
        password.encode("utf-8"),
        salt,
        PBKDF2_ITERATIONS,
    )

    return (
        f"pbkdf2_sha256${PBKDF2_ITERATIONS}"
        f"${salt.hex()}${password_hash.hex()}"
    )


def verify_password(password: str, stored_hash: str) -> bool:
    """Comprueba una contraseña contra el hash almacenado."""

    if not password or not stored_hash:
        return False

    try:
        algorithm, iterations, salt_hex, expected_hash = (
            stored_hash.split("$")
        )

        if algorithm != "pbkdf2_sha256":
            return False

        iterations = int(iterations)
        salt = bytes.fromhex(salt_hex)

        calculated_hash = hashlib.pbkdf2_hmac(
            HASH_ALGORITHM,
            password.encode("utf-8"),
            salt,
            iterations,
        ).hex()

        return hmac.compare_digest(
            calculated_hash,
            expected_hash,
        )

    except (ValueError, TypeError):
        return False


def authenticate(
    session,
    username: str,
    password: str,
) -> Usuario | None:
    """
    Autentica un usuario.

    Devuelve el usuario si las credenciales son correctas
    y está activo. En caso contrario, devuelve None.
    """

    if not username or not password:
        return None

    username = username.strip()

    usuario = session.scalar(
        select(Usuario).where(
            Usuario.nombre_usuario == username
        )
    )

    if usuario is None:
        return None

    if not usuario.activo:
        return None

    if not verify_password(password, usuario.password_hash):
        return None

    return usuario


def create_initial_admin(
    session,
    username: str,
    full_name: str,
    password: str,
) -> Usuario:
    """
    Crea el primer usuario administrador.

    Solo permite hacerlo cuando todavía no existen usuarios.
    """

    username = username.strip()
    full_name = full_name.strip()

    if not username:
        raise ValueError("El nombre de usuario es obligatorio.")

    if not full_name:
        raise ValueError("El nombre completo es obligatorio.")

    if len(password) < 12:
        raise ValueError(
            "La contraseña debe tener al menos 12 caracteres."
        )

    transaction = (
        session.begin_nested()
        if session.in_transaction()
        else session.begin()
    )

    with transaction:
        existing_user = session.scalar(
            select(Usuario.id).limit(1)
        )

        if existing_user is not None:
            raise ValueError(
                "Ya existen usuarios. No se puede crear otro "
                "administrador inicial."
            )

        usuario = Usuario(
            nombre_usuario=username,
            nombre_completo=full_name,
            password_hash=hash_password(password),
            es_administrador=True,
            activo=True,
            debe_cambiar_password=False,
        )

        session.add(usuario)
        session.flush()

    return usuario
