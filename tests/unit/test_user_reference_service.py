from sqlalchemy import select
from types import SimpleNamespace

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database.base import OperationalBase
from modules.usuarios.models.usuario_referencia import UsuarioReferencia
from modules.usuarios.services.user_reference_service import (
    sync_user_reference,
)


@pytest.fixture
def operational_session():
    engine = create_engine("sqlite:///:memory:")
    OperationalBase.metadata.create_all(engine)

    SessionLocal = sessionmaker(
        bind=engine,
        autoflush=False,
        expire_on_commit=False,
    )

    session = SessionLocal()

    yield session

    session.close()
    engine.dispose()


def make_user(
    user_id=1,
    username="admin",
    full_name="Administrador",
    active=True,
):
    return SimpleNamespace(
        id=user_id,
        nombre_usuario=username,
        nombre_completo=full_name,
        activo=active,
    )


def test_creates_user_reference(operational_session):
    user = make_user()

    reference = sync_user_reference(user, operational_session)
    operational_session.commit()

    saved = operational_session.get(UsuarioReferencia, 1)

    assert saved is not None
    assert saved.nombre_usuario == "admin"
    assert saved.nombre_completo == "Administrador"
    assert saved.activo is True
    assert reference.id == user.id


def test_updates_existing_user_reference(operational_session):
    user = make_user()
    sync_user_reference(user, operational_session)
    operational_session.commit()

    updated_user = make_user(
        username="admin_nuevo",
        full_name="Administrador actualizado",
        active=False,
    )

    sync_user_reference(updated_user, operational_session)
    operational_session.commit()

    saved = operational_session.get(UsuarioReferencia, 1)

    assert saved.nombre_usuario == "admin_nuevo"
    assert saved.nombre_completo == "Administrador actualizado"
    assert saved.activo is False


def test_rejects_username_conflict(operational_session):
    first_user = make_user(user_id=1, username="admin")
    second_user = make_user(user_id=2, username="operador")

    sync_user_reference(first_user, operational_session)
    sync_user_reference(second_user, operational_session)
    operational_session.commit()

    conflicting_user = make_user(
        user_id=3,
        username="admin",
    )

    with pytest.raises(ValueError, match="conflicto"):
        sync_user_reference(conflicting_user, operational_session)

def test_sync_all_user_references(operational_session):
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker

    from database.base import SecurityBase
    from modules.usuarios.models.usuario import Usuario
    from modules.usuarios.services.authentication_service import hash_password
    from modules.usuarios.services.user_reference_service import (
        sync_all_user_references,
    )

    auth_engine = create_engine("sqlite:///:memory:")
    SecurityBase.metadata.create_all(auth_engine)

    AuthSession = sessionmaker(
        bind=auth_engine,
        autoflush=False,
        expire_on_commit=False,
    )

    auth_session = AuthSession()

    try:
        for index in range(3):
            auth_session.add(
                Usuario(
                    nombre_usuario=f"usuario{index}",
                    nombre_completo=f"Usuario {index}",
                    password_hash=hash_password("ClaveSegura123!"),
                    es_administrador=index == 0,
                    activo=True,
                    debe_cambiar_password=False,
                )
            )

        auth_session.commit()

        total = sync_all_user_references(
            auth_session,
            operational_session,
        )
        operational_session.commit()

        assert total == 3

        references = operational_session.scalars(
            select(UsuarioReferencia).order_by(UsuarioReferencia.id)
        ).all()

        assert len(references) == 3
        assert references[0].nombre_usuario == "usuario0"
        assert references[2].nombre_usuario == "usuario2"

    finally:
        auth_session.close()
        auth_engine.dispose()