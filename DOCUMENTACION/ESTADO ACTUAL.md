# ESTADO ACTUAL DEL PROYECTO REGISTRO

**Última actualización:** 10 de diciembre de 2026.

**Estado general:** Documentación funcional y técnica inicializada. Entorno de desarrollo preparado. Pendiente comenzar la implementación del módulo VOLQUETAS.

## 1. Objetivo del proyecto

REGISTRO es una aplicación de escritorio para Windows destinada a gestionar y controlar información de volquetas, maquinaria, viajes, materiales, tarifas, costos, análisis y reportes.

El objetivo es sustituir progresivamente los archivos Excel utilizados actualmente, conservando la información histórica y estableciendo controles de seguridad, trazabilidad y validación.

## 2. Repositorio y entorno de desarrollo

**Repositorio GitHub:**

https://github.com/jlsf9231/REGISTRO

**Rama principal:** `main`.

**Último commit de la estructura inicial:** `973c768`.

**Entorno de desarrollo:**

- Sistema operativo: Windows.
- Python: 3.12.13.
- Interfaz gráfica: PySide6 6.12.1.
- Base de datos inicial: SQLite.
- ORM: SQLAlchemy 2.1.10.
- Migraciones: Alembic 1.20.1.
- Pruebas: pytest 9.2.0.
- Lectura Excel: openpyxl y pyxlsb.
- Control de versiones: Git y GitHub.

El entorno virtual `.venv` está creado y las dependencias se instalaron correctamente mediante `pip install -e ".[dev]"`.

La ejecución inicial de pytest no encontró pruebas porque todavía no se han creado.

## 3. Estructura del proyecto

La estructura inicial se encuentra creada:

- `DOCUMENTACION/`: documentación funcional y técnica.
- `resources/`: recursos de la aplicación.
- `scripts/`: scripts auxiliares.
- `src/app/`: aplicación.
- `src/core/`: componentes centrales.
- `src/database/`: persistencia y base de datos.
- `src/modules/volquetas/`: módulo VOLQUETAS.
- `tests/`: pruebas unitarias y de integración.

Dentro de VOLQUETAS se encuentran las carpetas `models`, `repositories`, `services` y `ui`.

La estructura está preparada, pero esto no significa que las funcionalidades estén implementadas.

## 4. Documentación del proyecto

Los siguientes documentos contienen las definiciones actuales:

- `DOCUMENTACION/01_REGLAS_NEGOCIO.md`: reglas funcionales confirmadas y pendientes.
- `DOCUMENTACION/02_ARQUITECTURA.md`: arquitectura técnica.
- `DOCUMENTACION/03_PLAN_DESARROLLO.md`: fases y criterios de finalización.
- `DOCUMENTACION/04_DICCIONARIO_DATOS.md`: entidades y campos funcionales.
- `DOCUMENTACION/05_HISTORIAL_DECISIONES.md`: decisiones confirmadas y decisiones reemplazadas.
- `DOCUMENTACION/ESTADO ACTUAL.md`: situación y punto de continuidad.

El `README.md` es el punto de entrada para cualquier persona o inteligencia artificial que continúe el proyecto.

## 5. Reglas fundamentales de VOLQUETAS

La identidad de una incorporación está determinada por la combinación de cuatro campos:

**EMPRESA + PLACA + NÚMERO INTERNO + CAPACIDAD.**

Si cambia cualquiera de esos cuatro campos, se crea una incorporación independiente, no una versión de la incorporación anterior.

Las versiones históricas se utilizan para los cambios definidos como versionables, entre ellos propietario, empresa transportista y autorizaciones ANT.

Los datos complementarios tienen su propio tratamiento y auditoría, sin generar una versión completa.

Los contratos y certificados de pesos y medidas mantienen historiales independientes.

La documentación de respaldo es opcional cuando se crea una versión.

La anulación no elimina físicamente el registro. El procedimiento de reincorporación de registros anulados sigue pendiente de definición.

Los detalles completos están en `01_REGLAS_NEGOCIO.md`.

## 6. Archivo Excel fuente

Archivo original:

`1. REGISTROS v2.xlsb`

El libro contiene 12 hojas identificadas preliminarmente.

Entre ellas se encuentran:

- `VOLQUETAS`.
- `REGISTRO VOLQUETAS`.
- `MAQUINARIA`.
- `REGISTRO MAQUINARIA`.
- `CONSOLIDAR MAQUINARIA`.
- Otras hojas de viajes, materiales, frentes y precios.

El análisis del libro todavía debe completarse. La hoja VOLQUETAS debe analizarse como catálogo de incorporaciones; REGISTRO VOLQUETAS corresponde a información de viajes, que pertenece a una etapa posterior.

El archivo original debe permanecer intacto.

No se deben subir datos personales o comerciales reales al repositorio público.

## 7. Estado real de desarrollo

| Elemento | Estado |
|---|---|
| Repositorio GitHub | Preparado |
| Estructura inicial | Creada |
| Python y entorno virtual | Preparados |
| Dependencias | Instaladas |
| Documentación funcional | Actualizada localmente |
| Arquitectura técnica | Documentada |
| Plan de desarrollo | Documentado |
| Diccionario de datos | Documentado |
| Historial de decisiones | Documentado |
| Análisis completo del Excel | Pendiente |
| Modelo relacional definitivo | Pendiente |
| Base de datos | No implementada |
| Inicio de sesión | No implementado |
| Módulo VOLQUETAS | No implementado |
| Pruebas funcionales | Pendientes |

La documentación no debe confundirse con funcionalidades programadas.

## 8. Orden de desarrollo acordado

1. Completar el análisis del Excel y cerrar los pendientes funcionales de VOLQUETAS.
2. Diseñar y aprobar el modelo de datos.
3. Implementar VOLQUETAS.
4. Probar y validar VOLQUETAS.
5. Desarrollar MAQUINARIA.
6. Continuar con los módulos posteriores según el plan aprobado.

No adelantar módulos futuros ni implementar el esquema definitivo sin completar las etapas previas.

## 9. Instrucciones para cualquier IA que continúe el proyecto

Antes de modificar el proyecto:

1. Leer el README completo.
2. Leer los documentos de `DOCUMENTACION/`.
3. Comprobar el estado real del repositorio y sus archivos.
4. Respetar las decisiones confirmadas.
5. No recuperar reglas que hayan sido reemplazadas.
6. Diferenciar hechos, observaciones, hipótesis y pendientes.
7. No inventar reglas de negocio.
8. Explicar los pasos de forma progresiva y detallada.
9. No repetir tareas que ya estén completadas.
10. Mantener actualizada la documentación.

## 10. Próximo paso exacto

Continuar con el análisis técnico del archivo Excel original `1. REGISTROS v2.xlsb`, concentrándose exclusivamente en la información necesaria para diseñar correctamente el módulo VOLQUETAS.

Después se deberá diseñar y aprobar el modelo relacional antes de comenzar su implementación.

**No comenzar todavía con la programación de las pantallas ni con módulos posteriores.**