# 01 — Reglas de negocio

**Estado:** documento de trabajo basado en decisiones comunicadas por el usuario. Las cuestiones expresamente marcadas como pendientes no deben resolverse por suposición.

## 1. Orden funcional

El primer bloque que se debe diseñar e implementar es **VOLQUETAS**. Después se abordará **MAQUINARIA**. Viajes, frentes, turnos, tarifas, consolidaciones y reportes se desarrollarán posteriormente, en el orden que se apruebe. No adelantar esos módulos.

## 2. Registro de volquetas: identidad e incorporación

- La identidad de una incorporación se determina por la combinación **empresa + placa**.
- La misma placa puede existir en empresas distintas; son incorporaciones independientes.
- La misma empresa no puede mantener dos incorporaciones activas con la misma placa.
- El número interno puede repetirse entre empresas; no es una clave global única.
- Una nueva empresa o una nueva placa implica una incorporación independiente, no la modificación de la identidad de una incorporación anterior.
- Al crear una incorporación, el sistema registra automáticamente fecha y hora. El usuario no introduce manualmente la fecha de alta.
- La aplicación debe impedir duplicados activos por empresa + placa.
- Si una incorporación fue anulada, no se reactiva ni se sobrescribe. Una reincorporación se hace mediante un procedimiento especial que crea una nueva incorporación y conserva la anterior anulada.

## 3. Versiones y vigencia

- Los cambios que deban conservar versiones no sobrescriben la información histórica.
- La creación de cada versión registra automáticamente fecha y hora y el usuario responsable.
- Para consultar una fecha histórica, el sistema debe seleccionar la versión que estaba vigente en esa fecha, no simplemente la última fila o la versión más reciente actualmente.
- El campo `ESTATUS` de la ficha de volqueta se elimina como dato operativo editable. La vigencia se determina mediante fechas, versiones y el estado administrativo interno de anulación.
- La decisión comunicada inicialmente fue que cambios de número interno y capacidad generan una nueva versión. También se aclaró que una misma placa no puede tener otro número para la misma empresa. Estas reglas deben validarse juntas durante el diseño: no implementar un cambio de número que viole la unicidad de empresa + placa o una regla posterior confirmada.
- Cambios de empresa o placa no se tratan como edición de la identidad existente: generan una incorporación independiente.

## 4. Anulación y conservación histórica

- No se eliminan físicamente incorporaciones ni registros históricos.
- La anulación exige motivo obligatorio.
- La anulación registra usuario, fecha/hora y motivo.
- Una incorporación anulada no puede seleccionarse para nuevas operaciones.
- No existe recuperación/reactivación de una incorporación anulada.
- Si hubo un error, se crea una nueva incorporación mediante el procedimiento correspondiente; el registro anulado permanece para consulta.
- Los viajes y demás referencias históricas deben conservar su relación con la incorporación y versión que correspondían.

## 5. Datos complementarios y auditoría

Los datos complementarios de la ficha pueden modificarse sin crear una nueva versión de identidad, según la clasificación final de campos. Entre los campos identificados en el Excel están:

- Volumen real.
- Propietario y RUC del propietario.
- Conductor.
- Condición de socio/subcontratado.
- Empresa de transporte y RUC.
- Autorización ANT, número de resolución, fechas y ámbito geográfico.
- Certificado de operación.
- Existencia y datos de contratos.
- Fechas de contrato.
- Existencia de precio/tarifa y mecanismo de precio.

Toda modificación de estos datos debe dejar una bitácora con:
- usuario que realizó el cambio;
- fecha y hora;
- campo modificado;
- valor anterior;
- valor nuevo.

La bitácora es permanente y de solo lectura para todos, incluido el administrador. Una corrección no borra la entrada anterior: se registra como una nueva acción. También deben quedar trazables las altas, creación de versiones, anulaciones, reincorporaciones y acciones administrativas relevantes.

La clasificación exacta de cada campo —si pertenece a la incorporación, a una versión o a datos complementarios— debe aprobarse en el diccionario/modelo de datos antes de programar.

## 6. Usuarios, acceso y seguridad

- La aplicación exige inicio de sesión con usuario y contraseña, aunque sea local y la utilice una sola persona a la vez.
- Cada persona tendrá su propia cuenta; no se deben compartir cuentas.
- El sistema registra qué usuario realizó cada acción.
- **Administrador:** puede crear y desactivar usuarios, administrar permisos y ejecutar las funciones operativas.
- **Usuario normal:** puede registrar y modificar información operativa, crear versiones y anular incorporaciones; no administra usuarios ni permisos.
- La visibilidad de auditoría para el usuario normal queda pendiente de definición de permisos. La bitácora siempre es de solo lectura.
- Las contraseñas se almacenan mediante un algoritmo seguro de hash, nunca en texto legible.
- Recuperación aprobada: el administrador restablece la contraseña y asigna una temporal; el usuario debe cambiarla al iniciar sesión. Registrar quién hizo el restablecimiento y cuándo.
- No se ha definido uso simultáneo de varias sesiones locales. No diseñar la primera versión como si ya fuera multiusuario concurrente.

## 7. Importación histórica

- El Excel existente se importará como información histórica.
- Los nuevos registros operativos se ingresarán desde la aplicación, no directamente en Excel.
- La importación no debe modificar el archivo original.
- Antes de importar todo el libro, realizar pruebas con una muestra, validar correspondencias y generar un informe de errores.
- Evitar duplicados y permitir verificar conteos y resultados.
- No publicar el libro real en un repositorio público: puede contener placas, nombres, RUC, contratos, precios y otra información sensible o comercial.

## 8. Tarifas y operaciones futuras

El Excel sugiere tarifas por frente/servicio, capacidad y fecha. El costo histórico deberá utilizar la tarifa que correspondía a la fecha del servicio. La semántica de cada fila y la forma exacta de vigencia deben verificarse antes de implementar.

La estructura actual de viajes parece representar cantidades de viajes por fecha, volqueta, frente/actividad y turno, no necesariamente cada viaje individual. Es un dato observado preliminarmente que debe confirmarse en el análisis de la hoja.

## 9. Preguntas que deben resolverse antes del diseño definitivo

1. Clasificación definitiva de cada campo de VOLQUETAS: identidad/incorporación, versión o dato complementario.
2. Reconciliación formal entre versionado de número interno y la regla de que una misma empresa + placa no puede tener otro número.
3. Permisos exactos del usuario normal para consultar auditoría.
4. Procedimiento y validaciones para reincorporar una volqueta previamente anulada.
5. Semántica exacta de fechas de vigencia y precedencia de versiones.
6. Correspondencia entre identificadores de `VOLQUETAS` y `REGISTRO VOLQUETAS`, incluidos identificadores decimales como `1.1` y `1.2`.

No resolver estas preguntas mediante supuestos ocultos.
