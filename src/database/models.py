"""Registro central de modelos de PyT-Minas."""

from modules.usuarios.models.usuario import Usuario
from modules.usuarios.models.usuario_referencia import UsuarioReferencia
from modules.auditoria.models.entrada import EntradaAuditoria

from modules.volquetas.models.empresa import Empresa
from modules.volquetas.models.incorporacion import VolquetaIncorporacion
from modules.volquetas.models.version import VolquetaVersion

from modules.volquetas.models.requisito import Requisito
from modules.volquetas.models.requisito_empresa import RequisitoEmpresa

from modules.volquetas.models.campo_dinamico import CampoDinamico
from modules.volquetas.models.campo_dinamico_empresa import CampoDinamicoEmpresa
from modules.volquetas.models.valor_campo_dinamico import ValorCampoDinamico

from modules.volquetas.models.contrato import Contrato
from modules.volquetas.models.certificado import Certificado
from modules.volquetas.models.evento_incorporacion import EventoIncorporacion

from modules.notas.models.nota import Nota


__all__ = [
    "Usuario",
    "UsuarioReferencia",
    "EntradaAuditoria",
    "Empresa",
    "VolquetaIncorporacion",
    "VolquetaVersion",
    "Requisito",
    "RequisitoEmpresa",
    "CampoDinamico",
    "CampoDinamicoEmpresa",
    "ValorCampoDinamico",
    "Contrato",
    "Certificado",
    "EventoIncorporacion",
    "Nota",
]