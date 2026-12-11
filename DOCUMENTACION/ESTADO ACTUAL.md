# ESTADO ACTUAL DE PyT-Minas

**Última actualización:** 11 de diciembre de 2026  
**Estado general:** Desarrollo inicial en curso.

## 1. Objetivo

PyT-Minas es una aplicación de escritorio para Windows destinada a gestionar volquetas, maquinaria y operaciones. Busca sustituir progresivamente los registros Excel, conservando información histórica, seguridad y trazabilidad.

## 2. Tecnologías

- Python 3.12.
- PySide6.
- SQLite.
- SQLAlchemy.
- Alembic.
- pytest.
- openpyxl y pyxlsb.

## 3. Componentes implementados

### Base de datos
- Base declarativa SQLAlchemy.
- Conexión y apertura de bases SQLite existentes.
- Creación controlada de bases mediante migraciones.
- Migración inicial y migración de requisitos, contratos y campos dinámicos.
- Modelos registrados y relaciones verificadas.

### Usuarios y seguridad
- Hash de contraseñas PBKDF2-SHA256.
- Servicio de autenticación.
- Creación controlada del administrador inicial.
- Validación de usuarios activos.
- Pruebas automatizadas de autenticación.

### VOLQUETAS
- Modelo de empresas e incorporaciones.
- Modelo de versiones históricas.
- Identidad: EMPRESA + PLACA + NÚMERO INTERNO + CAPACIDAD.
- Servicio de registro de incorporaciones.
- Prevención de duplicados.
- Consultas de incorporaciones.
- Anulación y reincorporación con eventos y auditoría.
- Modelos para requisitos, campos dinámicos, contratos y certificados.
- Pruebas automatizadas de servicios.

### Interfaz
- Ventana de inicio de sesión.
- Recordar únicamente el nombre de usuario.
- Mostrar u ocultar contraseña.
- Ventana principal con navegación lateral, pestañas y barra de estado.
- Interfaz inicial todavía pendiente de integración completa con los servicios.

## 4. Pruebas verificadas

Se han ejecutado correctamente:

- 5 pruebas de autenticación.
- 3 pruebas de servicios de incorporaciones.
- Compilación de los módulos Python.

Las pruebas verifican los servicios y la autenticación, pero no representan todavía una validación funcional completa de la aplicación.

## 5. Decisiones de base de datos

- Se utilizará inicialmente una base SQLite central.
- Nombre previsto: `PyT-Minas.db`.
- La base estará dentro de una carpeta predeterminada configurable.
- El inicio normal nunca debe crear una base vacía.
- El usuario debe iniciar sesión antes de acceder a la aplicación.
- La búsqueda de la base se realizará después de pulsar Ingresar.
- Si la carpeta predeterminada no está disponible, se permitirá localizar la nueva ubicación y guardarla.
- La preparación inicial de la base de datos será un procedimiento separado.

**Pendiente:** el código actual todavía guarda la ruta del archivo individual; debe adaptarse para guardar la carpeta predeterminada y resolver el nombre fijo de la base.

## 6. Reglas fundamentales de VOLQUETAS

La identidad de una incorporación está formada por:

**EMPRESA + PLACA + NÚMERO INTERNO + CAPACIDAD.**

Si cambia cualquiera de estos cuatro campos, se trata de una incorporación independiente.

Las modificaciones de datos versionables deben conservar el historial. Las anulaciones no eliminan físicamente los registros.

La entidad Empresa para identificar una incorporación almacena el nombre de la empresa, no el RUC.

## 7. Pendientes inmediatos

1. Completar la configuración de la carpeta predeterminada de la base de datos.
2. Verificar el flujo real de inicio de sesión y apertura de la ventana principal.
3. Integrar la sesión de base de datos con la ventana principal.
4. Unificar el diseño visual y utilizar el logotipo corporativo aprobado.
5. Conectar progresivamente la interfaz con los servicios existentes.
6. Implementar las pantallas funcionales del módulo VOLQUETAS.
7. Implementar los blocs compartidos de tareas del Inicio.
8. Completar la importación histórica desde Excel.
9. Ampliar las pruebas