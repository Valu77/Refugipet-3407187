
# Requerimientos Funcionales - RefugiPet

## 1. Descripción

Este documento presenta los requerimientos funcionales
del proyecto RefugiPet, una plataforma web desarrollada
para facilitar la adopción responsable de mascotas.

Los requerimientos funcionales describen las acciones
que debe realizar el sistema para responder a las
necesidades de adoptantes, refugios y administradores.

---

## 2. Gestión de Usuarios

### RF-001 - Registro de Usuarios

El sistema deberá permitir el registro de nuevos usuarios
mediante los siguientes datos:

- Nombre completo.
- Correo electrónico.
- Contraseña.
- Confirmación de contraseña.

El sistema deberá validar los campos obligatorios,
evitar correos duplicados y almacenar las contraseñas
mediante hash.



---

### RF-002 - Inicio de Sesión

El sistema deberá permitir que los usuarios registrados
inicien sesión mediante correo electrónico y contraseña.

También deberá:

- Validar las credenciales.
- Mostrar errores cuando sean incorrectas.
- Generar un token JWT.
- Identificar el rol del usuario.
- Permitir el acceso a las funciones autorizadas.


---

### RF-003 - Gestión del Perfil

Los usuarios autenticados podrán consultar y modificar
los datos de perfil permitidos por el sistema.

El backend contempla la actualización del nombre
y el cambio de contraseña mediante la validación
de la contraseña actual.


---

## 3. Gestión de Mascotas

### RF-004 - Registro de Mascotas

El sistema deberá permitir a los administradores
y refugios autorizados registrar mascotas
con la siguiente información:

- Nombre.
- Tipo de animal.
- Edad.
- Tamaño.
- Descripción.
- Imagen.
- Estado de disponibilidad.

Las imágenes podrán almacenarse mediante Cloudinary.



---

### RF-005 - Consulta de Mascotas

El sistema deberá permitir visualizar las mascotas
registradas para adopción.

Cada mascota deberá mostrar sus datos principales
y una imagen cuando esté disponible.



---

### RF-006 - Búsqueda y Filtros

El sistema deberá permitir buscar mascotas
utilizando los criterios disponibles:

- Nombre.
- Tipo de animal.
- Tamaño.
- Edad.

Los resultados deberán actualizarse según
los filtros seleccionados.



---

## 4. Gestión de Adopciones

### RF-007 - Solicitud de Adopción

El sistema deberá permitir que un usuario autenticado
envíe una solicitud para adoptar una mascota.

El formulario deberá registrar:

- Mascota solicitada.
- Usuario solicitante.
- Teléfono.
- Ciudad.
- Tipo de vivienda.
- Información sobre otras mascotas.
- Motivo de adopción.
- Experiencia con mascotas.
- Información de convivencia.
- Referencias, cuando corresponda.

Las solicitudes deberán registrarse inicialmente
con estado "Pendiente".



---

### RF-008 - Gestión de Solicitudes

El administrador deberá poder:

- Consultar las solicitudes de adopción.
- Revisar los datos proporcionados.
- Aprobar solicitudes.
- Rechazar solicitudes.
- Registrar motivos de rechazo.
- Consultar el estado de las solicitudes.

Los usuarios sin autorización no deberán
modificar solicitudes ajenas.



---

## 5. Administración del Sistema

### RF-009 - Administración

El sistema deberá proporcionar un panel administrativo
para gestionar las principales funciones de RefugiPet.

El administrador podrá:

- Consultar usuarios registrados.
- Gestionar mascotas.
- Revisar refugios.
- Aprobar o rechazar solicitudes de refugio.
- Gestionar solicitudes de adopción.
- Consultar estadísticas.
- Administrar mensajes de contacto.

Estas operaciones deberán estar protegidas
mediante autenticación y permisos de administrador.



---

### RF-010 - Notificaciones

El sistema deberá permitir registrar notificaciones
internas relacionadas con las actividades
de los usuarios.

Las notificaciones podrán contener:

- Usuario destinatario.
- Título.
- Mensaje.
- Tipo de notificación.
- Estado de lectura.
- Enlace relacionado.

La consulta de notificaciones deberá estar
limitada a los usuarios autorizados.



---

## 6. Gestión de Refugios

### RF-011 - Registro de Refugios

El sistema deberá permitir registrar refugios
mediante los siguientes datos:

- Nombre del refugio.
- Nombre del responsable.
- Correo electrónico.
- Contraseña.
- Teléfono.
- Ciudad.
- Dirección.

El registro deberá quedar inicialmente
con estado "pendiente".



---

### RF-012 - Aprobación de Refugios

El administrador deberá poder revisar
las solicitudes de registro de refugios.

El sistema deberá permitir:

- Aprobar refugios.
- Rechazar refugios.
- Registrar motivos de rechazo.
- Consultar el estado del refugio.
- Restringir funciones de cuentas no autorizadas.



---

### RF-013 - Panel de Refugios

El sistema deberá proporcionar un panel
para los refugios autorizados.

Este panel deberá permitir gestionar
las mascotas asociadas al refugio,
según los permisos definidos en el backend.

Las cuentas pendientes, rechazadas
o suspendidas no deberán utilizar
las funciones reservadas para refugios aprobados.


---

## 7. Seguridad y Recuperación

### RF-014 - Recuperación de Contraseña

El sistema deberá permitir que un usuario
solicite recuperar su contraseña mediante
un enlace enviado a su correo electrónico.

El enlace deberá:

- Utilizar un token temporal.
- Tener una duración de 30 minutos.
- Permitir un solo uso.
- Invalidarse después del restablecimiento.



---

### RF-015 - Control de Acceso por Roles

El sistema deberá diferenciar los permisos
de los siguientes roles:

- Usuario.
- Refugio.
- Administrador.

Los endpoints protegidos deberán comprobar
la autenticación y autorización antes
de permitir operaciones restringidas.


---

## 8. Comunicación con los Usuarios

### RF-016 - Enviar Mensajes de Contacto

El sistema deberá permitir que visitantes
o usuarios envíen mensajes mediante
un formulario de contacto.

Los mensajes podrán incluir:

- Nombre.
- Correo electrónico.
- Asunto.
- Mensaje.



---

### RF-017 - Gestionar Mensajes de Contacto

El administrador deberá poder:

- Consultar mensajes recibidos.
- Marcar mensajes como leídos.
- Responder mensajes.
- Archivar mensajes.
- Consultar el estado de los mensajes.



---

## 9. Funcionalidades Complementarias

### RF-018 - Mascotas Favoritas

El sistema deberá permitir que los usuarios
autenticados guarden mascotas como favoritas.

También deberá evitar que un usuario
registre la misma mascota más de una vez
en su lista de favoritos.



---

### RF-019 - Actualización de Mascotas

El sistema deberá permitir que los usuarios
autorizados modifiquen la información
de las mascotas registradas.

Los cambios deberán almacenarse
en PostgreSQL y reflejarse en el catálogo.

**Estado:** Implementado.
Pendiente de verificación completa.

---

### RF-020 - Eliminación de Mascotas

El sistema deberá permitir eliminar mascotas
según los permisos establecidos.

Deberá respetar las restricciones de integridad
de la base de datos y gestionar adecuadamente
los registros relacionados.

**Estado:** Implementado.
Pendiente de verificación completa.

---

## 10. Resumen de Requerimientos

| ID | Requerimiento | Estado |
|---|---|---|
| RF-001 | Registro de usuarios | Probado |
| RF-002 | Inicio de sesión | Probado |
| RF-003 | Gestión de perfil | En verificación |
| RF-004 | Registro de mascotas | Parcialmente probado |
| RF-005 | Consulta de mascotas | Probado |
| RF-006 | Búsqueda y filtros | En verificación |
| RF-007 | Solicitud de adopción | En verificación |
| RF-008 | Gestión de solicitudes | En verificación |
| RF-009 | Administración | Parcialmente probado |
| RF-010 | Notificaciones | En verificación |
| RF-011 | Registro de refugios | En verificación |
| RF-012 | Aprobación de refugios | En verificación |
| RF-013 | Panel de refugios | En verificación |
| RF-014 | Recuperación de contraseña | En verificación |
| RF-015 | Control de acceso por roles | En verificación |
| RF-016 | Mensajes de contacto | En verificación |
| RF-017 | Gestión de mensajes | En verificación |
| RF-018 | Mascotas favoritas | En verificación |
| RF-019 | Actualización de mascotas | En verificación |
| RF-020 | Eliminación de mascotas | En verificación |

---

## 11. Objetivo

Definir las funcionalidades que debe cumplir
RefugiPet para facilitar la adopción de mascotas,
la administración de refugios y la gestión
de usuarios y solicitudes.

Este documento sirve como referencia para
el desarrollo, las pruebas y la verificación
del cumplimiento de los requisitos.

---

## 12. Conclusión

RefugiPet cuenta con funcionalidades principales
desarrolladas, como el registro de usuarios,
la autenticación, la administración
y la publicación de mascotas.

También contempla funciones relacionadas
con refugios, adopciones, mensajes,
favoritos y notificaciones.

Algunas funcionalidades requieren pruebas
adicionales para confirmar que cumplen
todos los requisitos establecidos.
