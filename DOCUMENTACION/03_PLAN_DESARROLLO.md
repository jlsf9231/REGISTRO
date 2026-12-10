# 03 — Plan de desarrollo

**Estado al 10-12-2026:** diseño inicial. No declarar una fase terminada sin evidencia verificable en archivos, pruebas o resultados.

## Principios

- Construir en incrementos pequeños.
- Explicar cada paso antes de pedir al usuario que lo ejecute.
- No asumir conocimientos previos de programación.
- No saltar a fases posteriores sin cerrar las anteriores.
- Mantener documentación y código sincronizados.
- El usuario aprueba decisiones funcionales y cambios de alcance.

## Fase 0 — Análisis del Excel y reglas para VOLQUETAS

**Prioridad actual.**

- [ ] Confirmar el archivo fuente exacto y mantenerlo intacto.
- [ ] Analizar hoja `VOLQUETAS` en detalle: encabezados, rangos, tipos, filas vacías, duplicados y excepciones.
- [ ] Analizar la relación de sus registros con `REGISTRO VOLQUETAS`, sin implementar todavía el módulo de viajes.
- [ ] Investigar identificadores como `1.1`, `1.2` y su significado.
- [ ] Identificar campos que forman identidad, versión y datos complementarios.
- [ ] Definir validaciones de empresa + placa y número interno.
- [ ] Definir flujo de alta, edición, versión, anulación y reincorporación.
- [ ] Definir roles y auditoría.
- [ ] Documentar preguntas y obtener aprobación.

**Criterio de salida:** reglas y campos del módulo VOLQUETAS suficientemente definidos y aprobados.

## Fase 1 — Modelo de datos de VOLQUETAS

- [ ] Elaborar diagrama entidad-relación.
- [ ] Definir tablas, claves, relaciones, restricciones e índices.
- [ ] Definir estrategia de versiones, vigencia y auditoría.
- [ ] Definir autenticación y permisos iniciales.
- [ ] Revisar escenarios normales y excepcionales.
- [ ] Aprobar el modelo antes de implementarlo.

**Criterio de salida:** modelo documentado, revisado y aprobado.

## Fase 2 — Implementación del módulo VOLQUETAS

- [ ] Preparar entorno y estructura del proyecto.
- [ ] Configurar base de datos y migraciones.
- [ ] Implementar autenticación y roles.
- [ ] Implementar altas y búsqueda.
- [ ] Implementar validaciones de identidad.
- [ ] Implementar versionado y consultas históricas.
- [ ] Implementar datos complementarios y bitácora.
- [ ] Implementar anulación y reincorporación controlada.
- [ ] Construir interfaz PySide6.
- [ ] Añadir pruebas automatizadas y manuales.

**Criterio de salida:** flujos aprobados funcionando y pruebas relevantes satisfactorias.

## Fase 3 — Módulo MAQUINARIA

- [ ] Analizar en detalle `MAQUINARIA`, `REGISTRO MAQUINARIA`, `CONSOLIDAR MAQUINARIA` y `Hoja3`.
- [ ] Documentar campos, identificadores, horas, operadores, anotadores y ubicaciones.
- [ ] Aprobar modelo.
- [ ] Implementar módulo y pruebas.

## Fases posteriores — sujetas a aprobación

1. Viajes de volquetas.
2. Frentes y configuración de turnos.
3. Tarifas históricas y cálculo de costos.
4. Pétreos y movimientos de materiales.
5. Volúmenes.
6. Análisis multidimensional y reportes.
7. IA integrada y MCP.
8. Preparación para uso multiusuario simultáneo.

El orden y alcance de estas etapas pueden ajustarse solo mediante una decisión documentada.

## Registro de avance

Al cerrar cada tarea, actualizar:
- fecha;
- alcance;
- archivos modificados;
- pruebas ejecutadas y resultados;
- decisiones tomadas;
- pendientes y riesgos.

No marcar una tarea como terminada solo porque se haya propuesto o explicado.
