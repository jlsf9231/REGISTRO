
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from database.base import Base
from modules.usuarios.models.usuario import Usuario
from modules.usuarios.services.authentication_service import (
    authenticate,
    create_initial_admin,
    hash_password,
    verify_password,
)


def create_test_session():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    return Session()


def test_hash_and_verify_password():
    password = "ContraseñaSegura123!"

    password_hash = hash_password(password)

    assert password_hash != password
    assert verify_password(password, password_hash)
    assert not verify_password("ContraseñaIncorrecta", password_hash)


def test_create_initial_admin():
    session = create_test_session()

    usuario = create_initial_admin(
        session,
        "admin",
        "Administrador",
        "ContraseñaSegura123!",
    )

    assert usuario.nombre_usuario == "admin"
    assert usuario.es_administrador is True
    assert usuario.activo is True
    assert usuario.password_hash != "ContraseñaSegura123!"

    session.commit()

    saved_user = session.scalar(
        select(Usuario).where(Usuario.nombre_usuario == "admin")
    )

    assert saved_user is not None
    assert verify_password(
        "ContraseñaSegura123!",
        saved_user.password_hash,
    )

    session.close()


def test_authenticate_active_user():
    session = create_test_session()

    create_initial_admin(
        session,
        "admin",
        "Administrador",
        "ContraseñaSegura123!",
    )
    session.commit()

    usuario = authenticate(
        session,
        "admin",
        "ContraseñaSegura123!",
    )

    assert usuario is not None
    assert usuario.nombre_usuario == "admin"

    assert authenticate(
        session,
        "admin",
        "ContraseñaIncorrecta",
    ) is None

    session.close()


def test_authenticate_rejects_inactive_user():
    session = create_test_session()

    usuario = create_initial_admin(
        session,
        "admin",
        "Administrador",
        "ContraseñaSegura123!",
    )
    session.commit()

    usuario.activo = False
    session.commit()

    assert authenticate(
        session,
        "admin",
        "ContraseñaSegura123!",
    ) is None

    session.close()


def test_cannot_create_second_initial_admin():
    session = create_test_session()

    create_initial_admin(
        session,
        "admin",
        "Administrador",
        "ContraseñaSegura123!",
    )
    session.commit()

    try:
        create_initial_admin(
            session,
            "admin2",
            "Segundo administrador",
            "OtraContraseñaSegura123!",
        )
        assert False, "Debió impedir la creación del segundo usuario."
    except ValueError:
        pass

    session.close()
