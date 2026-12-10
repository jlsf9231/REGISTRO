# 02 — Arquitectura

**Estado:** propuesta técnica inicial, no implementación aprobada.

## 1. Objetivos de arquitectura

- Mantener reglas de negocio independientes de la interfaz.
- Permitir incorporar módulos sin reconstruir la aplicación.
- Conservar historia, auditoría y trazabilidad.
- Facilitar pruebas automatizadas.
- Permitir que la primera versión funcione localmente y que una futura versión evolucione a cliente-servidor.
- Mantener la integración de IA desacoplada y controlada.

## 2. Tecnologías candidatas

| Área | Tecnología candidata | Observación |
|---|---|---|
| Lenguaje | Python | Lenguaje principal deseado. |
| Interfaz | PySide6 | Aplicación de escritorio Windows. |
| Base local | SQLite | Para primera etapa local. |
| ORM | SQLAlchemy | Acceso a datos desacoplado. |
| Migraciones | Alembic | Cambios de esquema controlados. |
| Pruebas | pytest | Pruebas unitarias e integración. |
| Análisis | Pandas | Usarlo donde aporte valor, no como sustituto de reglas de negocio. |
| Excel | Herramientas compatibles con XLSB y XLSX | Verificar soporte real antes de seleccionar librería. |
| IA | Adaptadores de proveedores | OpenAI, DeepSeek u otros, intercambiables. |
| Herramientas IA | MCP | Solo herramientas autorizadas, tipadas y limitadas. |

La selección y versiones concretas se decidirán durante la configuración técnica. No instalar ni incorporar dependencias sin justificar su necesidad.

## 3. Separación por capas

1. **Presentación:** ventanas, formularios, tablas, navegación y mensajes.
2. **Aplicación/servicios:** coordina casos de uso, transacciones y permisos.
3. **Dominio:** entidades y reglas de negocio; no depende de PySide6.
4. **Persistencia:** modelos ORM, repositorios y transacciones.
5. **Infraestructura:** importación/exportación, respaldos e integraciones externas.
6. **IA/MCP:** adaptadores y herramientas de acceso restringido.

La interfaz no debe ejecutar SQL directamente ni contener reglas críticas de negocio.

## 4. Organización de código propuesta

La estructura exacta se definirá cuando comience la implementación. Una propuesta inicial:

```text
src/
  registro/
    app/
    domain/
      volquetas/
      maquinaria/
    infrastructure/
      database/
      imports/
      exports/
      ai/
    presentation/
      views/
      widgets/
    services/
tests/
DOCUMENTACION/
```

No crear todavía módulos vacíos solo para aparentar avance. Crear cada paquete cuando exista una tarea concreta.

## 5. Persistencia e historial

- Usar claves primarias internas estables.
- Definir restricciones e índices a partir del modelo aprobado.
- Aplicar transacciones para operaciones que cambien varios registros.
- Mantener versiones y auditoría de acuerdo con las reglas funcionales.
- No usar el número interno de volqueta como identificador global.
- No depender del orden de inserción para resolver vigencia histórica.
- No borrar registros que deban conservarse por razones de trazabilidad.
- Usar migraciones versionadas para modificar el esquema.

El esquema relacional definitivo no está aprobado.

## 6. Seguridad

- Inicio de sesión obligatorio.
- Contraseñas almacenadas como hashes seguros con sal y parámetros adecuados.
- Control de acceso por roles/permisos en la capa de servicios, no solo ocultando botones.
- Auditoría de acciones relevantes.
- Secretos y claves API fuera del repositorio.
- Consultas de IA limitadas a herramientas autorizadas; no permitir SQL arbitrario sin controles.
- No enviar a proveedores externos más datos de los necesarios.
- Respaldos y restauración deben diseñarse y probarse antes de producción.

## 7. Evolución multiusuario

La primera versión es local y de uso secuencial. No se debe colocar SQLite en una carpeta compartida de red y asumir que eso resuelve concurrencia.

Cuando se requiera acceso simultáneo desde varios computadores, evaluar:
- API de aplicación;
- autenticación centralizada;
- PostgreSQL;
- control de concurrencia y transacciones;
- respaldos centralizados;
- despliegue y actualizaciones.

La lógica de dominio y los servicios deben poder reutilizarse en esa evolución.

## 8. IA y MCP

La IA debe invocar herramientas con parámetros validados. Las operaciones de lectura serán el comportamiento predeterminado. Escrituras, anulaciones y cambios sensibles requieren autorización explícita y permisos comprobados por la aplicación.

Los cálculos monetarios y las reglas deterministas deben ejecutarse en código comprobable, no delegarse a la generación libre del modelo. La IA explica resultados y ayuda a formular consultas; no sustituye la validación del sistema.
