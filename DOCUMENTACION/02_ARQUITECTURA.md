# 02 — ARQUITECTURA TÉCNICA DE REGISTRO

**Estado:** arquitectura técnica propuesta para la primera implementación.  
**Proyecto:** REGISTRO  
**Plataforma inicial:** Windows de escritorio.  
**Módulo inicial:** VOLQUETAS.

---

## 1. Objetivos de arquitectura

REGISTRO debe construirse como una aplicación modular, mantenible y ampliable.

Los objetivos son:

1. Separar las reglas de negocio de la interfaz gráfica.
2. Mantener los datos históricos y su trazabilidad.
3. Evitar mezclar incorporaciones independientes.
4. Permitir consultar versiones vigentes en fechas anteriores.
5. Facilitar pruebas automatizadas.
6. Permitir incorporar nuevos módulos sin rehacer los existentes.
7. Mantener la primera versión en funcionamiento local.
8. Preparar una futura evolución a una arquitectura cliente-servidor.
9. Mantener la integración de inteligencia artificial desacoplada y controlada.
10. Evitar complejidad técnica innecesaria durante la primera etapa.

La arquitectura debe responder a las reglas de negocio documentadas. Las decisiones técnicas nunca deben cambiar silenciosamente esas reglas.

## 2. Tecnologías

Las tecnologías iniciales son:

| Área | Tecnología | Función |
|---|---|---|
| Lenguaje | Python 3.12 | Lenguaje principal. |
| Interfaz gráfica | PySide6 | Aplicación de escritorio Windows. |
| Base de datos inicial | SQLite | Persistencia local. |
| ORM | SQLAlchemy | Mapeo entre objetos Python y tablas. |
| Migraciones | Alembic | Evolución controlada de la base de datos. |
| Pruebas | pytest | Pruebas unitarias y de integración. |
| Excel XLSX | openpyxl | Lectura y escritura de archivos XLSX cuando corresponda. |
| Excel XLSB | pyxlsb | Lectura de archivos XLSB. |
| Control de versiones | Git y GitHub | Historial del código y documentación. |

Las dependencias adicionales deberán incorporarse cuando exista una necesidad concreta y justificada.

No instalar bibliotecas por anticipado si no aportan una función necesaria.

## 3. Arquitectura por capas

La aplicación se organizará en las siguientes capas:

### 3.1. Presentación

Responsable de:

- Ventanas.
- Formularios.
- Tablas.
- Navegación.
- Mensajes y validaciones visuales.
- Interacción con el usuario.

Tecnología: PySide6.

La interfaz no debe contener reglas críticas de negocio ni ejecutar SQL directamente.

### 3.2. Aplicación y servicios

Responsable de coordinar los casos de uso:

- Crear incorporaciones.
- Buscar y seleccionar volquetas.
- Crear versiones.
- Corregir fechas de vigencia.
- Registrar contratos.
- Registrar certificados.
- Modificar datos complementarios.
- Anular incorporaciones.
- Consultar historiales.
- Validar permisos.
- Coordinar transacciones.

Los servicios serán el punto de entrada de las operaciones funcionales.

### 3.3. Dominio

Responsable de representar las entidades y aplicar las reglas de negocio.

Debe ser independiente de PySide6 y de los detalles de SQLite.

Contendrá las reglas que determinan:

- La identidad de una incorporación.
- Cuándo se crea una incorporación independiente.
- Cuándo se crea una versión.
- Cómo se resuelven las vigencias históricas.
- Qué cambios requieren auditoría.
- Cómo se conservan los contratos y certificados.
- Qué operaciones están permitidas según el estado del registro.

### 3.4. Persistencia

Responsable de:

- Modelos SQLAlchemy.
- Repositorios.
- Consultas.
- Transacciones.
- Relaciones.
- Restricciones e índices.
- Acceso a SQLite.

Los servicios utilizarán repositorios para acceder a los datos.

La interfaz no accederá directamente a los modelos ni ejecutará consultas SQL.

### 3.5. Infraestructura

Responsable de funcionalidades externas:

- Importación desde Excel.
- Exportación de información.
- Almacenamiento documental.
- Respaldos y restauración.
- Manejo de archivos.
- Futuras integraciones externas.

### 3.6. Seguridad

Responsable de:

- Autenticación.
- Gestión de usuarios.
- Hash de contraseñas.
- Roles y permisos.
- Autorización de operaciones.
- Registro de acciones de seguridad.

Los permisos deben comprobarse en la capa de servicios. Ocultar un botón en la interfaz no constituye una protección suficiente.

### 3.7. Inteligencia artificial e integración MCP

Se incorporará en una etapa posterior.

La IA no será responsable de ejecutar directamente las reglas críticas ni de modificar libremente la base de datos.

Funcionará mediante herramientas controladas que:

- Reciban parámetros definidos.
- Validan los datos.
- Comprueban permisos.
- Ejecutan operaciones autorizadas.
- Devuelven resultados verificables.

Las operaciones de lectura serán el comportamiento predeterminado.

Las escrituras, anulaciones y modificaciones sensibles requerirán autorización explícita.

## 4. Organización del código

La estructura inicial del repositorio ya creada será la base de trabajo.

```text
REGISTRO/
│
├── DOCUMENTACION/
│
├── resources/
│   └── icons/
│
├── scripts/
│
├── src/
│   ├── app/
│   │
│   ├── core/
│   │
│   ├── database/
│   │
│   └── modules/
│       ├── __init__.py
│       │
│       └── volquetas/
│           ├── models/
│           ├── repositories/
│           ├── services/
│           └── ui/
│
├── tests/
│   ├── unit/
│   └── integration/
│
├── .gitignore
├── pyproject.toml
└── README.md
```

### 4.1. Responsabilidad de las carpetas

**src/app/**
- Punto de entrada de la aplicación.
- Inicialización.
- Configuración general.
- Coordinación de componentes principales.

**src/core/**
- Excepciones comunes.
- Validaciones compartidas.
- Tipos y utilidades generales.
- Funcionalidades transversales.

**src/database/**
- Configuración de SQLAlchemy.
- Conexión con SQLite.
- Sesiones.
- Base declarativa.
- Migraciones Alembic.
- Inicialización de la base de datos.

**src/modules/volquetas/models/**
- Entidades y modelos de datos del módulo.

**src/modules/volquetas/repositories/**
- Consultas y persistencia de las entidades de VOLQUETAS.

**src/modules/volquetas/services/**
- Casos de uso y reglas de aplicación del módulo.

**src/modules/volquetas/ui/**
- Ventanas, formularios, tablas y componentes visuales de VOLQUETAS.

**tests/unit/**
- Pruebas de reglas y componentes individuales.

**tests/integration/**
- Pruebas de interacción entre servicios, persistencia y base de datos.

No crear carpetas o módulos vacíos adicionales sin una tarea concreta.

La estructura podrá ampliarse cuando el desarrollo lo requiera, manteniendo las responsabilidades separadas.

## 5. Modelo de persistencia

El modelo definitivo de base de datos todavía debe diseñarse y aprobarse.

Sin embargo, la arquitectura debe respetar las siguientes separaciones conceptuales:

### 5.1. Incorporaciones

Cada incorporación tendrá un identificador técnico interno estable.

Su identidad funcional estará determinada por:

- Empresa.
- Placa.
- Número interno.
- Capacidad.

Una modificación de cualquiera de estos cuatro campos dará lugar a una incorporación independiente.

No utilizar placa o número interno como claves primarias.

### 5.2. Versiones

Las versiones estarán relacionadas con una incorporación específica.

Los datos versionables conservarán sus valores históricos y períodos de vigencia.

La consulta histórica deberá determinar qué versión corresponde a la fecha solicitada.

### 5.3. Datos complementarios

Los datos complementarios se mantendrán separados conceptualmente de las versiones.

Sus modificaciones deberán generar entradas de auditoría.

### 5.4. Contratos y certificados

Los contratos y certificados de pesos y medidas tendrán sus propias entidades, fechas de vigencia e historiales.

No deben crear versiones completas de la incorporación.

### 5.5. Auditoría

Las operaciones relevantes generarán registros de auditoría.

La aplicación no ofrecerá funciones para editar o borrar entradas anteriores de la bitácora.

La protección de auditoría debe implementarse en los servicios y reforzarse mediante restricciones apropiadas en persistencia.

### 5.6. Claves y restricciones

- Usar identificadores primarios internos estables.
- Definir claves foráneas.
- Definir índices según las consultas previstas.
- Aplicar restricciones de integridad.
- Evitar duplicados involuntarios.
- Utilizar transacciones para operaciones que afecten varios registros.
- No depender del orden de inserción para resolver versiones históricas.
- No eliminar físicamente registros que deban conservarse.

## 6. Base de datos inicial

La primera versión utilizará SQLite.

La base de datos será local y estará asociada