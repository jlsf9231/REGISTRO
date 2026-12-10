# 03 — Plan de desarrollo

**Estado al 10-12-2026:** planificación inicial actualizada. El proyecto cuenta con estructura técnica, entorno Python y reglas funcionales documentadas. La implementación del sistema todavía no ha comenzado.

## 1. Principios de desarrollo

- Construir el sistema mediante fases pequeñas, ordenadas y verificables.
- Completar primero el módulo VOLQUETAS antes de desarrollar MAQUINARIA.
- No implementar funcionalidades que todavía no tengan reglas de negocio aprobadas.
- Explicar cada paso antes de solicitar su ejecución.
- No asumir conocimientos previos de programación.
- Mantener sincronizados código, documentación y pruebas.
- No considerar terminada una tarea únicamente porque se haya propuesto o explicado.
- Conservar intacto el archivo Excel original.
- Registrar las decisiones que modifiquen el alcance o las reglas del sistema.

## 2. Fase 0 — Análisis del archivo Excel y cierre funcional de VOLQUETAS

**Estado: parcialmente completada.**

Las principales reglas de negocio ya están documentadas en `01_REGLAS_NEGOCIO.md`. Sin embargo, todavía falta completar el análisis técnico del archivo original y resolver los pendientes funcionales.

### Actividades

- [ ] Confirmar que el archivo fuente es `1. REGISTROS v2.xlsb`.
- [ ] Mantener intacto el archivo original.
- [ ] Identificar todas las hojas y sus relaciones.
- [ ] Analizar la hoja `VOLQUETAS`: encabezados, columnas, tipos de datos, filas vacías, duplicados y excepciones.
- [ ] Analizar `REGISTRO VOLQUETAS` y su relación con los registros principales.
- [ ] Identificar el significado de identificadores como `1.1`, `1.2` y otros formatos especiales.
- [ ] Contrastar los datos reales del Excel con el diccionario de datos.
- [ ] Confirmar la correspondencia entre datos originales, incorporaciones, versiones y datos complementarios.
- [ ] Resolver los pendientes funcionales documentados.
- [ ] Aprobar los escenarios de alta, búsqueda, modificación, versionado y anulación.
- [ ] Definir el procedimiento de reincorporación de registros anulados antes de implementarlo.
- [ ] Confirmar los criterios de importación inicial y tratamiento de inconsistencias.
- [ ] Actualizar la documentación con los resultados.

### Criterio de salida

El archivo Excel debe estar analizado, las reglas de VOLQUETAS deben estar aprobadas y los campos necesarios deben estar suficientemente definidos para diseñar la base de datos.

## 3. Fase 1 — Diseño del modelo de datos de VOLQUETAS

**Estado: pendiente.**

### Actividades

- [ ] Diseñar el diagrama entidad-relación.
- [ ] Definir las tablas y sus responsabilidades.
- [ ] Definir claves primarias y relaciones.
- [ ] Definir restricciones e índices.
- [ ] Implementar conceptualmente la separación entre incorporaciones y versiones.
- [ ] Definir la relación entre incorporaciones, contratos, certificados y documentos.
- [ ] Definir la bitácora de auditoría.
- [ ] Definir usuarios, roles y permisos.
- [ ] Definir el manejo de vigencias y correcciones retroactivas.
- [ ] Revisar escenarios normales, excepcionales y límites.
- [ ] Preparar ejemplos de datos para comprobar el modelo.
- [ ] Documentar y aprobar el modelo antes de programarlo.

### Criterio de salida

Modelo de datos documentado, coherente con las reglas de negocio y aprobado antes de comenzar su implementación.

## 4. Fase 2 — Implementación del módulo VOLQUETAS

**Estado: pendiente.**

El desarrollo se realizará por componentes y se probará progresivamente.

### 2.1. Preparación técnica

- [ ] Confirmar estructura definitiva del proyecto.
- [ ] Configurar SQLAlchemy.
- [ ] Configurar SQLite.
- [ ] Configurar Alembic para las migraciones.
- [ ] Definir configuración de la aplicación.
- [ ] Implementar registro de errores.

### 2.2. Seguridad y usuarios

- [ ] Implementar inicio de sesión obligatorio.
- [ ] Implementar almacenamiento seguro de contraseñas mediante hash.
- [ ] Implementar roles de administrador y usuario normal.
- [ ] Implementar administración de usuarios.
- [ ] Implementar permisos.
- [ ] Implementar restablecimiento de contraseñas y cambio obligatorio de contraseña temporal.
- [ ] Probar los permisos de cada rol.

### 2.3. Incorporaciones de volquetas

- [ ] Implementar creación de incorporaciones.
- [ ] Implementar identificación mediante EMPRESA + PLACA + NÚMERO INTERNO + CAPACIDAD.
- [ ] Implementar búsquedas y selección cuando existan coincidencias.
- [ ] Evitar fusiones automáticas de registros.
- [ ] Implementar validaciones.
- [ ] Implementar consultas de incorporaciones históricas.
- [ ] Implementar importación inicial desde Excel, conservando las fechas originales y registrando la fecha real de importación.

### 2.4. Versiones e historial

- [ ] Implementar creación de versiones.
- [ ] Implementar vigencia desde y hasta.
- [ ] Implementar cálculo automático del fin de vigencia anterior.
- [ ] Implementar respaldo documental opcional.
- [ ] Implementar consultas históricas.
- [ ] Implementar correcciones retroactivas.
- [ ] Verificar que los cálculos históricos utilicen la versión correspondiente a cada fecha.

### 2.5. Datos complementarios y registros relacionados

- [ ] Implementar datos complementarios.
- [ ] Implementar contratos y su historial independiente.
- [ ] Implementar certificados de pesos y medidas y sus vigencias.
- [ ] Implementar asociación de documentos.
- [ ] Implementar bitácora de modificaciones.
- [ ] Verificar que los datos complementarios no generen versiones completas.

### 2.6. Anulación y reincorporación

- [ ] Implementar anulación con motivo, usuario y fecha/hora.
- [ ] Impedir la selección operativa de incorporaciones anuladas.
- [ ] Implementar reincorporación únicamente después de aprobar y documentar su procedimiento.
- [ ] Verificar que la anulación no elimine el historial.

### 2.7. Interfaz gráfica

- [ ] Diseñar la ventana principal.
- [ ] Diseñar el acceso y autenticación.
- [ ] Diseñar las pantallas de búsqueda y selección de volquetas.
- [ ] Diseñar el formulario de incorporación.
- [ ] Diseñar la consulta de versiones e historial.
- [ ] Diseñar la administración de datos complementarios.
- [ ] Diseñar la gestión de contratos, certificados y documentos.
- [ ] Diseñar la consulta de auditoría según permisos.
- [ ] Verificar facilidad de uso y validaciones.

### 2.8. Pruebas y cierre

- [ ] Crear pruebas unitarias.
- [ ] Crear pruebas de integración.
- [ ] Ejecutar pruebas de importación.
- [ ] Probar escenarios de identidad y duplicados.
- [ ] Probar versiones y vigencias.
- [ ] Probar correcciones retroactivas.
- [ ] Probar auditoría y permisos.
- [ ] Realizar pruebas funcionales completas.
- [ ] Corregir errores.
- [ ] Documentar la versión terminada.

### Criterio de salida

El módulo VOLQUETAS debe funcionar de extremo a extremo, respetar las reglas aprobadas y superar las pruebas correspondientes.

## 5. Fase 3 — Módulo MAQUINARIA

**Estado: pendiente.**

Solo se iniciará cuando VOLQUETAS esté terminado y probado.

### Actividades

- [ ] Analizar las hojas `MAQUINARIA`, `REGISTRO MAQUINARIA`, `CONSOLIDAR MAQUINARIA` y `Hoja3`.
- [ ] Identificar campos, identificadores y relaciones.
- [ ] Analizar horas, operadores, anotadores y ubicaciones.
- [ ] Definir reglas de negocio.
- [ ] Diseñar y aprobar el modelo de datos.
- [ ] Implementar el módulo.
- [ ] Construir su interfaz.
- [ ] Crear pruebas y documentación.

### Criterio de salida

Módulo MAQUINARIA implementado, probado y documentado.

## 6. Fases posteriores — Sujetos a aprobación

No se desarrollarán antes de completar las fases anteriores.

1. Gestión de viajes de volquetas.
2. Frentes de trabajo y configuración de turnos.
3. Tarifas históricas y cálculo de costos.
4. Pétreos y movimientos de materiales.
5. Volúmenes.
6. Análisis multidimensional y reportes.
7. Integración de inteligencia artificial.
8. Integración mediante MCP.
9. Preparación para uso simultáneo de varios usuarios.

El orden y alcance de estas fases deberán aprobarse y registrarse en el historial de decisiones.

## 7. Registro de avance

Al completar cada actividad se deberá registrar:

- Fecha.
- Fase y actividad.
- Descripción del trabajo realizado.
- Archivos creados o modificados.
- Pruebas ejecutadas y resultados.
- Decisiones tomadas.
- Problemas encontrados.
- Pendientes y riesgos.
- Estado real de la actividad.

Los estados permitidos serán:

- Pendiente.
- En desarrollo.
- En revisión.
- Completada.
- Bloqueada.

Una actividad solo podrá marcarse como completada cuando exista evidencia verificable.

## 8. Estado de referencia

La estructura inicial del proyecto y el entorno de desarrollo están preparados.

La siguiente actividad es completar el análisis del Excel original y cerrar los pendientes funcionales de VOLQUETAS. Después se diseñará y aprobará el modelo de datos.

**No comenzar la implementación de pantallas ni de módulos futuros antes de completar y aprobar las etapas que los preceden.**