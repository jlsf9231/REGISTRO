# REGISTRO

**Sistema de gestión, registro y análisis de operaciones de volquetas, maquinaria, pétreos y costos.**

Este repositorio contiene la documentación y, progresivamente, el código de una aplicación de escritorio para Windows. Este README es el punto de entrada y continuidad del proyecto.

> **Regla para continuar:** leer este archivo y los documentos de `DOCUMENTACION/` antes de proponer cambios importantes o escribir código. Contrastar siempre la documentación con los archivos y pruebas reales del repositorio.

## Estado del proyecto

**Estado al 10 de diciembre de 2026:** análisis y diseño funcional. Existe documentación inicial y se ha inspeccionado preliminarmente el libro Excel fuente. La aplicación aún no está implementada y el esquema definitivo de base de datos no está aprobado.

La siguiente etapa es completar el análisis del libro Excel y cerrar el diseño funcional del primer módulo: **VOLQUETAS**. Después se abordará **MAQUINARIA**. No comenzar todavía con el módulo de viajes ni con la implementación definitiva de la base de datos.

## 1. Objetivo

Desarrollar un sistema que sustituya progresivamente Excel como herramienta principal para registrar y analizar operaciones de:

- Volquetas y sus incorporaciones, versiones y datos complementarios.
- Maquinaria y sus horas de trabajo.
- Viajes, frentes de trabajo y turnos.
- Pétreos, materiales y volúmenes.
- Tarifas y costos históricos.
- Consultas, indicadores y reportes exportables a Excel y PDF.
- Un asistente de IA integrado, con herramientas controladas y una posible integración MCP.

El sistema debe crecer por módulos durante años, conservar la historia y permitir una futura evolución a uso simultáneo desde varios computadores.

## 2. Documentación del proyecto

| Documento | Contenido |
|---|---|
| `DOCUMENTACION/01_REGLAS_NEGOCIO.md` | Reglas funcionales confirmadas, restricciones y asuntos pendientes. |
| `DOCUMENTACION/02_ARQUITECTURA.md` | Arquitectura técnica propuesta, separación por capas, seguridad y evolución. |
| `DOCUMENTACION/03_PLAN_DESARROLLO.md` | Fases, orden de construcción y criterios de finalización. |
| `DOCUMENTACION/04_DICCIONARIO_DATOS.md` | Entidades y campos conocidos; no equivale todavía al esquema SQL aprobado. |
| `DOCUMENTACION/05_HISTORIAL_DECISIONES.md` | Decisiones confirmadas y cambios de criterio. |
| `DOCUMENTACION/ESTADO ACTUAL.md` | Situación real del proyecto, avances, pendientes y próximo paso exacto. |

## 3. Tecnologías previstas

La propuesta inicial es Python, PySide6, SQLite y SQLAlchemy. Alembic se considera para migraciones; pytest para pruebas. La selección final de dependencias debe confirmarse durante el diseño técnico.

La lógica de negocio debe ser independiente de la interfaz gráfica y del proveedor de IA. SQLite es para la primera etapa local; no se debe asumir que una base SQLite en una carpeta de red será una solución multiusuario. Para concurrencia futura se evaluará una API y PostgreSQL.

## 4. Libro Excel fuente

Archivo analizado preliminarmente: `1. REGISTROS v2.xlsb`.

Se identificaron estas 12 hojas:

1. `Hoja3`
2. `CONSOLIDAR VIAJES VOLQ`
3. `REGISTRO VOLQUETAS`
4. `CONSOLIDAR MAQUINARIA`
5. `REGISTRO MAQUINARIA`
6. `PÉTREOS DRT`
7. `VOLUMEN TONELADA`
8. `VOLQUETAS`
9. `MAQUINARIA`
10. `FRENTES DE TRABAJO`
11. `Precios`
12. `Precio volquetas`

La inspección previa fue preliminar: no constituye una auditoría completa de todas las filas, fórmulas, tablas, macros, relaciones, consultas o tablas dinámicas. El archivo original no debe modificarse. No subir información personal o comercial real a un repositorio público.

## 5. Orden de desarrollo acordado

1. Completar el análisis funcional y de datos necesario para el módulo **VOLQUETAS**.
2. Aprobar el modelo de datos de VOLQUETAS.
3. Implementar y probar VOLQUETAS.
4. Abordar el módulo **MAQUINARIA**.
5. Continuar con viajes, frentes, turnos, tarifas, consolidaciones, reportes e IA según el plan aprobado.

No adelantar módulos posteriores por iniciativa propia.

## 6. Reglas de trabajo

- Diferenciar hechos confirmados, observaciones del Excel, hipótesis y preguntas pendientes.
- No inventar reglas comerciales, tarifas, campos ni relaciones.
- No eliminar físicamente registros que deban conservar historia; aplicar los procedimientos de anulación definidos.
- Toda modificación relevante debe quedar trazable según las reglas de auditoría.
- No almacenar contraseñas en texto legible, tokens ni claves API en Git.
- No incluir datos reales sensibles en repositorios públicos.
- Trabajar en incrementos pequeños, explicando los cambios y verificándolos con pruebas.
- No cambiar una decisión confirmada sin explicar el motivo y obtener aprobación del usuario.
- Actualizar la documentación cuando se aprueben decisiones, se complete una fase o cambie el estado real del proyecto.

## 7. Punto exacto de continuidad

**Próxima tarea:** continuar el análisis del libro Excel `1. REGISTROS v2.xlsb` con foco en los datos necesarios para diseñar correctamente VOLQUETAS. Verificar los campos, identificadores, relaciones y excepciones. La hoja `VOLQUETAS` es el catálogo/ficha; `REGISTRO VOLQUETAS` corresponde al registro de viajes y es un módulo posterior.

Antes de crear tablas definitivas, documentar y aprobar el modelo de datos. Las reglas detalladas se encuentran en `DOCUMENTACION/01_REGLAS_NEGOCIO.md`.

## 8. Mensaje para continuar en otra conversación o con otra IA

> Estamos trabajando en el proyecto REGISTRO. Lee completo el README y los cinco documentos de `DOCUMENTACION/`. Respeta las decisiones confirmadas y distingue hechos, observaciones, hipótesis y pendientes. El orden acordado es completar el diseño e implementar primero VOLQUETAS y después MAQUINARIA. La siguiente tarea es continuar el análisis del Excel fuente para VOLQUETAS. No empieces a programar el esquema definitivo ni avances a otros módulos sin aprobación. Comprueba los archivos reales del repositorio antes de afirmar qué está implementado.
