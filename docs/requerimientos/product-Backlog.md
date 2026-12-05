
# Product Backlog - RefugiPet

## 1. Descripción

El Product Backlog de RefugiPet contiene las historias
de usuario y funcionalidades que se planificaron
para el desarrollo de la plataforma web de adopción
de mascotas.

Este documento permite organizar las prioridades,
estimar el esfuerzo y realizar seguimiento
al avance del proyecto.

---

## 2. Product Backlog

| ID | Historia de Usuario | Prioridad | Puntos | Estado |
|---|---|---|---|---|
| HU-001 | Registro de usuario | Alta | 5 | Finalizado |
| HU-002 | Inicio de sesión | Alta | 3 | Finalizado |
| HU-003 | Consultar mascotas | Alta | 5 | Finalizado |
| HU-004 | Buscar mascotas | Media | 3 | En verificación |
| HU-005 | Solicitar adopción | Alta | 8 | En verificación |
| HU-006 | Registrar mascota | Alta | 8 | Parcialmente probado |
| HU-007 | Gestionar solicitudes | Alta | 8 | En verificación |
| HU-008 | Administrar plataforma | Alta | 13 | Parcialmente probado |
| HU-009 | Registrar refugio | Alta | 5 | En verificación |
| HU-010 | Aprobar o rechazar refugios | Alta | 8 | En verificación |
| HU-011 | Recuperar contraseña | Media | 5 | En verificación |
| HU-012 | Gestionar perfil | Media | 3 | En verificación |
| HU-013 | Guardar favoritos | Media | 5 | En verificación |
| HU-014 | Enviar mensajes de contacto | Media | 3 | En verificación |
| HU-015 | Gestionar mensajes | Media | 5 | En verificación |
| HU-016 | Consultar notificaciones | Media | 3 | En verificación |

**Total estimado:** 90 puntos de historia.

Los puntos de las historias HU-001 a HU-008
se conservaron del backlog original.

Los puntos de HU-009 a HU-016 son estimaciones
propuestas y deben validarse con el equipo.

---

## 3. Priorización

### Prioridad Alta

Incluye las funcionalidades esenciales
para el funcionamiento de RefugiPet:

- Registro e inicio de sesión.
- Consulta y publicación de mascotas.
- Solicitudes de adopción.
- Administración de la plataforma.
- Registro y aprobación de refugios.

### Prioridad Media

Incluye funcionalidades complementarias
que mejoran la experiencia de uso:

- Búsqueda y filtros.
- Recuperación de contraseña.
- Gestión de perfil.
- Mascotas favoritas.
- Mensajes de contacto.
- Notificaciones.

---

## 4. Estado de Avance

Se utiliza la siguiente clasificación:

- **Finalizado:** funcionalidad comprobada.
- **Parcialmente probado:** algunas funciones
  fueron verificadas, pero falta comprobar otras.
- **En verificación:** funcionalidad que requiere
  completar sus pruebas.

### Resumen de Historias

| Estado | Cantidad | Porcentaje |
|---|---:|---:|
| Finalizado | 3 | 18,75 % |
| Parcialmente probado | 2 | 12,50 % |
| En verificación | 11 | 68,75 % |
| **Total** | **16** | **100 %** |

**Porcentaje de historias completamente verificadas:**
18,75 %.

Este porcentaje representa únicamente las historias
que se han comprobado completamente según la
información disponible.

No significa que el resto de las funcionalidades
no esté desarrollado.

---

## 5. Funcionalidades Comprobadas

Durante el desarrollo de RefugiPet se han
comprobado las siguientes funcionalidades:

- Registro de usuarios.
- Inicio de sesión.
- Consulta de mascotas.
- Acceso al panel administrativo.
- Publicación de mascotas desde administración.
- Visualización de mascotas publicadas
  desde una cuenta de usuario normal.
- Conexión del frontend y backend.
- Almacenamiento de datos en PostgreSQL.

También se realizó el despliegue del proyecto
utilizando Vercel, Render y Neon.

---

## 6. Actividades Pendientes de Verificación

Antes de la entrega final se deben comprobar:

- Funcionamiento completo de los filtros.
- Registro y aprobación de refugios.
- Publicación de mascotas desde refugios.
- Gestión completa de solicitudes de adopción.
- Recuperación de contraseña.
- Actualización de perfiles.
- Gestión de mascotas favoritas.
- Gestión de mensajes de contacto.
- Consulta de notificaciones.

Estas actividades deben contar con evidencias
para considerarse completamente aprobadas.

---

## 7. Justificación de Pendientes

### Gestión de Refugios

Se desarrollaron funcionalidades relacionadas
con el registro y administración de refugios.

Sin embargo, falta completar la verificación
de la aprobación y del acceso a las funciones
correspondientes a este rol.

### Solicitudes de Adopción

Se implementaron funcionalidades relacionadas
con el registro y gestión de adopciones.

Es necesario comprobar el proceso completo
desde el envío de la solicitud hasta
su aprobación o rechazo.

### Recuperación de Contraseña

Se configuró un servicio de correo electrónico
para permitir el restablecimiento de contraseñas.

La entrega de los mensajes en la versión
publicada requiere verificación.

### Funcionalidades Complementarias

Las funcionalidades de favoritos,
notificaciones, mensajes de contacto
y actualización del perfil requieren
pruebas adicionales antes de marcarse
como completamente finalizadas.

---

## 8. Relación con los Sprints

Las historias de usuario se pueden organizar
en los siguientes sprints:

| Sprint | Funcionalidades principales |
|---|---|
| Sprint 1 | Configuración inicial, registro e inicio de sesión |
| Sprint 2 | Administración y gestión de mascotas |
| Sprint 3 | Consulta, filtros y solicitudes de adopción |
| Sprint 4 | Registro y administración de refugios |
| Sprint 5 | Seguridad, perfiles y funciones complementarias |
| Sprint 6 | Pruebas, despliegue y documentación |

Esta distribución es una propuesta
de organización y debe ajustarse
a los registros históricos del equipo.

---

## 9. Retrospectiva General

Durante el desarrollo de RefugiPet
se identificaron diferentes aprendizajes.

### Aspectos Positivos

- Se logró integrar React con FastAPI.
- Se implementó PostgreSQL como base de datos.
- Se desarrollaron funcionalidades de autenticación.
- Se implementó un panel de administración.
- Se permitió publicar y consultar mascotas.
- Se consiguió publicar el proyecto en la nube.

### Dificultades Encontradas

- Problemas de conexión entre frontend y backend.
- Errores de configuración de dependencias.
- Diferencias entre la estructura local
  de PostgreSQL y la base de datos en Neon.
- Problemas de autenticación durante el despliegue.
- Errores en la configuración del envío de correos.

### Aprendizajes

- Importancia del control de versiones con Git.
- Necesidad de realizar pruebas frecuentes.
- Importancia de mantener actualizada
  la documentación del proyecto.
- Utilidad de los respaldos de base de datos.
- Necesidad de verificar el funcionamiento
  de cada módulo antes de su entrega.

---

## 10. Objetivo

Organizar y priorizar las funcionalidades
de RefugiPet para facilitar su desarrollo,
seguimiento y evaluación.

Este backlog sirve como referencia
para los sprints, las historias de usuario,
los criterios de aceptación y las pruebas.

---

## 11. Conclusión

El Product Backlog de RefugiPet permite
identificar las funcionalidades desarrolladas,
las que se han comprobado y las que necesitan
verificación adicional.

El proyecto cuenta con una versión funcional
publicada en la nube y con sus componentes
principales integrados.

Antes de la sustentación final se debe
completar la verificación de las funcionalidades
pendientes y consolidar sus evidencias.
