# ESTADO ACTUAL DEL PROYECTO REGISTRO

**Última actualización:** 10 de diciembre de 2026  
**Estado general:** Documentación inicial publicada. Etapa de definición y análisis previo al desarrollo.

## 1. Objetivo del proyecto

REGISTRO es una aplicación de escritorio para Windows destinada a gestionar la operación de transporte, volquetas, maquinaria, materiales, tarifas, costos, análisis y reportes.

El objetivo es reemplazar progresivamente los archivos Excel utilizados actualmente, conservando la información histórica y estableciendo controles de seguridad, trazabilidad y validación.

## 2. Tecnologías previstas

- Lenguaje: Python.
- Interfaz gráfica: PySide6.
- Base de datos inicial: SQLite.
- ORM: SQLAlchemy.
- Migraciones: Alembic.
- Pruebas: pytest.
- Arquitectura preparada para una futura evolución hacia API y PostgreSQL.

Estas tecnologías son la propuesta inicial y deberán confirmarse durante el diseño técnico.

## 3. Documentación publicada

Se ha creado la siguiente documentación:

- `README.md`
- `DOCUMENTACION/01_REGLAS_NEGOCIO.md`
- `DOCUMENTACION/02_ARQUITECTURA.md`
- `DOCUMENTACION/03_PLAN_DESARROLLO.md`
- `DOCUMENTACION/04_DICCIONARIO_DATOS.md`
- `DOCUMENTACION/05_HISTORIAL_DECISIONES.md`

Este archivo complementa los documentos anteriores.

## 4. Orden de desarrollo establecido

El desarrollo debe realizarse progresivamente:

1. Módulo VOLQUETAS.
2. Módulo MAQUINARIA.
3. Registro de viajes y operaciones.
4. Frentes de trabajo, turnos y tarifas.
5. Consolidaciones, costos y reportes.
6. Gestión de materiales y volúmenes.
7. Asistente de IA e integración MCP.

**Importante:** No comenzar los módulos posteriores antes de completar y validar el primer bloque de VOLQUETAS.

## 5. Estado del módulo VOLQUETAS

Se han establecido reglas de negocio para:

- Identificación de incorporaciones mediante EMPRESA + PLACA.
- Historial de incorporaciones.
- Control de versiones.
- Vigencia por fechas.
- Anulación sin eliminación física.
- Reincorporación mediante un nuevo registro.
- Registro de modificaciones de campos complementarios.
- Auditoría permanente de las modificaciones.
- Usuarios individuales y autenticación obligatoria.
- Permisos diferenciados entre administrador y usuario normal.

Los detalles completos están en `01_REGLAS_NEGOCIO.md`.

## 6. Información histórica de Excel

Se identificó el archivo histórico `1. REGISTROS v2.xlsb`, con 12 hojas.

La hoja `VOLQUETAS` contiene el catálogo de volquetas y la hoja `REGISTRO VOLQUETAS` contiene información de viajes.

La inspección preliminar permitió identificar campos y estructuras, pero todavía no constituye una auditoría completa del libro.

El Excel original debe conservarse intacto. La importación deberá probarse con muestras, validarse y compararse antes de realizar una carga completa.

## 7. Decisiones pendientes

Antes de implementar la base de datos se deben resolver, entre otros, los siguientes puntos:

- Clasificación definitiva de campos versionados y complementarios.
- Conciliación de las reglas sobre cambios del número interno y capacidad.
- Permisos de consulta del historial de auditoría para usuarios normales.
- Revisión exhaustiva de los datos y estructuras del Excel.
- Diseño definitivo de entidades, relaciones, restricciones e índices.

No se deben inventar reglas para resolver estos puntos.

## 8. Situación del desarrollo

La documentación inicial está publicada en GitHub.

La siguiente etapa consiste en completar el análisis funcional del módulo VOLQUETAS, revisar las reglas pendientes y aprobar el diseño de datos antes de comenzar su implementación.

No se debe considerar una funcionalidad implementada únicamente porque esté descrita en la documentación.

## 9. Instrucciones para cualquier IA que continúe el proyecto

Antes de realizar cambios:

1. Leer `README.md`.
2. Leer los seis documentos de la carpeta `DOCUMENTACION`.
3. Revisar el estado real del repositorio y su código.
4. Identificar decisiones confirmadas, pendientes e hipótesis.
5. No modificar reglas de negocio sin autorización del usuario.
6. No comenzar módulos fuera del orden establecido.
7. Explicar al usuario cada paso de manera detallada y progresiva.
8. Mantener actualizada la documentación cuando se aprueben decisiones o se complete una etapa.

## 10. Próximo paso

Continuar con el análisis detallado del módulo VOLQUETAS y su información histórica, resolver las reglas pendientes y preparar el diseño de la base de datos para aprobación del usuario.