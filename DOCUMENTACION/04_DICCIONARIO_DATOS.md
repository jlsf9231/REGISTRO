# 04 — Diccionario de datos preliminar

**Advertencia:** este documento registra campos observados en la inspección preliminar del Excel y conceptos funcionales comunicados por el usuario. No es el esquema SQL definitivo. Los nombres y tipos finales deben aprobarse antes de crear migraciones.

## 1. Hoja `VOLQUETAS`

Se identificaron las siguientes cabeceras:

| # | Cabecera observada | Nota preliminar |
|---:|---|---|
| 1 | `N# Volqueta` | Número interno; no es único globalmente. |
| 2 | `Empresa` | Participa en la identidad de la incorporación. |
| 3 | `Capacidad` | Dato relevante para la ficha/versionado y tarifas. |
| 4 | `VOLUMEN REAL` | Dato complementario observado. |
| 5 | `# PLACA` | Participa en la identidad de la incorporación. |
| 6 | `PROPIETARIO` | Dato complementario. |
| 7 | `CONDUCTOR` | Dato complementario. |
| 8 | `ESTATUS` | Campo del Excel; se decidió eliminarlo de la ficha nueva. |
| 9 | `RUC propietario del vehículo` | Dato complementario. |
| 10 | `Socio / Subcontratado` | Dato complementario. |
| 11 | `Empresa de transporte a la que pertenece` | Dato complementario. |
| 12 | `RUC Empresa de transporte a la que pertenece` | Dato complementario. |
| 13 | `¿Es operadora autorizada por ANT?` | Dato complementario. |
| 14 | `Permiso ANT – N° resolución` | Dato complementario. |
| 15 | `Permiso ANT – fecha emisión` | Dato complementario. |
| 16 | `Permiso ANT – vigente hasta` | Dato complementario. |
| 17 | `Ámbito geográfico autorizado` | Dato complementario. |
| 18 | `N° Certificado de Operación del Vehículo` | Dato complementario. |
| 19 | `¿Existe contrato entre empresa transportista y empresa subcontratada?` | Dato complementario. |
| 20 | `¿Existe contrato entre empresa transportista y dueño del vehículo?` | Dato complementario. |
| 21 | `Fecha que indica el contrato` | Dato complementario. |
| 22 | `Fecha real de firma` | Dato complementario. |
| 23 | `Vigencia desde` | Fecha contractual observada; semántica por confirmar. |
| 24 | `Vigencia hasta` | Fecha contractual observada; semántica por confirmar. |
| 25 | `¿Contrato fija precio o tarifa?` | Dato complementario. |
| 26 | `Tarifa / mecanismo de precio` | Dato complementario. |

El usuario anticipa que en el futuro se agregarán más campos. La estructura debe permitir evolución controlada mediante migraciones, sin convertir todo en una tabla indiscriminada ni perder tipos y validaciones.

## 2. Conceptos funcionales de VOLQUETAS

| Concepto | Regla conocida |
|---|---|
| Incorporación | Identificada por empresa + placa. |
| Número interno | Puede repetirse entre empresas. |
| Alta | Fecha/hora automática del sistema. |
| Versión | Conserva valores históricos de campos sujetos a versionado. |
| Anulación | Motivo obligatorio, usuario y fecha/hora; no borrar físicamente. |
| Reincorporación | Nueva incorporación por procedimiento especial; no reactivar la anulada. |
| Auditoría | Usuario, fecha/hora, campo, valor anterior y nuevo. |

La asignación exacta de cada campo a incorporación, versión o datos complementarios está pendiente de aprobación. Existe una cuestión a resolver entre el versionado del número interno y la regla de que una misma empresa + placa no puede asociarse a otro número.

## 3. Hojas adicionales identificadas

| Hoja | Campos/observaciones preliminares |
|---|---|
| `REGISTRO VOLQUETAS` | Fecha, `#` y columnas de frentes/actividades y turnos. |
| `MAQUINARIA` | Número, propietario, categoría, serie, operador, máquina, uso, celular y contacto. |
| `REGISTRO MAQUINARIA` | Fecha, máquina, tipo, horas por períodos, HT2, ubicación, anotador, observación y operador. |
| `CONSOLIDAR VIAJES VOLQ` | Abreviaturas de frentes/turnos; auxiliar de consolidación. |
| `CONSOLIDAR MAQUINARIA` | Datos de máquinas, horas H1–H8, frente, anotador, observaciones y operador. |
| `Hoja3` | Estructuras auxiliares relacionadas con maquinaria, horas, frentes y anotadores. |
| `PÉTREOS DRT` | Fecha, AFE, material, viajes, cantidad (m³), mina, código NC, vale y número de código. |
| `VOLUMEN TONELADA` | Fecha y volúmenes por bandas. |
| `FRENTES DE TRABAJO` | Catálogo/listado de proyectos o frentes; jerarquías por investigar. |
| `Precios` | Categoría y precio; parece relacionado con tarifas de maquinaria, por confirmar. |
| `Precio volquetas` | Fecha y tarifas por servicio/frente y capacidad; vigencia por investigar. |

## 4. Convenciones para completar el diccionario

Para cada campo se debe documentar:
- nombre funcional;
- nombre técnico propuesto;
- descripción;
- tipo y unidad;
- obligatoriedad;
- valores permitidos;
- reglas de validación;
- entidad a la que pertenece;
- si requiere historial/versionado;
- si requiere auditoría;
- origen (Excel, usuario, cálculo o sistema);
- estado: confirmado, observado o pendiente.

No inferir tipos ni reglas únicamente por el formato visual de una celda.
