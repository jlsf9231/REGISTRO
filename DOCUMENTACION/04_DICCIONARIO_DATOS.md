# 04 — DICCIONARIO DE DATOS DE REGISTRO

**Estado:** diccionario funcional preliminar actualizado con las reglas aprobadas.  
**Proyecto:** REGISTRO  
**Módulo inicial:** VOLQUETAS

> Este documento define los conceptos, campos y relaciones funcionales del sistema. No constituye todavía el esquema SQL definitivo. Los tipos, restricciones, claves e índices se concretarán durante el diseño técnico y se implementarán mediante migraciones.

## 1. Principios del modelo de datos

1. No confundir una incorporación con una versión.
2. No confundir los datos complementarios con los datos versionables.
3. Los contratos y certificados de pesos y medidas tienen historial independiente.
4. Las modificaciones deben conservar trazabilidad.
5. No eliminar físicamente información histórica.
6. Los viajes y operaciones futuros deben referenciar una incorporación específica.
7. La información histórica debe poder reconstruirse para cualquier fecha.
8. Los identificadores internos de la base de datos serán independientes de los números visibles del Excel.
9. No utilizar la placa ni el número interno como identificadores únicos globales.
10. Mantener separados CAPACIDAD y VOLUMEN REAL.

## 2. Entidad: Incorporación de volqueta

Representa el registro independiente de una volqueta dentro de una empresa.

### 2.1. Identidad funcional

La combinación de los siguientes campos identifica una incorporación:

| Campo funcional | Nombre técnico propuesto | Descripción |
|---|---|---|
| Empresa | empresa_id | Empresa a la que corresponde la incorporación. |
| Placa | placa | Identificación vehicular registrada. |
| Número interno | numero_interno | Número asignado por la empresa. |
| Capacidad | capacidad | Capacidad nominal registrada. |

**Regla:** si cambia cualquiera de estos cuatro campos, se crea una incorporación independiente.

No se debe relacionar automáticamente una incorporación con otra por compartir placa, número interno o propietario.

### 2.2. Campos propios de la incorporación

| Campo funcional | Nombre técnico propuesto | Clasificación |
|---|---|---|
| Identificador de incorporación | incorporacion_id | Identificador técnico único, generado por el sistema. |
| Empresa | empresa_id | Identidad. |
| Placa | placa | Identidad. |
| Número interno | numero_interno | Identidad. |
| Capacidad | capacidad | Identidad. |
| Fecha de creación original | fecha_creacion_original | Fecha histórica de origen. |
| Fecha de incorporación efectiva | vigencia_desde_inicial | Inicio de vigencia inicial. |
| Fecha y hora de registro en REGISTRO | creado_en | Automática. |
| Usuario que registra | creado_por | Usuario responsable. |
| Motivo de anulación | motivo_anulacion | Se registra cuando corresponda. |
| Fecha y hora de anulación | anulado_en | Automática cuando se anula. |
| Usuario que anula | anulado_por | Usuario responsable. |

La fecha de creación original y la fecha de incorporación efectiva deben conservarse por separado, aunque inicialmente puedan tener el mismo valor.

La fecha y hora de creación en REGISTRO corresponde al momento real de importación o registro en la aplicación.

### 2.3. Identificador y restricciones

- `incorporacion_id` será la clave primaria.
- La combinación empresa, placa, número interno y capacidad deberá tener una restricción de unicidad apropiada.
- La implementación debe considerar la normalización y comparación de los datos para evitar duplicados involuntarios.
- Una incorporación anulada conserva su identidad e historial.
- No se utilizará un campo ESTATUS importado del Excel para decidir su vigencia.

## 3. Entidad: Versiones de incorporación

Representa los cambios históricos de los datos que deben conservar versiones.

### 3.1. Datos versionables

| Campo funcional | Nombre técnico propuesto | Descripción |
|---|---|---|
| Propietario | propietario_nombre | Nombre del propietario del vehículo. |
| RUC del propietario | propietario_ruc | Identificación tributaria del propietario. |
| Empresa transportista | transportista_nombre | Nombre de la compañía o cooperativa de transporte. |
| RUC de empresa transportista | transportista_ruc | Identificación tributaria de la transportista. |
| Operadora autorizada por ANT | ant_autorizada | Indica si corresponde autorización ANT. |
| Número de resolución ANT | ant_resolucion | Número de resolución. |
| Fecha de emisión ANT | ant_fecha_emision | Fecha de emisión de la resolución. |
| Vencimiento ANT | ant_vigencia_hasta | Fecha de vencimiento. |
| Ámbito geográfico | ant_ambito_geografico | Alcance territorial autorizado. |
| Certificado de operación | ant_certificado_operacion | Número del certificado de operación del vehículo. |

### 3.2. Campos de control de versión

| Campo funcional | Nombre técnico propuesto | Descripción |
|---|---|---|
| Identificador de versión | version_id | Clave primaria. |
| Incorporación | incorporacion_id | Relación con la incorporación. |
| Número de versión | numero_version | Identificador secuencial dentro de la incorporación. |
| Fecha de creación | creado_en | Fecha y hora automática. |
| Usuario creador | creado_por | Usuario responsable. |
| Vigencia desde | vigencia_desde | Fecha ingresada manualmente. |
| Documento de respaldo | documento_id | Referencia opcional al documento asociado. |
| Observación | observacion | Información complementaria de la versión, si corresponde. |

### 3.3. Reglas de vigencia

- Las versiones pertenecen a una incorporación.
- Una nueva versión no modifica ni elimina la versión anterior.
- La fecha de inicio de vigencia se introduce manualmente.
- Se permiten fechas retroactivas.
- La fecha de finalización se calcula a partir de la siguiente versión.
- La corrección de una fecha de inicio debe generar auditoría.
- Las consultas históricas deben resolver los valores vigentes para la fecha consultada.
- La ausencia de documento no impide guardar una versión.

La fecha final de una versión anterior será el día anterior a la fecha de inicio de la siguiente versión, conforme a las reglas de vigencia aprobadas.

## 4. Datos complementarios de la incorporación

Son datos que pueden cambiar sin generar una nueva versión completa.

| Campo funcional | Nombre técnico propuesto | Clasificación |
|---|---|---|
| Volumen real | volumen_real | Complementario con auditoría. |
| Socio / subcontratado | tipo_vinculacion | Complementario con auditoría. |
| Nombre en matrícula corresponde al propietario | matricula_coincide_propietario | Verificación documental con auditoría. |
| Matrícula identifica a la compañía o cooperativa correspondiente | matricula_coincide_transportista | Verificación documental con auditoría. |

Todos estos campos deben relacionarse con la incorporación correcta.

Cada modificación debe generar una entrada en la bitácora con el valor anterior y nuevo.

**Importante:** CAPACIDAD es parte de la identidad de la incorporación. VOLUMEN REAL es un dato complementario. No deben confundirse.

## 5. Entidad: Contratos

Los contratos son registros independientes relacionados con la incorporación y las partes involucradas.

No generan versiones completas de la volqueta.

### 5.1. Datos funcionales

| Campo funcional | Nombre técnico propuesto | Descripción |
|---|---|---|
| Identificador de contrato | contrato_id | Clave primaria. |
| Incorporación | incorporacion_id | Incorporación relacionada. |
| Tipo de relación contractual | tipo_contrato | Relación entre