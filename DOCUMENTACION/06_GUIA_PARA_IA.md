# 06 — GUÍA PARA ASISTENTES DE IA

## 1. Antes de comenzar

Leer obligatoriamente:

1. `README.md`
2. `DOCUMENTACION/01_REGLAS_NEGOCIO.md`
3. `DOCUMENTACION/02_ARQUITECTURA.md`
4. `DOCUMENTACION/03_PLAN_DESARROLLO.md`
5. `DOCUMENTACION/04_DICCIONARIO_DATOS.md`
6. `DOCUMENTACION/05_HISTORIAL_DECISIONES.md`
7. `DOCUMENTACION/ESTADO ACTUAL.md`

Después, inspeccionar el código y las pruebas existentes.

## 2. Reglas de colaboración

- No comenzar desde cero.
- No crear archivos, clases, servicios o modelos que ya existan.
- No reemplazar código funcional sin revisar sus dependencias.
- No cambiar decisiones aprobadas por iniciativa propia.
- No inventar requisitos ni datos.
- No eliminar información histórica.
- No modificar migraciones existentes sin justificarlo.
- No crear una base de datos vacía durante el inicio normal.
- No considerar implementada una funcionalidad solo porque exista su interfaz.
- No considerar probado un componente sin ejecutar sus pruebas.

## 3. Forma de trabajar

Para cada tarea:

1. Identificar los archivos relacionados.
2. Revisar su contenido actual.
3. Determinar qué está implementado y qué falta.
4. Realizar el cambio mínimo necesario.
5. Ejecutar las pruebas correspondientes.
6. Informar los archivos modificados y los resultados.
7. Actualizar la documentación cuando corresponda.

No pedir al usuario que repita decisiones ya documentadas.

## 4. Decisiones importantes

La identidad de una incorporación de volqueta está formada por:

**EMPRESA + PLACA + NÚMERO INTERNO + CAPACIDAD.**

Cambiar cualquiera de estos campos significa una incorporación independiente.

La aplicación debe mostrar primero el inicio de sesión. La búsqueda de la base de datos se realiza después de que el usuario intenta ingresar. No se debe crear una base de datos automáticamente durante el inicio normal.

La base de datos inicial será centralizada, con nombre `PyT-Minas.db`, dentro de una carpeta predeterminada configurable.

## 5. Protección del proyecto

- No publicar cambios en GitHub sin autorización expresa.
- No hacer commits ni push sin autorización.
- No modificar ni eliminar archivos del usuario sin revisar su contenido.
- No incluir contraseñas, claves API, información personal o datos comerciales reales.

## 6. Fuente de verdad

La documentación explica las decisiones y el estado esperado. El código y las pruebas demuestran lo que realmente está implementado.

Si existe una contradicción, identificarla y comunicarla antes de modificar componentes importantes.

La última actualización de `ESTADO ACTUAL.md` determina el punto de continuidad del trabajo.
