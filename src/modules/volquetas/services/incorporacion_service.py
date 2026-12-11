
"""
Servicio para gestionar incorporaciones de volquetas en PyT-Minas.

Coordina:
- Validación de empresa y usuario.
- Comprobación de identidad de la incorporación.
- Creación de la incorporación.
- Creación de su primera versión histórica.
- Registro de auditoría.

La operación completa se ejecuta en una sola transacción.
"""

from decimal import Decimal
from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from modules.usuarios.models.usuario import Usuario
from modules.auditoria.models.entrada import EntradaAuditoria

from modules.volquetas.models.empresa import Empresa
from modules.volquetas.models.incorporacion import VolquetaIncorporacion
from modules.volquetas.models.version import VolquetaVersion

from modules.volquetas.repositories.incorporacion_repository import (
    IncorporacionRepository,
)


class IncorporacionService:
    """Operaciones de negocio para las incorporaciones de volquetas."""

    @staticmethod
    def registrar(
        session: Session,
        *,
        empresa_id: int,
        placa: str,
        numero_interno: int,
        capacidad: Decimal,
        usuario_id: int,
        vigencia_desde: date,
        fecha_alta: date | None = None,
        nombre_propietario: str | None = None,
        ruc_propietario: str | None = None,
        nombre_empresa_transportista: str | None = None,
        ruc_empresa_transportista: str | None = None,
        autorizacion_ant: bool | None = None,
        resolucion_ant: str | None = None,
        fecha_emision_ant: date | None = None,
        fecha_vencimiento_ant: date | None = None,
        ambito_geografico: str | None = None,
        certificado_operacion: str | None = None,
    ) -> tuple[VolquetaIncorporacion, bool]:
        """
        Registra una incorporación y su primera versión.

        Retorna:
            (incorporacion, True): si creó una incorporación nueva.
            (incorporacion, False): si ya existía esa identidad.

        No reactiva automáticamente incorporaciones anuladas.
        """

        placa = placa.strip().upper()
        capacidad = Decimal(str(capacidad))

        if not placa:
            raise ValueError("La placa es obligatoria.")

        if numero_interno <= 0:
            raise ValueError("El número interno debe ser mayor que cero.")

        if capacidad <= 0:
            raise ValueError("La capacidad debe ser mayor que cero.")

        if vigencia_desde is None:
            raise ValueError("La fecha de inicio de vigencia es obligatoria.")

        # Esta operación debe recibir una sesión sin una transacción previa.
        with session.begin_nested() if session.in_transaction() else session.begin():

            empresa = session.get(Empresa, empresa_id)

            if empresa is None:
                raise ValueError("La empresa indicada no existe.")

            usuario = session.get(Usuario, usuario_id)

            if usuario is None or not usuario.activo:
                raise ValueError("El usuario no existe o está inactivo.")

            # Comprobar la identidad completa.
            existente = IncorporacionRepository.obtener_por_identidad(
                session=session,
                empresa_id=empresa_id,
                placa=placa,
                numero_interno=numero_interno,
                capacidad=capacidad,
            )

            if existente is not None:
                return existente, False

            # Crear la incorporación.
            incorporacion = VolquetaIncorporacion(
                empresa_id=empresa_id,
                placa=placa,
                numero_interno=numero_interno,
                capacidad=capacidad,
                fecha_alta=fecha_alta,
            )

            session.add(incorporacion)
            session.flush()

            # Crear la primera versión histórica.
            version = VolquetaVersion(
                incorporacion_id=incorporacion.id,
                nombre_propietario=nombre_propietario,
                ruc_propietario=ruc_propietario,
                nombre_empresa_transportista=nombre_empresa_transportista,
                ruc_empresa_transportista=ruc_empresa_transportista,
                autorizacion_ant=autorizacion_ant,
                resolucion_ant=resolucion_ant,
                fecha_emision_ant=fecha_emision_ant,
                fecha_vencimiento_ant=fecha_vencimiento_ant,
                ambito_geografico=ambito_geografico,
                certificado_operacion=certificado_operacion,
                vigencia_desde=vigencia_desde,
                usuario_creacion_id=usuario_id,
            )

            session.add(version)
            session.flush()

            # Registrar la creación en la auditoría.
            auditoria = EntradaAuditoria(
                usuario_id=usuario_id,
                entidad="volqueta_incorporaciones",
                registro_id=incorporacion.id,
                operacion="CREACION",
                motivo="Registro de nueva incorporación de volqueta.",
            )

            session.add(auditoria)

            session.flush()

            return incorporacion, True
