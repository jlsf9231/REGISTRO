
from datetime import date
from decimal import Decimal

import pytest
from sqlalchemy import create_engine, select, func
from sqlalchemy.orm import sessionmaker

import database.models

from database.base import SecurityBase, OperationalBase
from modules.usuarios.models.usuario import Usuario
from modules.usuarios.models.usuario_referencia import UsuarioReferencia
from modules.auditoria.models.entrada import EntradaAuditoria
from modules.volquetas.models.empresa import Empresa
from modules.volquetas.models.incorporacion import VolquetaIncorporacion
from modules.volquetas.models.version import VolquetaVersion
from modules.volquetas.services.incorporacion_service import IncorporacionService

from modules.volquetas.models.evento_incorporacion import EventoIncorporacion
from modules.volquetas.services.estado_incorporacion_service import (
    EstadoIncorporacionService,
)


@pytest.fixture
def session():
    """Crea las dos bases SQLite temporales para cada prueba."""

    engine = create_engine("sqlite:///:memory:")

    SecurityBase.metadata.create_all(engine)
    OperationalBase.metadata.create_all(engine)

    SessionLocal = sessionmaker(
        bind=engine,
        autoflush=False,
        expire_on_commit=False,
    )

    db = SessionLocal()

    try:
        # Usuario registrado en la base de seguridad.
        usuario = Usuario(
            nombre_usuario="admin",
            nombre_completo="Administrador de pruebas",
            password_hash="hash_de_prueba",
            es_administrador=True,
            activo=True,
        )

        db.add(usuario)
        db.flush()

        # Referencia del usuario en la base operativa.
        usuario_referencia = UsuarioReferencia(
            id=usuario.id,
            nombre_usuario=usuario.nombre_usuario,
            nombre_completo=usuario.nombre_completo,
            activo=usuario.activo,
        )

        empresa = Empresa(nombre="Empresa de pruebas")

        db.add_all([usuario_referencia, empresa])
        db.commit()

        yield db

    finally:
        db.close()
        engine.dispose()


def test_registrar_nueva_incorporacion(session):
    """Debe crear incorporación, primera versión y auditoría."""

    usuario = session.scalar(
        select(UsuarioReferencia).where(
            UsuarioReferencia.nombre_usuario == "admin"
        )
    )

    empresa = session.scalar(
        select(Empresa).where(Empresa.nombre == "Empresa de pruebas")
    )

    incorporacion, creada = IncorporacionService.registrar(
        session,
        empresa_id=empresa.id,
        placa="ABC1234",
        numero_interno=1,
        capacidad=Decimal("20.00"),
        usuario_id=usuario.id,
        vigencia_desde=date(2026, 12, 10),
        nombre_propietario="Propietario de prueba",
    )

    assert creada is True
    assert incorporacion.id is not None

    versiones = session.scalar(
        select(func.count())
        .select_from(VolquetaVersion)
        .where(VolquetaVersion.incorporacion_id == incorporacion.id)
    )

    auditorias = session.scalar(
        select(func.count())
        .select_from(EntradaAuditoria)
        .where(EntradaAuditoria.registro_id == incorporacion.id)
    )

    assert versiones == 1
    assert auditorias == 1


def test_no_duplica_identidad_existente(session):
    """Una identidad repetida debe recuperar la incorporación existente."""

    usuario = session.scalar(
        select(UsuarioReferencia).where(
            UsuarioReferencia.nombre_usuario == "admin"
        )
    )

    empresa = session.scalar(
        select(Empresa).where(Empresa.nombre == "Empresa de pruebas")
    )

    datos = {
        "empresa_id": empresa.id,
        "placa": "ABC1234",
        "numero_interno": 1,
        "capacidad": Decimal("20.00"),
        "usuario_id": usuario.id,
        "vigencia_desde": date(2026, 12, 10),
    }

    primera, creada_primera = IncorporacionService.registrar(
        session,
        **datos,
    )

    segunda, creada_segunda = IncorporacionService.registrar(
        session,
        **datos,
    )

    assert creada_primera is True
    assert creada_segunda is False
    assert primera.id == segunda.id

    total = session.scalar(
        select(func.count()).select_from(VolquetaIncorporacion)
    )

    assert total == 1


def test_anular_y_reincorporar(session):
    """Debe conservar el historial de anulación y reincorporación."""

    usuario = session.scalar(
        select(UsuarioReferencia).where(
            UsuarioReferencia.nombre_usuario == "admin"
        )
    )

    empresa = session.scalar(
        select(Empresa).where(Empresa.nombre == "Empresa de pruebas")
    )

    incorporacion, creada = IncorporacionService.registrar(
        session,
        empresa_id=empresa.id,
        placa="XYZ1234",
        numero_interno=2,
        capacidad=Decimal("25.00"),
        usuario_id=usuario.id,
        vigencia_desde=date(2026, 12, 10),
    )

    assert creada is True

    EstadoIncorporacionService.anular(
        session,
        incorporacion_id=incorporacion.id,
        usuario_id=usuario.id,
        motivo="Prueba de anulación.",
    )

    assert incorporacion.fecha_anulacion is not None

    EstadoIncorporacionService.reincorporar(
        session,
        incorporacion_id=incorporacion.id,
        usuario_id=usuario.id,
        motivo="Prueba de reincorporación.",
    )

    assert incorporacion.fecha_anulacion is None

    eventos = session.scalars(
        select(EventoIncorporacion)
        .where(EventoIncorporacion.incorporacion_id == incorporacion.id)
        .order_by(EventoIncorporacion.id)
    ).all()

    assert len(eventos) == 2
    assert eventos[0].tipo_evento == "anulacion"
    assert eventos[1].tipo_evento == "reincorporacion"
