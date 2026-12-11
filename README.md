# PyT-Minas

**Sistema de gestión y control de volquetas, maquinaria y operaciones.**

Repositorio técnico: `REGISTRO`

PyT-Minas es una aplicación de escritorio para Windows desarrollada en Python y PySide6. Su objetivo es sustituir progresivamente los registros operativos en Excel, conservando la información histórica, la trazabilidad y el control de acceso.

## 1. Estado del proyecto

**Estado al 11 de diciembre de 2026: desarrollo inicial en curso.**

Ya existen componentes implementados y probados:

- Estructura modular de la aplicación.
- Modelos SQLAlchemy y configuración de persistencia SQLite.
- Migraciones Alembic.
- Autenticación de usuarios con hash PBKDF2-SHA256.
- Servicios de incorporación, consulta, anulación y reincorporación de volquetas.
- Registro de auditoría.
- Entidades para requisitos, campos dinámicos, contratos y certificados.
- Interfaz inicial de acceso y ventana principal.
- Pruebas automatizadas de autenticación y servicios de volquetas.

La interfaz y algunos flujos de aplicación todavía están en desarrollo. No considerar terminado un módulo únicamente porque existan sus modelos o servicios.

## 2. Tecnologías

- Python 3.12.
- PySide6.
- SQLite.
- SQLAlchemy.
- Alembic.
- pytest.
- openpyxl y pyxlsb.
- Git y GitHub.

## 3. Documentación

Antes de modificar el proyecto, consultar:

| Archivo | Contenido |
|---|---|
| `DOCUMENTACION/01_REGLAS_NEGOCIO.md` | Reglas funcionales aprobadas. |
| `DOCUMENTACION/02_ARQUITECTURA.md` | Arquitectura y organización técnica. |
| `DOCUMENTACION/03_PLAN_DESARROLLO.md` | Fases y tareas de desarrollo. |
| `DOCUMENTACION/04_DICCIONARIO_DATOS.md` | Entidades y campos. |
| `DOCUMENTACION/05_HISTORIAL_DECISIONES.md` | Decisiones aprobadas. |
| `DOCUMENTACION/ESTADO ACTUAL.md` | Avance real y próximo trabajo. |
| `DOCUMENTACION/06_GUIA_PARA_IA.md` | Instrucciones para asistentes de IA. |

## 4. Orden de desarrollo

1. Completar el módulo VOLQUETAS.
2. Desarrollar MAQUINARIA.
3. Incorporar viajes y operaciones.
4. Desarrollar frentes, turnos, tarifas y costos.
5. Incorporar reportes y demás funcionalidades.
6. Evaluar la integración de IA mediante herramientas controladas.

## 5. Reglas fundamentales

- No cambiar reglas de negocio aprobadas sin autorización.
- No duplicar funcionalidades ya implementadas.
- No eliminar registros históricos físicamente.
- No fusionar incorporaciones automáticamente.
- No modificar migraciones ya aplicadas sin analizar sus consecuencias.
- No almacenar contraseñas ni secretos en texto legible.
- No crear bases de datos durante el inicio normal de la aplicación.
- No introducir datos reales sensibles en el repositorio.
- Ejecutar las pruebas correspondientes después de modificar código.
- Mantener sincronizados código, pruebas y documentación.

## 6. Continuidad del proyecto

El archivo `DOCUMENTACION/ESTADO ACTUAL.md` es la referencia para conocer el avance y la siguiente tarea pendiente.

Cualquier desarrollador o asistente de IA debe revisar primero el README, la documentación y el código real antes de proponer o realizar modificaciones.

No asumir que una tarea está pendiente o terminada sin comprobarlo.
