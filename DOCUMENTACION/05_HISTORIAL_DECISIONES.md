# 05 — HISTORIAL DE DECISIONES DE REGISTRO

**Proyecto:** REGISTRO  
**Última actualización:** 2026-12-10  
**Propósito:** conservar las decisiones funcionales y técnicas aprobadas por el usuario, incluyendo las decisiones reemplazadas, para garantizar la continuidad del proyecto.

## 1. Reglas para mantener este historial

1. Las decisiones confirmadas no deben modificarse silenciosamente.
2. Si una decisión cambia, se agrega una nueva entrada que indique qué decisión anterior reemplaza.
3. Las decisiones reemplazadas se conservan como antecedentes históricos, pero no deben utilizarse para implementar el sistema.
4. Los documentos de reglas de negocio y diccionario de datos deben reflejar siempre las decisiones vigentes.
5. Ninguna inteligencia artificial o programador debe interpretar una decisión reemplazada como una regla actual.
6. Cuando exista una contradicción, prevalece la decisión confirmada más reciente del usuario.
7. No convertir decisiones pendientes en reglas aprobadas mediante suposiciones.

## 2. Decisiones vigentes

### 2026-12-10 — Identidad definitiva de una incorporación de volqueta

- **Pregunta o problema:** cómo identificar de manera inequívoca una incorporación de volqueta.
- **Decisión del usuario:** la combinación EMPRESA + PLACA + NÚMERO INTERNO + CAPACIDAD identifica una incorporación independiente.
- **Regla:** si cambia cualquiera de esos cuatro campos, se crea una nueva incorporación.
- **Aclaración:** un cambio de capacidad también genera una nueva incorporación, no una versión.
- **Aclaración:** la placa por sí sola no identifica una incorporación.
- **Aclaración:** el número interno tampoco es único globalmente.
- **Ejemplos confirmados:**
  - ARFACUS + XXX + 8 + 12 m³.
  - ARFACUS + XXX + 201 + 12 m³.
  - ARFACUS + YYY + 8 + 12 m³.
- **Resultado:** los tres ejemplos representan incorporaciones independientes.
- **Impacto:** viajes, historiales, documentos y cálculos deben permanecer asociados a la incorporación correcta.
- **Estado:** CONFIRMADO Y VIGENTE.

### 2026-12-10 — Regreso de una volqueta con la misma identidad

- **Pregunta o problema:** cómo tratar una volqueta que deja de trabajar para una empresa y posteriormente regresa.
- **Decisión del usuario:** si regresa con exactamente la misma empresa, placa, número interno y capacidad, se continúa utilizando la incorporación existente.
- **Aclaración:** no crear automáticamente una incorporación nueva por el simple hecho de que no existan viajes durante un período.
- **Aclaración:** la ausencia de viajes no demuestra una salida definitiva, avería o inactividad.
- **Impacto:** conservar la información y el historial de la incorporación original.
- **Estado:** CONFIRMADO Y VIGENTE.

### 2026-12-10 — Clasificación definitiva de datos versionables

- **Pregunta o problema:** determinar qué modificaciones generan versiones históricas.
- **Decisión del usuario:** generan una nueva versión:
  - Nombre del propietario.
  - RUC del propietario.
  - Nombre de la empresa transportista.
  - RUC de la empresa transportista.
  - Autorización ANT.
  - Número de resolución ANT.
  - Fecha de emisión.
  - Fecha de vencimiento.
  - Ámbito geográfico autorizado.
  - Número de certificado de operación del vehículo.
- **Impacto:** conservar los valores anteriores y permitir reconstruir la información vigente en cualquier fecha.
- **Estado:** CONFIRMADO Y VIGENTE.

### 2026-12-10 — Datos complementarios sin versionado

- **Pregunta o problema:** determinar qué cambios pueden realizarse sin crear una versión completa.
- **Decisión del usuario:** los siguientes datos pueden modificarse directamente:
  - Volumen real.
  - Socio / Subcontratado.
  - Verificaciones de matrícula.
- **Condición:** todas las modificaciones deben quedar registradas en la bitácora con usuario, fecha y hora, campo, valor anterior y valor nuevo.
- **Estado:** CONFIRMADO Y VIGENTE.

### 2026-12-10 — Fechas de creación y vigencia

- **Pregunta o problema:** diferenciar las fechas históricas de las fechas de registro en REGISTRO.
- **Decisión del usuario:**
  - La fecha de creación original del Excel se conserva.
  - Para la importación inicial, esa fecha también será la vigencia inicial.
  - La fecha y hora de importación a REGISTRO se almacenan por separado y automáticamente.
- **Aclaración:** las fechas de creación y vigencia son conceptos diferentes aunque inicialmente coincidan.
- **Estado:** CONFIRMADO Y VIGENTE.

### 2026-12-10 — Fechas de versiones y correcciones retroactivas

- **Pregunta o problema:** cómo registrar versiones con vigencias históricas.
- **Decisión del usuario:**
  - Fecha y hora de creación de la versión automáticas.
  - Fecha de inicio de vigencia introducida manualmente.
  - Se permiten fechas retroactivas.
  - La finalización de la versión anterior se calcula automáticamente como el día anterior al inicio de la siguiente.
- **Correcciones:** si se modifica retroactivamente una fecha de inicio:
  - Se recalculan los períodos de vigencia.
  - Se actualizan los cálculos históricos que dependan de las versiones.
  - No se modifican los datos originales de los viajes.
  - Se registra la corrección en la bitácora, incluyendo valor anterior, valor nuevo, usuario, fecha, hora y motivo.
- **Ejemplo:** si la segunda versión debía iniciar el 15 de marzo y se corrige al 18 de marzo, la primera versión tendrá vigencia hasta el 17 de marzo.
- **Estado:** CONFIRMADO Y VIGENTE.

### 2026-12-10 — Documentos de respaldo opcionales

- **Pregunta o problema:** si una nueva versión puede guardarse sin adjuntar un documento.
- **Decisión del usuario:** el respaldo documental no será obligatorio.
- **Condición:** si no se proporciona documento, se permitirá guardar la versión y se registrará en la bitácora que no se adjuntó respaldo.
- **Si existe documento:** debe poder asociarse a la versión correspondiente.
- **Estado:** CONFIRMADO Y VIGENTE.

### 2026-12-10 — Contratos independientes

- **Pregunta o problema:** cómo conservar el historial de contratos.
- **Decisión del usuario:** los contratos son registros independientes relacionados con la incorporación y las partes involucradas.
- **Regla:** renovar, reemplazar o terminar un contrato no genera una versión completa de la volqueta.
- **Fechas diferenciadas:**
  - Fecha indicada en el contrato.
  - Fecha real de firma.
  - Vigencia desde.
  - Vigencia hasta.
- **Aclaración:** las tarifas y precios contractuales se abordarán en un módulo posterior.
- **Estado:** CONFIRMADO Y VIGENTE.

### 2026-12-10 — Certificados de pesos y medidas independientes

- **Pregunta o problema:** cómo conservar renovaciones de certificados de pesos y medidas.
- **Decisión del usuario:** cada certificado será un registro documental independiente con sus propias fechas de vigencia e historial.
- **Regla:** renovar un certificado no crea una versión completa de la volqueta.
- **Estado:** CONFIRMADO Y VIGENTE.

### 2026-12-10 — Anulación y conservación de registros

- **Decisión del usuario:**
  - No eliminar físicamente registros.
  - Para anular se requiere un motivo.
  - Registrar usuario, fecha y hora.
  - Una incorporación anulada no puede seleccionarse para nuevas operaciones.
  - No se permite reactivarla mediante una simple modificación.
- **Aclaración:** el procedimiento específico para reincorporar una incorporación previamente anulada debe definirse antes de implementar esa funcionalidad.
- **Estado:** CONFIRMADO, con procedimiento especial pendiente.

### 2026-12-10 — Usuarios y seguridad

- **Decisión del usuario:**
  - Inicio de sesión obligatorio incluso en uso local.
  - Cada persona tendrá su propia cuenta.
  - Administrador puede crear y desactivar usuarios, administrar permisos y ejecutar funciones operativas.
  - Usuario normal puede realizar funciones operativas, crear versiones y anular registros, pero no administrar usuarios ni permisos.
  - Las contraseñas se almacenan mediante hash seguro.
  - El administrador puede restablecer contraseñas y asignar una temporal.
  - El usuario debe cambiar la contraseña temporal en el siguiente ingreso.
  - Registrar quién restableció la contraseña y cuándo.
- **Bitácora:** permanente y de solo lectura, incluso para el administrador.
- **Pendiente:** determinar si el usuario normal puede consultar la bitácora.
- **Estado:** CONFIRMADO, con permiso de consulta pendiente.

### 2026-12-10 — Orden de desarrollo

- **Decisión del usuario:** desarrollar primero VOLQUETAS y completar este bloque antes de avanzar a MAQUINARIA.
- **Aclaración:** no adelantar viajes, turnos, tarifas ni otros módulos antes de completar el primer bloque.
- **Estado:** CONFIRMADO Y VIGENTE.

### 2026-12-10 — Arquitectura y continuidad del proyecto

- **Decisión:** mantener la documentación en archivos Markdown dentro de `DOCUMENTACION/`.
- **Objetivo:** permitir que otra inteligencia artificial o programador pueda continuar el proyecto leyendo los documentos y verificando el código real.
- **Decisión:** no diseñar el esquema definitivo de base de datos sin completar primero el análisis y la aprobación del modelo.
- **Estado:** CONFIRMADO Y VIGENTE.

## 3. Decisiones anteriores reemplazadas

Esta sección conserva los antecedentes para evitar que se vuelvan a utilizar reglas que ya no están vigentes.

### 3.1. Identidad anterior: empresa + placa

- **Decisión anterior:** identificar una incorporación mediante empresa + placa.
- **Cambio:** reemplazada el 2026-12-10.
- **Regla actual:** empresa + placa + número interno + capacidad.
- **Estado anterior:** REEMPLAZADO. No utilizar para implementar.

### 3.2. Número interno y capacidad como datos versionables

- **Decisión anterior:** se había considerado que los cambios de número interno o capacidad generaban versiones históricas.
- **Cambio:** reemplazada el 2026-12-10.
- **Regla actual:** cambiar número interno o capacidad genera una nueva incorporación independiente.
- **Estado anterior:** REEMPLAZADO. No utilizar para implementar.

### 3.3. Número interno como criterio de unicidad

- **Decisión anterior:** se consideraron restricciones de unicidad del número interno dentro de una empresa.
- **Cambio:** la regla definitiva de identidad incorpora cuatro campos.
- **Regla actual:** no utilizar el número interno aisladamente para identificar una incorporación.
- **Estado anterior:** REEMPLAZADO en todo lo que contradiga la identidad de cuatro campos.

## 4. Decisiones pendientes

Las siguientes decisiones no deben considerarse aprobadas:

1. Permisos exactos del usuario normal para consultar la bitácora.
2. Procedimiento detallado para reincorporar una incorporación previamente anulada.
3. Tratamiento de identificadores históricos del Excel, incluidos valores decimales como 1.1 y 1.2, si aparecen en los archivos originales.
4. Tratamiento del campo CONDUCTOR observado en algunas fuentes.
5. Normalización definitiva de empresas, propietarios y transportistas.
6. Política definitiva de almacenamiento y respaldo de documentos.
7. Validaciones para fechas y datos incompletos o inconsistentes.
8. Otros campos que se identifiquen durante el análisis de las fuentes Excel.

Una decisión pendiente solo podrá pasar a confirmada cuando el usuario la apruebe expresamente.

## 5. Plantilla para registrar decisiones futuras

### AAAA-MM-DD — Título de la decisión

- **Pregunta o problema:**
- **Opciones consideradas:**
- **Decisión del usuario:**
- **Motivo indicado por el usuario:**
- **Decisión anterior reemplazada (si aplica):**
- **Documentos afectados:**
- **Impacto en código y datos:**
- **Estado:** CONFIRMADO / PENDIENTE / REEMPLAZADO.

---

## 6. Instrucción obligatoria para continuar el desarrollo

Antes de implementar cualquier funcionalidad:

1. Leer `README.md`.
2. Leer `01_REGLAS_NEGOCIO.md`.
3. Leer `02_ARQUITECTURA.md`.
4. Leer `03_PLAN_DESARROLLO.md`.
5. Leer `04_DICCIONARIO_DATOS.md`.
6. Leer este historial.
7. Verificar el estado real del código y de las pruebas.
8. Identificar las decisiones pendientes que afecten la funcionalidad solicitada.

No asumir que una decisión antigua sigue vigente si este historial indica que fue reemplazada.

No inventar reglas para resolver decisiones pendientes.

La documentación y el código deben permanecer sincronizados.