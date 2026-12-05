
# Historias de Usuario - RefugiPet

## 1. Descripción

Las historias de usuario describen las funcionalidades
de RefugiPet desde el punto de vista de las personas
que utilizan la plataforma.

Cada historia expresa una necesidad y el beneficio
que obtiene el usuario al realizar una acción.

Las historias se encuentran identificadas con códigos
para facilitar su seguimiento en el Product Backlog,
los Sprints y las pruebas del sistema.

---

## HU-001 - Registro de Usuario

**Como** visitante,

**Quiero** registrarme en RefugiPet mediante
mi nombre, correo electrónico y contraseña,

**Para** crear una cuenta y acceder a las
funcionalidades de adopción.

**Prioridad:** Alta.

**Estado:** Implementada y probada.

---

## HU-002 - Inicio de Sesión

**Como** usuario registrado,

**Quiero** iniciar sesión mediante mi correo
electrónico y contraseña,

**Para** acceder a mi cuenta y utilizar
las funcionalidades correspondientes a mi rol.

**Prioridad:** Alta.

**Estado:** Implementada y probada.

---

## HU-003 - Consultar Mascotas

**Como** visitante o usuario registrado,

**Quiero** visualizar las mascotas disponibles
junto con sus imágenes e información,

**Para** conocer los animales que se encuentran
en adopción y elegir uno de mi interés.

**Prioridad:** Alta.

**Estado:** Implementada y probada.

---

## HU-004 - Buscar Mascotas

**Como** visitante o usuario registrado,

**Quiero** buscar mascotas y aplicar filtros
por tipo, edad y tamaño,

**Para** encontrar animales que se ajusten
a mis preferencias.

**Prioridad:** Media.

**Estado:** Implementada, pendiente de completar
las evidencias de pruebas de filtros.

---

## HU-005 - Solicitar Adopción

**Como** adoptante registrado,

**Quiero** completar y enviar una solicitud
de adopción para una mascota,

**Para** iniciar el proceso de adopción
y permitir que mi solicitud sea revisada.

**Prioridad:** Alta.

**Estado:** Implementada, pendiente de verificación
completa del proceso.

---

## HU-006 - Registrar Mascota

**Como** administrador o responsable
de un refugio autorizado,

**Quiero** registrar mascotas con sus datos
e imágenes correspondientes,

**Para** publicarlas en la plataforma
y facilitar que los adoptantes las encuentren.

**Prioridad:** Alta.

**Estado:** Implementada y probada desde
administración. Pendiente de verificación
desde el panel de refugios.

---

## HU-007 - Gestionar Solicitudes de Adopción

**Como** administrador,

**Quiero** consultar, aprobar o rechazar
las solicitudes de adopción recibidas,

**Para** realizar el seguimiento del proceso
y mantener actualizado el estado
de las solicitudes.

**Prioridad:** Alta.

**Estado:** Implementada, pendiente de
verificación final.

**Nota:** La gestión de solicitudes por parte
de los refugios deberá comprobarse según
los permisos realmente implementados.

---

## HU-008 - Administrar Plataforma

**Como** administrador,

**Quiero** consultar y gestionar usuarios,
refugios, mascotas y solicitudes de adopción,

**Para** supervisar el funcionamiento de RefugiPet
y mantener organizada la información.

**Prioridad:** Alta.

**Estado:** Implementada en sus funciones
principales. Pendiente de verificar
la gestión completa de refugios.

---

## 2. Historias de Usuario Adicionales

Estas historias corresponden a funcionalidades
incorporadas o contempladas durante el desarrollo.

### HU-009 - Registrar Refugio

**Como** representante de un refugio,

**Quiero** registrar los datos de mi organización
y crear una cuenta,

**Para** solicitar autorización para publicar
mascotas en RefugiPet.

**Prioridad:** Alta.

**Estado:** Implementada, pendiente de
verificación final.

---

### HU-010 - Aprobar o Rechazar Refugios

**Como** administrador,

**Quiero** revisar y aprobar o rechazar
las solicitudes de registro de refugios,

**Para** controlar qué organizaciones
pueden utilizar las funciones del sistema.

**Prioridad:** Alta.

**Estado:** Pendiente de verificación final.

---

### HU-011 - Recuperar Contraseña

**Como** usuario registrado,

**Quiero** solicitar un enlace de recuperación
de contraseña,

**Para** restablecer mi acceso cuando
no recuerde mis credenciales.

**Prioridad:** Media.

**Estado:** Implementada, pendiente de comprobar
la recepción del correo en producción.

---

### HU-012 - Gestionar Perfil

**Como** usuario registrado,

**Quiero** consultar y actualizar
la información permitida de mi perfil,

**Para** mantener mis datos actualizados.

**Prioridad:** Media.

**Estado:** Implementada en el backend,
pendiente de verificación final.

---

### HU-013 - Guardar Mascotas Favoritas

**Como** usuario registrado,

**Quiero** guardar mascotas en favoritos,

**Para** consultar posteriormente
los animales que me interesan.

**Prioridad:** Media.

**Estado:** Pendiente de verificación final.

---

### HU-014 - Enviar Mensajes de Contacto

**Como** visitante o usuario,

**Quiero** enviar consultas mediante
el formulario de contacto,

**Para** comunicarme con los responsables
de RefugiPet.

**Prioridad:** Media.

**Estado:** Pendiente de verificación final.

---

### HU-015 - Gestionar Mensajes

**Como** administrador,

**Quiero** consultar, responder y archivar
los mensajes recibidos,

**Para** atender las consultas de los usuarios.

**Prioridad:** Media.

**Estado:** Pendiente de verificación final.

---

### HU-016 - Consultar Notificaciones

**Como** usuario registrado,

**Quiero** consultar mis notificaciones,

**Para** conocer las novedades relacionadas
con las actividades de mi cuenta.

**Prioridad:** Media.

**Estado:** Pendiente de verificación final.

---

## 3. Resumen de Historias de Usuario

| ID | Historia | Prioridad | Estado |
|---|---|---|---|
| HU-001 | Registro de usuario | Alta | Probada |
| HU-002 | Inicio de sesión | Alta | Probada |
| HU-003 | Consultar mascotas | Alta | Probada |
| HU-004 | Buscar mascotas | Media | En verificación |
| HU-005 | Solicitar adopción | Alta | En verificación |
| HU-006 | Registrar mascota | Alta | Parcialmente probada |
| HU-007 | Gestionar solicitudes | Alta | En verificación |
| HU-008 | Administrar plataforma | Alta | Parcialmente probada |
| HU-009 | Registrar refugio | Alta | En verificación |
| HU-010 | Aprobar refugios | Alta | En verificación |
| HU-011 | Recuperar contraseña | Media | En verificación |
| HU-012 | Gestionar perfil | Media | En verificación |
| HU-013 | Guardar favoritos | Media | En verificación |
| HU-014 | Enviar mensajes | Media | En verificación |
| HU-015 | Gestionar mensajes | Media | En verificación |
| HU-016 | Consultar notificaciones | Media | En verificación |

---

## 4. Objetivo

Documentar las necesidades de los usuarios
de RefugiPet y organizar las funcionalidades
que deben implementarse y comprobarse.

Estas historias sirven como referencia
para los criterios de aceptación,
el Product Backlog, los Sprints
y las pruebas funcionales.

---

## 5. Conclusión

Las historias de usuario permiten identificar
las necesidades de los adoptantes, refugios
y administradores de RefugiPet.

Durante el desarrollo se implementaron
funcionalidades principales como el registro
de usuarios, inicio de sesión, administración
y publicación de mascotas.

Otras funcionalidades requieren pruebas
adicionales para confirmar su cumplimiento
antes de la entrega final del proyecto.
