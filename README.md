# REGISTRO

**Sistema de gestión, registro y análisis de operaciones de volquetas, maquinaria, pétreos y costos.**

> Este README es el documento maestro de continuidad del proyecto. Su propósito es que cualquier persona o asistente de inteligencia artificial pueda leerlo, comprender las decisiones tomadas y continuar el desarrollo sin depender del historial de una conversación.

**Estado del proyecto:** análisis y diseño inicial. Todavía no se ha comenzado a implementar la aplicación ni se ha creado el esquema definitivo de la base de datos.

---

## 1. Objetivo del proyecto

Desarrollar una aplicación de escritorio para Windows que sustituya progresivamente el uso de Excel como sistema principal de registro y análisis de operaciones.

La aplicación debe permitir:

- Registrar y consultar viajes de volquetas.
- Administrar volquetas, propietarios, empresas, capacidades y placas.
- Registrar horas de maquinaria, horómetros, operadores, anotadores y ubicaciones.
- Registrar movimientos de pétreos y volúmenes.
- Administrar frentes de trabajo y sus actividades.
- Administrar tarifas de transporte y maquinaria, conservando su historial.
- Analizar la información con filtros, agrupaciones, indicadores y reportes, de forma comparable o superior a las relaciones y tablas dinámicas de Excel Power Pivot.
- Exportar resultados a Excel y, cuando corresponda, PDF.
- Incorporar un chat interno con inteligencia artificial que consulte la información mediante herramientas controladas y MCP.

El sistema debe diseñarse para crecer durante años y permitir incorporar nuevos módulos sin tener que reconstruir toda la aplicación.

## 2. Contexto operativo y forma actual de trabajo

Actualmente la información se administra en un libro Excel con varias hojas y tablas. El usuario relaciona las bases mediante Power Pivot y construye tablas dinámicas para responder preguntas como:

- ¿Cuántos viajes realizó cada volqueta durante un mes?
- ¿Cuánto costaron los viajes en un frente determinado durante un período?
- ¿Qué propietario o empresa realizó más viajes?
- ¿Cuántas horas trabajó cada máquina?
- ¿Cuáles fueron los costos por frente, actividad, volqueta o maquinaria?

### 2.1 Estructura actual de los registros de viajes

En la hoja de viajes, cada fila representa una combinación de **fecha y volqueta**. Las columnas restantes representan el total de viajes realizados en cada frente/actividad y turno.

Ejemplo conceptual:

| Fecha | Número de volqueta | Banda 4 día | Banda 4 noche | Banda 6 día | Banda 6 noche |
|---|---:|---:|---:|---:|---:|
| 01/01/2026 | 23 | 45 | 12 | 20 | 15 |

Los valores de las columnas de actividad son cantidades totales de viajes para esa volqueta, fecha, frente y turno; no son necesariamente registros individuales de cada viaje.

**Decisión de diseño:** la interfaz puede presentar una cuadrícula similar a Excel, pero la base de datos debe almacenar los movimientos en formato normalizado. Cada combinación fecha + volqueta + frente/actividad + turno se representará como un registro de cantidad de viajes. Así, agregar un frente nuevo no exige agregar columnas físicas a SQLite ni cambiar el esquema.

### 2.2 Frentes nuevos

En el futuro pueden aparecer nuevos frentes. El usuario debe poder crearlos desde el propio programa. Para cada frente se configurarán las modalidades/turnos que correspondan (por ejemplo, día y noche). Los formularios de ingreso deben cargar dinámicamente los frentes y turnos activos.

No todos los registros actuales necesariamente tienen la misma estructura ni todos los frentes deben asumirse con los mismos turnos. Esto debe verificarse al analizar el libro fuente y confirmarse con el usuario.

## 3. Decisiones confirmadas por el usuario

1. **Aplicación:** aplicación de escritorio para Windows, inicialmente utilizada por una sola persona.
2. **Escalabilidad:** debe quedar preparada para que en el futuro varias personas utilicen el sistema desde distintos computadores.
3. **Tecnologías deseadas:** Python, PySide6 y SQLite como punto de partida.
4. **Datos históricos:** importar desde el libro Excel existente, que contiene diferentes hojas.
5. **Datos nuevos:** una vez que el programa esté implementado, los nuevos registros se ingresarán desde la aplicación, no directamente en Excel.
6. **IA:** el usuario desea un chat interno conectado a un modelo como ChatGPT o DeepSeek. La arquitectura debe permitir cambiar de proveedor.
7. **MCP:** se desea utilizar Model Context Protocol para exponer herramientas seguras que permitan a la IA consultar y analizar la base de datos y solicitar la generación de archivos Excel.
8. **Análisis:** se desea mantener y ampliar la flexibilidad de Excel/Power Pivot para hacer análisis por dimensiones y medidas.

## 4. Tarifas de viajes de volquetas

El usuario indicó que el precio de los viajes depende de:

- El frente o tipo de servicio.
- La capacidad de la volqueta en m³.

No se indicó que la tarifa dependa de la identidad individual de la volqueta. Por ello, la primera hipótesis de modelado es que cada volqueta tiene una capacidad registrada en su ficha y el sistema determina la tarifa correspondiente al frente/servicio y capacidad.

Fórmula básica:

`costo = cantidad_de_viajes × tarifa_vigente`

**Importante:** el usuario escribió como ejemplo: “12 m³ en B4 vale 8 y 12 m³ en B4 vale 12 y 15 m³ en Desalojo vale 15”. El segundo “B4” parece posiblemente un error de escritura (quizá B6), pero no debe corregirse por suposición. Confirmar con el usuario antes de establecer tarifas de ejemplo.

La hoja `Precio volquetas` del archivo recibido contiene encabezados de tarifa por frente/servicio y capacidad, entre ellos B3, B5, Desalojo M.Norte, B4, B6, Desalojo y Arcilla, con capacidades de 12, 15 y/o 20 m³ según la columna. También contiene una columna Fecha y valores por fecha. Esto sugiere que las tarifas pueden variar con el tiempo.

**Requisito:** conservar vigencias o fechas históricas de tarifas para que los costos históricos utilicen el precio que correspondía en la fecha del servicio, no necesariamente el precio actual. Debe investigarse si existen tarifas para todos los frentes y cómo se aplican a los registros antiguos.

## 5. Archivo Excel fuente recibido

Se recibió en la conversación el archivo:

`1. REGISTROS v2.xlsb`

Es un libro binario de Excel (`.xlsb`). El archivo está disponible como adjunto en la conversación original, pero **no se ha confirmado que esté cargado en este repositorio de GitHub**. No incluir datos reales en un repositorio público. Antes de subir el archivo fuente, comprobar si el repositorio es privado o generar una copia anonimizada.

### 5.1 Hojas identificadas

La lectura del libro identificó estas 12 hojas (se conservan los nombres tal como aparecen):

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

### 5.2 Observaciones preliminares por hoja

Estas observaciones proceden de la inspección de encabezados y primeras filas. No constituyen todavía una auditoría completa de todos los registros, fórmulas, rangos, tablas dinámicas, nombres definidos o relaciones del libro.

- **`REGISTRO VOLQUETAS`:** contiene Fecha, `#` (identificador/número de volqueta) y columnas para múltiples frentes/actividades y turnos. Los encabezados incluyen registros históricos como Banda 5 y Banda 3, además de Banda 4, Banda 6, Desalojo, Arcilla, Roca, Desalojo VTM, Desalojo Quimi, Desalojo Z1 Quimi, Zona 9, Zona 9 Curigem y Zona 8. No descartar frentes históricos aunque no sean los principales actuales.
- **`CONSOLIDAR VIAJES VOLQ`:** hoja auxiliar de consolidación; contiene abreviaturas como B4D, B4N, B6D, B6N, DD, DN, AD, AN, RD, RN, DVTD, DVTN, DQD, DQN, DZ1QD, DZ1QN, Z9 D, Z9N, Z9 CURI, Z8D y Z8N.
- **`VOLQUETAS`:** catálogo de volquetas con campos como número, empresa, capacidad, volumen real, placa, propietario, conductor, estatus, RUC, socio/subcontratado, empresa de transporte, datos de autorización ANT, contratos y mecanismos de tarifa. Se observaron identificadores decimales como `1.1`, `1.2`, `2.1`, etc. No asumir que son números decimales ordinarios: investigar su significado y cómo se relacionan con el campo `#` de `REGISTRO VOLQUETAS`.
- **`REGISTRO MAQUINARIA`:** contiene FECHA, Maquina, Tipo, inicio/fin mañana, inicio/fin tarde, inicio/fin noche, inicio/fin madrugada, HT2, Ubicación, ANOTADOR, OBSERVACION y NOMBRE DEL OPERADOR.
- **`CONSOLIDAR MAQUINARIA`:** hoja auxiliar con datos de máquinas, horas H1–H8, frente de trabajo, anotador, observaciones y operador.
- **`MAQUINARIA`:** catálogo con número, propietario, categoría, serie, operador, máquina, uso, celular y contacto.
- **`Hoja3`:** contiene estructuras auxiliares relacionadas con datos de maquinaria, horas H1–H8, frentes y anotadores. Analizar antes de decidir si esos datos son necesarios en la migración.
- **`PÉTREOS DRT`:** contiene campos como Fecha, AFE, Material, Viajes, Cantidad (m3), Mina, CODIGO NC, VALE y Nº CODIGO.
- **`VOLUMEN TONELADA`:** contiene Fecha y columnas de volumen por bandas (en las primeras filas se observan Banda 6 y Banda 5).
- **`FRENTES DE TRABAJO`:** catálogo/listado de proyectos o frentes. Revisar todas las filas y determinar si hay categorías o jerarquías.
- **`Precios`:** contiene Categoria y Precio; parece corresponder a tarifas de maquinaria por categoría, pero confirmar su semántica y vigencia.
- **`Precio volquetas`:** contiene Fecha y columnas de tarifas por frente/servicio y capacidad. Investigar si cada fila representa el cuadro de tarifas vigente desde esa fecha, una tarifa diaria u otra regla.

### 5.3 Limitaciones de la revisión actual

- Se identificaron los nombres de las 12 hojas y se leyeron encabezados y muestras de filas.
- No se ha completado el conteo exacto de registros por hoja.
- No se ha completado la revisión de todas las filas ni la detección de duplicados.
- No se han inspeccionado exhaustivamente fórmulas, tablas, relaciones de Power Pivot, consultas Power Query, tablas dinámicas, macros ni nombres definidos.
- La cifra de aproximadamente 151.600 filas mencionada durante la conversación no está verificada en este documento y no debe tratarse como un conteo confirmado.
- La migración no ha comenzado y no existe aún una base SQLite.

## 6. Arquitectura tecnológica propuesta

La arquitectura es una propuesta inicial, pendiente de diseño técnico detallado:

| Capa | Tecnología propuesta | Responsabilidad |
|---|---|---|
| Interfaz de escritorio | PySide6 | Ventanas, formularios, tablas, navegación y chat interno. |
| Lenguaje | Python | Lógica de aplicación y servicios. |
| Base inicial | SQLite | Persistencia local para la primera versión. |
| Acceso a datos | SQLAlchemy | Modelos y acceso desacoplado a la base. |
| Migraciones | Alembic | Evolución controlada del esquema. |
| Análisis | Pandas (si resulta conveniente) | Procesamiento y análisis tabular. |
| Excel | openpyxl / XlsxWriter | Lectura y generación de archivos Excel; evaluar compatibilidad con `.xlsb` para importación. |
| IA | Adaptadores de proveedores | Conexión intercambiable con OpenAI, DeepSeek u otros. |
| Herramientas IA | MCP | Exponer consultas y operaciones autorizadas al asistente. |
| Pruebas | pytest | Pruebas unitarias e integración. |

### 6.1 Preparación multiusuario

La primera versión funcionará localmente con SQLite y un usuario. No se debe asumir que SQLite compartido en una carpeta de red sea la solución multiusuario futura.

La aplicación debe separar:

- Interfaz gráfica.
- Servicios y reglas de negocio.
- Repositorios/acceso a datos.
- Modelos de dominio.
- Integraciones externas (IA/MCP, importación y exportación).

Cuando se necesite uso simultáneo desde varios computadores, evaluar una arquitectura cliente-servidor con API y PostgreSQL. La migración futura debe ser posible sin rehacer la interfaz ni las reglas de negocio.

## 7. Diseño preliminar de entidades

La lista siguiente es una hipótesis para iniciar el modelado, no un esquema aprobado ni definitivo:

- `volquetas`
- `propietarios`
- `empresas_transporte`
- `conductores` u `operadores`
- `frentes`
- `turnos` o configuración de turnos por frente
- `viajes` (fecha, volqueta, frente/actividad, turno, cantidad)
- `maquinaria`
- `horas_maquina`
- `materiales`
- `movimientos_petreos`
- `volumenes_banda`
- `tarifas_viajes` (frente/servicio, capacidad, precio, vigencia)
- `tarifas_maquinaria` (categoría, precio, vigencia)
- `usuarios`
- `historial_cambios` / auditoría

Revisar si se necesitan entidades adicionales para AFE, mina, códigos NC, vales, contratos, permisos ANT, subcontratistas, anotadores, ubicaciones y proyectos.

**Regla de diseño:** no crear una columna SQL por cada frente. Los frentes y turnos son datos configurables relacionados con los registros de viajes.

## 8. Asistente de IA y MCP

El usuario desea un chat integrado en la aplicación. El asistente debe poder interpretar solicitudes en lenguaje natural, utilizar herramientas autorizadas y generar archivos Excel personalizados.

Ejemplo de solicitud futura:

> Calcula cuánto costaron los viajes de volquetas en el frente X durante noviembre de 2026. Agrupa por placa y propietario e incluye número de viajes, tarifa aplicada, costo total y costo promedio por viaje. Genera un Excel.

Flujo previsto:

1. La IA interpreta la solicitud y solicita aclaraciones cuando falten datos.
2. Identifica las dimensiones y métricas necesarias.
3. Invoca herramientas MCP del sistema.
4. Las consultas se ejecutan con parámetros y validaciones.
5. Las reglas de negocio y cálculos monetarios se ejecutan en código determinista y comprobable.
6. La IA explica los resultados y solicita la generación del archivo.
7. El módulo de reportes genera el Excel y lo devuelve al usuario.

Herramientas MCP potenciales (nombres ilustrativos):

- `consultar_viajes`
- `consultar_maquinaria`
- `consultar_horas_maquina`
- `consultar_tarifas`
- `calcular_costos`
- `analizar_volquetas`
- `generar_excel`
- `generar_reporte`

**Seguridad obligatoria:**

- No permitir que el modelo ejecute SQL arbitrario sin controles.
- Priorizar herramientas de consulta tipadas y parámetros validados.
- Consultas de solo lectura por defecto.
- Separar permisos de lectura, escritura y exportación.
- No permitir que la IA cambie registros, tarifas o catálogos sin autorización explícita del usuario.
- Registrar consultas y acciones relevantes.
- No enviar toda la base de datos al proveedor de IA; enviar únicamente los datos necesarios para la solicitud.
- Proteger claves API y credenciales; nunca guardarlas en el repositorio.

**Costos de IA:** ChatGPT gratuito y una suscripción ChatGPT no implican acceso gratuito a la API. La conexión a OpenAI API o DeepSeek API puede generar costos por consumo y debe configurarse con credenciales propias. Diseñar adaptadores para cambiar de proveedor sin modificar el resto del programa.

## 9. Módulos funcionales previstos

1. Inicio / panel de indicadores.
2. Viajes de volquetas.
3. Catálogo de volquetas.
4. Propietarios y empresas.
5. Frentes y proyectos.
6. Tarifas de viajes.
7. Maquinaria.
8. Horas de maquinaria.
9. Tarifas de maquinaria.
10. Pétreos y materiales.
11. Volúmenes por banda.
12. Análisis multidimensional.
13. Reportes y exportación a Excel/PDF.
14. Asistente IA / MCP.
15. Usuarios, permisos, configuración y respaldos.

## 10. Plan de desarrollo

### Fase 0 — Análisis del libro Excel (pendiente)

- Inspeccionar exhaustivamente las 12 hojas.
- Determinar encabezados reales, filas de datos, tipos, formatos, fórmulas y tablas.
- Establecer el significado de los identificadores decimales de volquetas.
- Comprender la relación entre registros y catálogos.
- Analizar la estructura temporal de tarifas.
- Identificar duplicados, valores faltantes y excepciones.
- Documentar reglas de negocio con el usuario.

### Fase 1 — Modelo de datos

- Diseñar el diagrama entidad-relación.
- Definir claves primarias y foráneas.
- Definir restricciones e índices.
- Definir estrategia de historial y auditoría.
- Aprobar el modelo con el usuario antes de implementarlo.

### Fase 2 — Base de datos y migración

- Crear modelos y migraciones.
- Construir importador para el libro `.xlsb` y otros formatos que se acuerden.
- Crear validaciones, vista previa y reporte de errores.
- Evitar duplicados y permitir reanudar importaciones de forma segura.
- Comparar conteos y totales entre Excel y SQLite.
- Nunca modificar el archivo original.

### Fase 3 — Aplicación PySide6

- Crear ventana principal y navegación.
- Crear catálogos y formularios de registro.
- Crear cuadrícula dinámica de viajes.
- Implementar búsqueda, edición, validación y auditoría.

### Fase 4 — Motor de análisis y reportes

- Consultas y filtros combinables.
- Agrupaciones por fecha, volqueta, propietario, frente, turno, material y maquinaria.
- Medidas de viajes, horas y costos.
- Exportación flexible a Excel y PDF.

### Fase 5 — IA y MCP

- Crear adaptadores de proveedores IA.
- Diseñar servidor MCP y herramientas.
- Incorporar chat interno.
- Añadir controles, permisos, límites de consumo y trazabilidad.
- Generar Excel a partir de instrucciones en lenguaje natural.

### Fase 6 — Preparación multiusuario

- Diseñar API y autenticación.
- Evaluar migración a PostgreSQL.
- Implementar roles, permisos, concurrencia, copias de seguridad y despliegue.

## 11. Reglas de trabajo para cualquier asistente de IA que continúe el proyecto

1. Leer este README completo antes de proponer cambios o escribir código.
2. Este documento es el punto de continuidad del proyecto, pero las decisiones deben contrastarse con el código y los archivos reales del repositorio cuando existan.
3. No afirmar que se ha inspeccionado una hoja, fórmula, relación o registro si no se ha leído realmente.
4. No inventar nombres de campos, reglas de tarifas, capacidades, relaciones ni reglas comerciales.
5. Distinguir siempre entre: **confirmado por el usuario**, **observado en el Excel**, **hipótesis de diseño** y **pendiente de confirmar**.
6. No comenzar a programar el esquema definitivo antes de terminar el análisis de las hojas y validar las reglas de negocio.
7. No cambiar la estructura horizontal visible de ingreso si ello perjudica la facilidad de uso; puede conservarse una cuadrícula en la interfaz aunque el almacenamiento sea normalizado.
8. No crear columnas físicas por cada frente en la base de datos.
9. Mantener las tarifas históricas y calcular costos usando la tarifa aplicable a la fecha del movimiento.
10. Mantener la lógica de negocio independiente de PySide6 y del proveedor de IA.
11. Mantener pruebas automatizadas para importación, cálculos, consultas y migraciones.
12. No almacenar contraseñas, tokens ni claves API en GitHub.
13. No subir información comercial o personal real a un repositorio público. Usar datos de prueba anonimizados.
14. Antes de cambios grandes, explicar el plan y trabajar en incrementos pequeños y verificables.
15. Actualizar este README cuando se aprueben decisiones importantes, cambie el estado del proyecto o se complete una fase.

## 12. Punto exacto de continuidad: dónde estamos

**Estado a 10 de diciembre de 2026:**

- El repositorio GitHub `https://github.com/jlsf9231/REGISTRO` fue revisado y estaba vacío en el momento de la inspección.
- El usuario explicó el objetivo, el funcionamiento de los registros de viajes, el esquema de tarifas, el proceso de importación histórica, la intención de uso futuro multiusuario y el chat interno con IA.
- Se recibió y se inspeccionó preliminarmente `1. REGISTROS v2.xlsb`.
- Se identificaron 12 hojas y algunos encabezados y ejemplos de filas.
- No existe todavía código fuente, estructura de carpetas, esquema SQLite, migración ni aplicación.
- No se ha subido ni confirmado el libro Excel en GitHub.
- No se ha completado la auditoría del libro.

### Próxima tarea obligatoria

**Continuar con la Fase 0: análisis detallado del archivo `1. REGISTROS v2.xlsb`.**

En particular:

1. Analizar las 12 hojas, identificando rangos reales de datos, encabezados, filas vacías, fórmulas y tablas.
2. Investigar la relación entre `REGISTRO VOLQUETAS` y `VOLQUETAS`, especialmente los identificadores como `1.1` y `1.2`.
3. Analizar `Precio volquetas` para determinar la vigencia y aplicación de tarifas por frente y capacidad.
4. Analizar `REGISTRO MAQUINARIA`, `MAQUINARIA`, `CONSOLIDAR MAQUINARIA` y `Hoja3` para comprender la lógica de horas.
5. Elaborar un diccionario de datos y un diagrama entidad-relación propuesto.
6. Presentar dudas concretas al usuario y aprobar el modelo antes de crear tablas definitivas.

### Mensaje para iniciar una nueva sesión con cualquier IA

Copia y pega este mensaje después de abrir el repositorio:

> Estamos desarrollando el proyecto REGISTRO. Lee primero el README.md completo del repositorio. Este documento contiene el objetivo, las decisiones confirmadas, la arquitectura propuesta, las observaciones del Excel y el punto exacto en el que nos encontramos. Continúa desde la sección “Punto exacto de continuidad: dónde estamos”. La próxima tarea es completar la Fase 0: analizar detalladamente el libro Excel fuente y documentar sus hojas, relaciones, reglas de negocio y tarifas. No empieces a programar todavía el esquema definitivo. Distingue lo confirmado de las hipótesis y pregunta antes de asumir reglas que no estén documentadas.

---

## 13. Privacidad y archivos de datos

El repositorio debe contener código, documentación y datos sintéticos de prueba. El libro original puede incluir placas, nombres, RUC, contratos, precios y otra información comercial o personal. No debe publicarse en un repositorio público. Mantener los archivos reales fuera del repositorio y añadir reglas apropiadas a `.gitignore`.
