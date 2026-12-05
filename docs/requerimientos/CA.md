
# Criterios de Aceptación - RefugiPet

## 1. Descripción

Los criterios de aceptación establecen las condiciones
que debe cumplir cada historia de usuario para
considerarse correctamente implementada.

Estos criterios permiten verificar el funcionamiento
de RefugiPet durante las pruebas del sistema.

---

## HU-001 - Registro de Usuario

- El usuario puede registrarse con nombre, correo
  electrónico y contraseña.
- Todos los campos obligatorios deben validarse.
- El sistema no permite registrar correos duplicados.
- La contraseña debe tener mínimo 12 caracteres.
- La contraseña y su confirmación deben coincidir.
- El sistema muestra un mensaje cuando el registro
  se completa correctamente.
- La contraseña se almacena mediante hash.

**Estado:** Implementado y probado.

---

## HU-002 - Inicio de Sesión

- El usuario puede iniciar sesión con credenciales válidas.
- El sistema rechaza credenciales incorrectas.
- Se muestra un mensaje cuando el acceso falla.
- El backend genera un token de autenticación.
- El sistema identifica el rol del usuario.
- El usuario puede acceder a las funciones
  correspondientes a su rol.
- Las rutas protegidas requieren autenticación.

**Estado:** Implementado y probado en sus funciones principales.

---

## HU-003 - Consulta de Mascotas

- El sistema muestra las mascotas registradas.
- Cada mascota presenta su nombre y datos principales.
- Se muestra una imagen cuando está disponible.
- El usuario puede consultar la información
  de las mascotas.
- Las mascotas publicadas por administración
  aparecen en el catálogo correspondiente.

**Estado:** Implementado y probado.

---

## HU-004 - Búsqueda y Filtros

- El usuario puede buscar mascotas por nombre.
- El sistema permite filtrar por tipo de animal.
- El sistema permite aplicar los filtros
  de edad y tamaño disponibles.
- Los resultados se actualizan según
  los filtros seleccionados.
- El sistema muestra un mensaje cuando
  no existen resultados coincidentes.

**Estado:** Implementado; requiere evidencia
de prueba de todas las combinaciones de filtros.

---

## HU-005 - Solicitud de Adopción

- Un usuario autenticado puede solicitar
  la adopción de una mascota.
- El sistema presenta el formulario correspondiente.
- Los campos obligatorios son validados.
- La solicitud se registra en PostgreSQL.
- La solicitud inicia con estado "Pendiente".
- El usuario no debe poder adoptar
  mediante operaciones no autorizadas.
- El administrador puede consultar
  las solicitudes registradas.

**Estado:** Implementado; pendiente de verificación
completa del proceso.

---

## HU-006 - Registro de Mascotas

- El administrador puede registrar mascotas.
- El refugio autorizado podrá registrar mascotas
  según los permisos de su panel.
- Se validan los campos obligatorios.
- La mascota puede tener una imagen asociada.
- La información se almacena en PostgreSQL.
- Las imágenes nuevas pueden almacenarse
  mediante Cloudinary.
- La mascota registrada aparece en el catálogo.

**Estado:** Comprobado desde administración.
Pendiente de verificación desde refugios.

---

## HU-007 - Gestión de Solicitudes de Adopción

- El administrador puede consultar solicitudes.
- El sistema muestra los datos del adoptante
  y la mascota solicitada.
- El administrador puede aprobar solicitudes.
- El administrador puede rechazar solicitudes.
- El sistema actualiza el estado correspondiente.
- El sistema puede registrar el motivo de rechazo.
- El usuario puede consultar el estado
  de su solicitud mediante las funciones disponibles.
- Los usuarios sin autorización no pueden
  gestionar solicitudes ajenas.

**Estado:** Pendiente de verificación final.

**Nota:** La gestión por parte de los refugios
se verificará según los permisos realmente
implementados en el backend.

---

## HU-008 - Administración de Usuarios y Refugios

- El administrador puede consultar los usuarios.
- El administrador puede consultar los refugios.
- El administrador puede revisar solicitudes
  de registro de refugios.
- El administrador puede aprobar refugios.
- El administrador puede rechazar refugios.
- Las cuentas pendientes no pueden acceder
  a funciones reservadas para refugios aprobados.
- Los usuarios normales no pueden ejecutar
  operaciones administrativas.
- Los cambios se reflejan en la base de datos.

**Estado:** Panel administrativo comprobado.
Gestión de refugios pendiente de verificación final.

---

## 2. Criterios Generales del Sistema

Además de los criterios de cada historia,
RefugiPet debe cumplir las siguientes condiciones:

### Seguridad

- Las contraseñas no se almacenan en texto plano.
- Los endpoints protegidos requieren autenticación.
- Los permisos se validan desde el backend.

### Integridad de Datos

- Los registros se almacenan correctamente.
- Se respetan las relaciones de la base de datos.
- Los correos electrónicos son únicos.

### Usabilidad

- Los formularios presentan mensajes de error.
- La navegación permite acceder
  a las funcionalidades principales.
- La interfaz debe adaptarse a diferentes pantallas.

### Despliegue

- El frontend está publicado en Vercel.
- El backend está publicado en Render.
- PostgreSQL está alojado en Neon.
- Las imágenes nuevas utilizan Cloudinary.

---

## 3. Verificación de los Criterios

Para considerar una historia de usuario finalizada,
se debe comprobar que:

1. La funcionalidad esté implementada.
2. Los criterios de aceptación se cumplan.
3. Se realicen las pruebas correspondientes.
4. Los errores importantes estén solucionados.
5. Existan evidencias del funcionamiento.

Los criterios pendientes de prueba no deben
marcarse como completamente aprobados.

---

## 4. Objetivo

Establecer condiciones verificables para determinar
si las historias de usuario de RefugiPet cumplen
los requisitos definidos durante el desarrollo.

Este documento sirve como referencia
para las pruebas funcionales y el informe
final de calidad del proyecto.
