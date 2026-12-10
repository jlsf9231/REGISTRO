# 01 — REGLAS DE NEGOCIO DE REGISTRO

**Estado:** reglas aprobadas por el usuario, con aspectos pendientes identificados expresamente.  
**Proyecto:** REGISTRO  
**Módulo inicial:** VOLQUETAS

---

## 1. Objetivo y orden de desarrollo

REGISTRO es una aplicación de escritorio destinada a administrar información operativa, documental e histórica de volquetas y, posteriormente, maquinaria y otras actividades relacionadas.

El desarrollo se realizará en este orden:

1. VOLQUETAS.
2. MAQUINARIA.
3. Viajes y operaciones.
4. Frentes de trabajo y turnos.
5. Tarifas, costos y consolidaciones.
6. Reportes y demás módulos.
7. Funcionalidades de inteligencia artificial e integración mediante herramientas controladas.

No adelantar el desarrollo de módulos posteriores sin haber completado y probado el bloque VOLQUETAS.

## 2. Identidad e incorporación de volquetas

### 2.1. Identidad de una incorporación

Una incorporación de volqueta se identifica exclusivamente mediante la combinación de estos cuatro campos:

- EMPRESA.
- PLACA.
- NÚMERO INTERNO.
- CAPACIDAD.

La combinación de los cuatro campos identifica una incorporación independiente.

Si cambia cualquiera de ellos, se crea una nueva incorporación. Esto incluye los cambios de capacidad.

Por tanto:

- Cambiar la empresa genera una incorporación independiente.
- Cambiar la placa genera una incorporación independiente.
- Cambiar el número interno genera una incorporación independiente.
- Cambiar la capacidad genera una incorporación independiente.

Estos cambios no deben tratarse como versiones de una incorporación anterior.

### 2.2. No confundir incorporaciones

La placa por sí sola no identifica una volqueta dentro del sistema.

El número interno tampoco es único globalmente.

Ejemplos:

| Empresa | Placa | Número interno | Capacidad |
|---|---|---:|---:|
| ARFACUS | XXX | 8 | 12 |
| ARFACUS | XXX | 201 | 12 |
| ARFACUS | YYY | 8 | 12 |

Los tres registros representan incorporaciones independientes.

No se deben mezclar sus viajes, historiales, documentos ni cálculos.

### 2.3. Reincorporación con los mismos datos

Si una volqueta deja de trabajar para una empresa y posteriormente regresa con exactamente la misma combinación de:

- Empresa.
- Placa.
- Número interno.
- Capacidad.

Se debe continuar utilizando la incorporación y la información histórica existente, en lugar de crear automáticamente otra incorporación.

La ausencia de viajes registrados no demuestra por sí sola que una volqueta haya salido de operación, sufrido una avería o dejado de pertenecer a una empresa.

No se deben inventar fechas de salida, retorno o inactividad.

Si regresa con algún dato de identidad diferente, se crea una nueva incorporación.

### 2.4. Búsqueda y selección

El sistema debe permitir buscar por:

- Empresa.
- Placa.
- Número interno.
- Capacidad.

Cuando existan varias coincidencias, debe mostrar las incorporaciones disponibles para que el usuario seleccione la correcta.

Nunca se deben fusionar registros automáticamente por coincidencia de placa, número interno o propietario.

## 3. Fechas de incorporación y versiones

### 3.1. Incorporación inicial

Se deben conservar por separado:

- Fecha de creación original de la volqueta en el registro operativo.
- Fecha de incorporación efectiva o vigencia desde.
- Fecha y hora reales de importación o creación en REGISTRO.

Para la importación inicial del Excel, la columna FECHA DE CREACIÓN se utilizará como fecha de creación original y como fecha inicial de vigencia, según la información histórica disponible.

La fecha y hora en que REGISTRO importe cada registro se almacenará independientemente y será automática.

No se deben confundir estas fechas.

### 3.2. Creación de versiones

Las versiones históricas se utilizan para conservar cambios en los datos que se hayan clasificado como versionables.

Cada versión debe registrar:

- Fecha y hora automática de creación.
- Usuario responsable.
- Fecha de inicio de vigencia, ingresada manualmente.
- Información correspondiente a esa versión.
- Documento de respaldo, si existe.

La fecha de inicio de vigencia puede ser retroactiva.

El documento de respaldo es opcional. Si no se adjunta, el sistema permitirá guardar la versión y dejará constancia en la bitácora de que no se proporcionó respaldo documental.

### 3.3. Datos que generan una nueva versión

Los siguientes cambios generan una nueva versión de la incorporación:

**Propietario:**
- Nombre del propietario.
- RUC del propietario.

**Empresa de transporte:**
- Nombre de la empresa de transporte.
- RUC de la empresa de transporte.

**Información de autorización ANT:**
- Si la operadora está autorizada.
- Número de resolución.
- Fecha de emisión.
- Fecha de vencimiento.
- Ámbito geográfico autorizado.
- Número de certificado de operación del vehículo.

Los cambios de estos datos no crean una incorporación nueva.

### 3.4. Datos que NO generan una versión

Los siguientes cambios no crean una nueva versión de la incorporación:

- Volumen real.
- Condición de socio o subcontratado.
- Verificaciones documentales de matrícula.
- Otros datos complementarios que se clasifiquen expresamente como no versionables.

Sin embargo, toda modificación debe registrarse en la bitácora.

### 3.5. Vigencia histórica

Las fechas de vigencia se gestionarán de manera que el sistema pueda reconstruir correctamente qué información correspondía a cada fecha.

La fecha de finalización de una versión anterior se calculará automáticamente como el día anterior al inicio de vigencia de la siguiente versión.

No será necesario introducir manualmente esa fecha de finalización.

Si se corrige retroactivamente la fecha de inicio de una versión:

- Se recalcularán automáticamente los períodos de vigencia afectados.
- Se actualizarán los resultados de consultas y cálculos históricos dependientes de esos períodos.
- No se modificarán los datos originales de los viajes.
- La corrección quedará registrada permanentemente en la bitácora, incluyendo valor anterior, valor nuevo, usuario, fecha y hora, y motivo.

Los viajes y operaciones deberán consultar la versión que correspondía a su fecha de ejecución.

## 4. Anulación y conservación histórica

- No se eliminarán físicamente incorporaciones ni registros históricos.
- La anulación requiere un motivo obligatorio.
- Se registrará el usuario responsable, fecha, hora y motivo.
- Una incorporación anulada no podrá seleccionarse para nuevas operaciones.
- Una incorporación anulada no podrá reactivarse mediante una simple modificación de su estado.
- Las referencias históricas deberán conservar su relación con la incorporación original.

Cuando corresponda crear otra incorporación, se hará mediante un nuevo registro, conservando el anterior.

El procedimiento especial de reincorporación de una incorporación previamente anulada deberá respetar las reglas de identidad y conservación histórica y será definido antes de implementar esa funcionalidad.

## 5. Contratos

Los contratos se administrarán como registros independientes, relacionados con la incorporación de volqueta y las partes involucradas.

No generan una versión completa de la volqueta.

El sistema debe permitir conservar contratos anteriores y registrar nuevos contratos, renovaciones, reemplazos o terminaciones sin perder el historial.

Se deben diferenciar las siguientes fechas:

- Fecha que indica el contrato.
- Fecha real de firma.
- Fecha de inicio de vigencia.
- Fecha de finalización de vigencia.

Los datos del contrato deben conservar su propio historial.

La información de tarifas o precios contractuales no se desarrollará dentro del primer bloque funcional de VOLQUETAS; se abordará posteriormente en el módulo correspondiente.

## 6. Certificados de pesos y medidas

Los certificados de pesos y medidas se administrarán como registros documentales independientes, relacionados con la incorporación correspondiente.

Cada certificado podrá tener:

- Fecha de inicio de vigencia.
- Fecha de finalización de vigencia.
- Documento de respaldo, cuando esté disponible.
- Fecha y hora de registro en REGISTRO.
- Usuario responsable del registro.

La renovación de un certificado no crea una nueva versión completa de la volqueta.

Los certificados anteriores deben conservarse para consulta histórica.

## 7. Datos complementarios y bitácora

Los datos complementarios pueden modificarse sin crear versiones, siempre que no pertenezcan a una de las categorías versionables o de identidad.

Toda modificación debe generar una entrada permanente en la bitácora que contenga:

- Usuario responsable.
- Fecha y hora.
- Campo modificado.
- Valor anterior.
- Valor nuevo.

Se incluyen expresamente:

- Cambios de volumen real.
- Cambios de condición de socio o subcontratado.
- Verificaciones de correspondencia entre propietario y matrícula.
- Verificaciones de correspondencia entre empresa o cooperativa y matrícula.
- Otras modificaciones complementarias que se aprueben.

La bitácora también debe registrar:

- Incorporaciones.
- Creación de versiones.
- Correcciones de fechas de vigencia.
- Anulaciones.
- Reincorporaciones.
- Cambios documentales.
- Acciones administrativas relevantes.

La bitácora será permanente y de solo lectura, incluso para el administrador.

Una corrección no elimina ni sobrescribe una entrada anterior: se registra como una nueva acción.

## 8. Usuarios, acceso y seguridad

### 8.1. Inicio de sesión

La aplicación exigirá inicio de sesión mediante usuario y contraseña, incluso si funciona localmente y la utiliza una sola persona a la vez.

Cada persona tendrá su propia cuenta.

No se compartirán cuentas entre usuarios.

### 8.2. Roles

**Administrador:**
- Crear usuarios.
- Desactivar usuarios.
- Administrar permisos.
- Ejecutar las funciones operativas.

**Usuario normal:**
- Registrar información operativa.
- Modificar información operativa.
- Crear versiones.
- Anular incorporaciones.
- No puede administrar usuarios ni permisos.

La visibilidad de la bitácora para el usuario normal queda pendiente de definición.

### 8.3. Contraseñas

Las contraseñas nunca se almacenarán en texto legible.

Se utilizará un mecanismo seguro de hash de contraseñas.

### 8.4. Restablecimiento de contraseñas

El administrador podrá restablecer la contraseña de un usuario y asignarle una contraseña temporal.

El usuario deberá cambiarla en su siguiente inicio de sesión.

Se registrará quién realizó el restablecimiento y cuándo.

### 8.5. Uso local

La primera versión estará diseñada para uso local, sin asumir concurrencia de múltiples usuarios en distintos equipos.

Una futura arquitectura multiusuario podrá incorporarse sin comprometer el historial ni las reglas de negocio.

## 9. Importación desde Excel

El archivo Excel existente constituye una fuente de información histórica.

Reglas:

- No modificar el archivo original.
- No publicar información operativa, personal o comercial en GitHub.
- Realizar primero una importación de prueba con una muestra.
- Validar correspondencias y detectar posibles duplicados.
- Generar un informe de errores.
- Comparar cantidades y resultados antes y después de la importación.
- Conservar la información histórica sin fusionar incorporaciones independientes.
- Mantener separados capacidad y volumen real.

La importación debe respetar las reglas definitivas de identidad y versionado de REGISTRO, no limitarse a copiar las columnas del Excel.

## 10. Reglas para cálculos y consultas históricas

Cuando se desarrollen los módulos de viajes y operaciones:

- Cada operación deberá relacionarse con la incorporación correcta.
- La información versionable se resolverá según la fecha de la operación.
- Los cambios posteriores no deben alterar los datos originales de las operaciones.
- Las correcciones retroactivas de vigencia deberán reflejarse en los cálculos históricos que dependan de esas versiones.
- Los registros de incorporaciones independientes nunca se mezclarán.

## 11. Decisiones pendientes

Los siguientes puntos deben resolverse expresamente antes de implementar las funcionalidades correspondientes:

1. Permisos exactos del usuario normal para consultar la bitácora.
2. Procedimiento y validaciones para reincorporar una incorporación previamente anulada.
3. Clasificación de cualquier campo adicional que no esté expresamente identificado en estas reglas.
4. Correspondencia y tratamiento de identificadores históricos del Excel, incluidos identificadores decimales como 1.1 y 1.2, si aparecen en los datos originales.
5. Validaciones específicas para fechas de contratos y certificados cuando existan datos incompletos o inconsistentes.

No resolver estos puntos mediante supuestos ocultos.

---

**Regla general de implementación:** ninguna decisión técnica puede contradecir estas reglas de negocio. Si una necesidad nueva requiere modificarlas, debe documentarse y aprobarse antes de cambiar el comportamiento del sistema.