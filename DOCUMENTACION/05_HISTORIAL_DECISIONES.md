# 05 — Historial de decisiones

Este registro resume decisiones funcionales comunicadas por el usuario. Si una decisión cambia, agregar una nueva entrada con fecha y motivo; no borrar silenciosamente la anterior.

## 2026-12-10 — Documentación y continuidad

- Se mantiene `README.md` como documento principal y se separa el detalle en documentos de `DOCUMENTACION/`.
- El repositorio debe permitir que otra IA o programador continúe el trabajo leyendo los documentos y verificando los archivos reales.
- No comenzar el esquema definitivo antes de completar el análisis y aprobar el modelo.

## Decisiones funcionales confirmadas previamente

### Alcance y orden
- Primero VOLQUETAS; después MAQUINARIA.
- No adelantar viajes ni otros módulos antes de completar el primer bloque.
- El Excel se utilizará como fuente de información histórica; los nuevos registros se ingresarán desde la aplicación.

### Identidad de volquetas
- Identidad de una incorporación: empresa + placa.
- Una misma placa puede aparecer en empresas diferentes.
- No permitir duplicados activos de la misma empresa + placa.
- Número interno no es único globalmente y puede repetirse entre empresas.
- Cambio de empresa o placa: nueva incorporación independiente, no alterar la identidad anterior.

### Versionado, anulación e historia
- Alta y creación de versiones con fecha/hora automáticas.
- Los cambios sujetos a versión conservan la versión anterior.
- No eliminar físicamente registros; anular con motivo obligatorio.
- Anulación registra usuario, fecha/hora y motivo.
- No reactivar una incorporación anulada; reincorporar mediante una nueva incorporación.
- La consulta histórica debe resolver la versión vigente en la fecha consultada.
- El campo ESTATUS del Excel no se conserva como campo operativo de la nueva ficha.

### Auditoría y usuarios
- Inicio de sesión obligatorio incluso en uso local secuencial.
- Cada persona tiene cuenta propia.
- Administrador administra usuarios y permisos y también realiza funciones operativas.
- Usuario normal realiza funciones operativas, pero no administra usuarios ni permisos.
- Contraseñas almacenadas con hash seguro.
- Restablecimiento por administrador con contraseña temporal que el usuario cambia al ingresar.
- Bitácora permanente, de solo lectura incluso para administrador.
- Registrar usuario, fecha/hora, campo, valor anterior y nuevo para modificaciones de datos complementarios.

## Puntos que requieren conciliación o aprobación

1. La regla inicial indicó que cambios de número interno y capacidad generan una nueva versión. Posteriormente se indicó que la misma placa no puede tener otro número dentro de la misma empresa. El diseño debe conciliar ambas reglas sin permitir inconsistencias.
2. La clasificación de cada campo como dato de incorporación, de versión o complementario aún debe aprobarse.
3. Permisos del usuario normal para consultar auditoría pendientes.
4. Detalle del procedimiento de reincorporación pendiente.
5. Semántica de vigencia contractual y su relación con la vigencia de incorporación/versiones pendiente.

## Plantilla para nuevas decisiones

### AAAA-MM-DD — Título breve

- **Pregunta o problema:**
- **Opciones consideradas:**
- **Decisión del usuario:**
- **Motivo (si fue indicado):**
- **Documentos afectados:**
- **Impacto en código/datos:**
- **Estado:** confirmado / pendiente / reemplazado.
