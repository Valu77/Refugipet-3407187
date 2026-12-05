
# PRODUCT BACKLOG FINAL - REFUGIPET

## Información General

**Proyecto:** RefugiPet - Plataforma Web de Adopción de Mascotas  
**Programa:** Tecnólogo en Análisis y Desarrollo de Software (ADSO)  
**Ficha:** 3407187  
**Institución:** Servicio Nacional de Aprendizaje (SENA)  
**Metodología de referencia:** Scrum  
**Etapa:** Cierre de la etapa lectiva  
**Año:** 2026  

---

# 1. Introducción

El presente documento contiene el Product Backlog
final del proyecto RefugiPet, una plataforma web
desarrollada para facilitar la adopción responsable
de mascotas.

El Product Backlog permite organizar las historias
de usuario, establecer prioridades, estimar el
esfuerzo de desarrollo y realizar seguimiento
a las funcionalidades del sistema.

Durante el desarrollo de RefugiPet se trabajó
en diferentes módulos, como el registro de usuarios,
la autenticación, la administración de mascotas,
las solicitudes de adopción y la gestión de refugios.

También se implementó una arquitectura que integra
el frontend, el backend y una base de datos
PostgreSQL alojada en la nube.

Este documento presenta las funcionalidades
desarrolladas, el avance estimado del proyecto,
las actividades que requieren verificación
y los aprendizajes obtenidos durante la formación.

---

# 2. Objetivo General

Organizar y evaluar las funcionalidades del proyecto
RefugiPet mediante un Product Backlog final que permita
identificar el avance alcanzado, las actividades
pendientes y los resultados del proceso de desarrollo.

## 2.1 Objetivos Específicos

- Identificar las historias de usuario del sistema.
- Establecer las prioridades de cada funcionalidad.
- Registrar las estimaciones de esfuerzo.
- Diferenciar las funcionalidades comprobadas
  de las pendientes de verificación.
- Presentar una estimación del avance técnico.
- Justificar las actividades que faltan por completar.
- Identificar las dificultades del desarrollo.
- Realizar una retrospectiva de los cuatro trimestres.
- Establecer las actividades necesarias para
  el cierre del proyecto.

---

# 3. Descripción del Proyecto

RefugiPet es una plataforma web que busca facilitar
la conexión entre personas interesadas en adoptar
mascotas y organizaciones dedicadas a su cuidado.

El sistema contempla tres tipos principales
de usuarios:

**Adoptante:** puede registrarse, iniciar sesión,
consultar mascotas y solicitar adopciones.

**Refugio:** puede registrar su organización y,
cuando esté autorizado, acceder a las funciones
correspondientes a la gestión de mascotas.

**Administrador:** supervisa la plataforma,
gestiona mascotas, usuarios, refugios y
solicitudes de adopción.

## 3.1 Tecnologías Utilizadas

| Componente | Tecnología |
|---|---|
| Frontend | React, Vite, JavaScript y CSS |
| Backend | Python y FastAPI |
| Base de datos | PostgreSQL |
| Acceso a datos | SQLAlchemy |
| Autenticación | JWT y hash de contraseñas |
| Base de datos en la nube | Neon |
| Despliegue frontend | Vercel |
| Despliegue backend | Render |
| Almacenamiento de imágenes | Cloudinary |
| Desarrollo local | Docker |
| Control de versiones | Git y GitHub |
| Editor de código | Visual Studio Code |

---

# 4. Product Backlog

El siguiente Product Backlog contiene las historias
de usuario relacionadas con las funcionalidades
principales y complementarias de RefugiPet.

Los puntos representan estimaciones relativas
del esfuerzo de cada historia.

| ID | Historia de Usuario | Prioridad | Puntos | Estado |
|---|---|---|---|---|
| HU-001 | Registro de usuarios | Alta | 5 | Completado |
| HU-002 | Inicio de sesión | Alta | 3 | Completado |
| HU-003 | Consultar mascotas | Alta | 5 | Completado |
| HU-004 | Buscar mascotas mediante filtros | Media | 3 | En verificación |
| HU-005 | Solicitar adopción | Alta | 8 | En verificación |
| HU-006 | Registrar mascotas | Alta | 8 | Parcialmente comprobado |
| HU-007 | Gestionar solicitudes de adopción | Alta | 8 | En verificación |
| HU-008 | Administrar la plataforma | Alta | 13 | Parcialmente comprobado |
| HU-009 | Registrar refugios | Alta | 5 | En verificación |
| HU-010 | Aprobar o rechazar refugios | Alta | 8 | En verificación |
| HU-011 | Recuperar contraseña | Media | 5 | En verificación |
| HU-012 | Gestionar perfil | Media | 3 | En verificación |
| HU-013 | Guardar mascotas favoritas | Media | 5 | En verificación |
| HU-014 | Enviar mensajes de contacto | Media | 3 | En verificación |
| HU-015 | Gestionar mensajes de contacto | Media | 5 | En verificación |
| HU-016 | Consultar notificaciones | Media | 3 | En verificación |
| **TOTAL** | **16 historias** | | **90** | |

Los puntos de las historias HU-001 a HU-008
se conservaron del backlog original.

Los puntos de las historias HU-009 a HU-016
son estimaciones propuestas que deben validarse
con el equipo de desarrollo.

---

# 5. Priorización de Funcionalidades

Para organizar el desarrollo de RefugiPet
se establecieron dos niveles principales
de prioridad.

## 5.1 Prioridad Alta

Corresponde a las funcionalidades necesarias
para el funcionamiento principal del sistema.

Entre ellas se encuentran:

- Registro de usuarios.
- Inicio de sesión.
- Consulta de mascotas.
- Registro y publicación de mascotas.
- Solicitudes de adopción.
- Gestión de solicitudes.
- Panel de administración.
- Registro y aprobación de refugios.

Estas funcionalidades son importantes porque
permiten desarrollar el proceso principal
de adopción de mascotas.

## 5.2 Prioridad Media

Corresponde a las funcionalidades que complementan
el sistema y mejoran la experiencia de los usuarios.

Entre ellas se encuentran:

- Búsqueda mediante filtros.
- Recuperación de contraseñas.
- Actualización de perfiles.
- Mascotas favoritas.
- Mensajes de contacto.
- Notificaciones internas.

Estas funcionalidades ayudan a mejorar
la usabilidad y el seguimiento de los procesos.

---

# 6. Avance General del Proyecto

Teniendo en cuenta las funcionalidades desarrolladas,
la integración entre los componentes y las pruebas
realizadas, se estima que RefugiPet presenta
un avance técnico aproximado del 85 %.

| Concepto | Porcentaje |
|---|---:|
| Avance técnico estimado | 85 % |
| Trabajo técnico restante estimado | 15 % |
| Total | 100 % |

**Importante:** este porcentaje es una estimación
general del avance del desarrollo.

No representa el porcentaje exacto de historias
aprobadas ni un resultado de pruebas automatizadas.

El avance definitivo deberá actualizarse
con las evidencias y verificaciones del equipo.

## 6.1 Principales Avances

Entre los resultados obtenidos se encuentran:

- Desarrollo de la página principal.
- Registro de usuarios.
- Inicio de sesión.
- Autenticación mediante JWT.
- Panel de administración.
- Publicación y consulta de mascotas.
- Integración entre React y FastAPI.
- Implementación de PostgreSQL.
- Migración de la base de datos a Neon.
- Publicación del frontend en Vercel.
- Publicación del backend en Render.
- Integración de Cloudinary para imágenes.
- Corrección de errores de conexión.
- Actualización de la documentación técnica.

## 6.2 Funcionalidades Comprobadas

Durante las pruebas realizadas se confirmó:

- Creación de cuentas de usuario.
- Inicio de sesión con cuentas nuevas.
- Acceso al panel de administración.
- Publicación de mascotas desde administración.
- Visualización de mascotas desde otra cuenta.
- Almacenamiento y consulta de información
  mediante la base de datos en la nube.
- Acceso a la aplicación publicada.

Estas pruebas demuestran el funcionamiento
de componentes importantes del sistema.

---

# 7. Seguimiento de Historias de Usuario

Además del avance técnico estimado, se presenta
el seguimiento de las 16 historias de usuario.

| Clasificación | Historias | Cantidad |
|---|---|---:|
| Completadas y comprobadas | HU-001, HU-002, HU-003 | 3 |
| Parcialmente comprobadas | HU-006, HU-008 | 2 |
| Pendientes de verificación completa | HU-004, HU-005, HU-007, HU-009 a HU-016 | 11 |
| **Total** | | **16** |

El porcentaje de historias completamente
comprobadas es:

3 / 16 × 100 = 18,75 %

Este resultado es diferente del 85 % de avance
técnico estimado.

El 18,75 % corresponde a las historias que
podemos considerar completamente verificadas
con la evidencia confirmada hasta el momento.

Las demás historias pueden estar desarrolladas
total o parcialmente, pero requieren completar
sus pruebas y registrar los resultados.

Por esta razón, no deben confundirse
los indicadores de desarrollo y verificación.

---

# 8. Actividades Pendientes y Justificación

El trabajo técnico restante se relaciona
principalmente con la verificación de
funcionalidades y las mejoras finales.

## 8.1 Gestión de Refugios

El sistema contempla el registro de refugios,
sus estados de aprobación y el acceso
a funcionalidades específicas.

**Pendiente:**

- Probar el registro de un refugio.
- Aprobarlo desde el panel administrativo.
- Iniciar sesión con la cuenta aprobada.
- Comprobar el acceso a su panel.
- Verificar la publicación de mascotas.

**Justificación:**

Este módulo requiere comprobar el flujo completo
y las restricciones de permisos antes
de considerarlo totalmente finalizado.

## 8.2 Solicitudes de Adopción

RefugiPet contempla el registro
y la administración de solicitudes de adopción.

**Pendiente:**

- Enviar solicitudes desde una cuenta adoptante.
- Consultar las solicitudes registradas.
- Aprobar o rechazar solicitudes.
- Verificar los cambios de estado.
- Comprobar que los datos se almacenen correctamente.

**Justificación:**

Es necesario confirmar todas las etapas del proceso,
no solamente la existencia del formulario.

## 8.3 Recuperación de Contraseñas

Se desarrolló un mecanismo de recuperación
mediante enlaces temporales enviados por correo.

**Pendiente:**

- Comprobar la recepción del correo.
- Abrir el enlace de recuperación.
- Registrar una contraseña nueva.
- Iniciar sesión con la nueva contraseña.
- Verificar la expiración y el uso único del enlace.

**Justificación:**

Durante el despliegue se presentaron dificultades
relacionadas con el servicio de correo electrónico.

Es necesario confirmar su funcionamiento
completo en producción.

## 8.4 Funcionalidades Complementarias

**Pendiente:**

- Verificar favoritos.
- Comprobar notificaciones.
- Probar la gestión de mensajes de contacto.
- Revisar la actualización del perfil.
- Completar pruebas de búsqueda y filtros.

**Justificación:**

Estas funcionalidades requieren evidencias
de prueba para confirmar que cumplen
sus criterios de aceptación.

## 8.5 Pruebas Finales

**Pendiente:**

- Realizar pruebas entre diferentes roles.
- Comprobar permisos de acceso.
- Probar la aplicación en celulares.
- Verificar compatibilidad con navegadores.
- Medir tiempos de respuesta.
- Consolidar las matrices de pruebas.

**Justificación:**

Las pruebas finales permiten identificar
errores restantes y comprobar el cumplimiento
de los requisitos funcionales y no funcionales.

---

# 9. Retrospectiva de los Cuatro Trimestres

Esta retrospectiva organiza los principales
aprendizajes y actividades de RefugiPet
por etapas de formación.

La distribución debe validarse con las
evidencias y fechas reales del equipo.

## 9.1 Primer Trimestre - Análisis

### Actividades

Durante la etapa de análisis se identificó
la necesidad de contar con una plataforma
que facilitara la adopción responsable
de mascotas.

Se planteó RefugiPet como una solución web
para conectar personas interesadas
en adoptar con mascotas disponibles.

Las actividades principales fueron:

- Identificación del problema.
- Definición de objetivos.
- Identificación de usuarios.
- Definición del alcance.
- Requisitos funcionales.
- Requisitos no funcionales.
- Historias de usuario.

### Aspectos Positivos

Se estableció una idea de proyecto
con una problemática y un público objetivo.

### Dificultades

Fue necesario definir las funcionalidades
principales y organizar el alcance del sistema.

### Aprendizajes

Comprendimos que antes de programar
es importante analizar las necesidades
de los usuarios y definir los requisitos.

---

## 9.2 Segundo Trimestre - Diseño

### Actividades

Durante esta etapa se trabajó
en la organización de los componentes
y la estructura del sistema.

Las actividades principales fueron:

- Diseño de interfaces.
- Estructura de la base de datos.
- Diagrama entidad-relación.
- Diagrama de casos de uso.
- Diagrama de procesos.
- Arquitectura del sistema.
- Diccionario de datos.
- Organización del Product Backlog.

### Aspectos Positivos

Se logró establecer una estructura
para orientar el desarrollo.

### Dificultades

Fue necesario revisar las relaciones
entre entidades y organizar la información
de acuerdo con las funcionalidades requeridas.

### Aprendizajes

Aprendimos que los diagramas y la documentación
permiten comprender mejor un sistema
y facilitan su programación.

---

## 9.3 Tercer Trimestre - Desarrollo

### Actividades

Durante esta etapa se avanzó
en la construcción de RefugiPet.

Las actividades principales fueron:

- Configuración del frontend con React y Vite.
- Desarrollo del backend con FastAPI.
- Creación de modelos con SQLAlchemy.
- Implementación de PostgreSQL.
- Registro de usuarios.
- Inicio de sesión.
- Panel administrativo.
- Gestión de mascotas.
- Integración de los componentes.

### Aspectos Positivos

Se consiguió desarrollar funcionalidades
que permiten interactuar con el sistema
y almacenar información.

### Dificultades

Se presentaron errores relacionados
con dependencias, autenticación,
configuración y conexión entre servicios.

### Aprendizajes

Fortalecimos conocimientos de programación,
bases de datos, API REST y control de versiones.

También aprendimos la importancia
de realizar pruebas mientras se desarrolla.

---

## 9.4 Cuarto Trimestre - Implantación y Calidad

### Actividades

Durante esta etapa se avanzó
en la publicación del proyecto
y en la corrección de errores.

Entre las actividades realizadas se encuentran:

- Configuración del backend en Render.
- Publicación del frontend en Vercel.
- Migración de PostgreSQL a Neon.
- Integración de Cloudinary.
- Configuración de variables de entorno.
- Solución de problemas CORS.
- Corrección de errores de autenticación.
- Ajustes de la base de datos.
- Pruebas del panel administrativo.
- Pruebas de registro de usuarios.
- Pruebas de publicación de mascotas.
- Actualización de la documentación.

### Aspectos Positivos

Se logró publicar una versión funcional
del proyecto en Internet.

Esto permitió utilizar RefugiPet
sin necesidad de mantener encendido
un computador local.

### Dificultades

Se presentaron problemas de configuración,
diferencias entre la estructura de las
bases de datos y errores de conexión.

También se identificaron dificultades
en el envío de correos electrónicos.

### Aprendizajes

Aprendimos que publicar una aplicación
requiere configurar diferentes servicios
y comprobar su comunicación.

También comprendimos la importancia
de mantener respaldos y verificar
los cambios antes de publicarlos.

---

# 10. Dificultades Generales del Proyecto

Durante el desarrollo de RefugiPet
se identificaron diferentes dificultades:

| Dificultad | Acción realizada |
|---|---|
| Errores de dependencias | Instalación y actualización de paquetes |
| Fallos de autenticación | Revisión de la validación de credenciales |
| Problemas de conexión | Corrección de las URL del backend |
| Errores CORS | Ajustes y diagnóstico de solicitudes |
| Diferencias en PostgreSQL | Actualización de columnas en Neon |
| Problemas de despliegue | Configuración de Render y Vercel |
| Almacenamiento de imágenes | Integración con Cloudinary |
| Envío de correos | Configuración de Brevo |
| Documentación desactualizada | Revisión de archivos Markdown |

Estas dificultades permitieron mejorar
nuestro conocimiento sobre desarrollo web
y resolución de problemas técnicos.

---

# 11. Mejoras Propuestas

Para continuar mejorando RefugiPet
se plantean las siguientes actividades:

1. Completar la verificación del panel de refugios.
2. Probar el proceso completo de adopción.
3. Confirmar el funcionamiento de recuperación
   de contraseñas.
4. Optimizar los tiempos de respuesta.
5. Realizar más pruebas en dispositivos móviles.
6. Revisar permisos y seguridad de los endpoints.
7. Completar las evidencias de calidad.
8. Mantener actualizada la documentación.
9. Establecer procedimientos de respaldo.
10. Preparar la sustentación final del proyecto.

---

# 12. Lecciones Aprendidas

Durante el desarrollo de RefugiPet
se fortalecieron conocimientos relacionados
con el análisis, diseño, programación,
bases de datos y despliegue.

Entre las principales lecciones se encuentran:

- Es importante planificar antes de programar.
- Los requisitos deben actualizarse cuando
  cambian las funcionalidades.
- Git y GitHub facilitan el trabajo colaborativo.
- Las pruebas permiten detectar errores
  antes de entregar el sistema.
- Los respaldos ayudan a proteger los datos.
- La seguridad debe considerarse durante
  todo el desarrollo.
- Los servicios en la nube requieren
  una configuración adecuada.
- La documentación debe coincidir
  con el funcionamiento real del proyecto.

---

# 13. Conclusiones

El Product Backlog permitió organizar
las principales funcionalidades de RefugiPet
y realizar seguimiento a su desarrollo.

Se logró avanzar desde el análisis inicial
hasta contar con una aplicación web
publicada en la nube.

Entre los resultados importantes se encuentran
la implementación del registro de usuarios,
inicio de sesión, panel administrativo,
gestión de mascotas y conexión
entre frontend, backend y PostgreSQL.

El proyecto presenta un avance técnico
estimado del 85 %.

Este porcentaje reconoce el trabajo realizado,
pero también identifica la necesidad
de completar las pruebas y mejoras restantes.

La experiencia de desarrollo permitió fortalecer
los conocimientos adquiridos durante la formación
en Análisis y Desarrollo de Software del SENA.

---

# 14. Recomendaciones Finales

Antes de entregar definitivamente RefugiPet,
se recomienda:

- Validar el estado de las historias del backlog.
- Completar las pruebas funcionales pendientes.
- Registrar evidencias de funcionamiento.
- Revisar los criterios de aceptación.
- Actualizar el porcentaje final con datos
  comprobables.
- Consolidar el informe de pruebas.
- Preparar la sustentación.
- Mantener una copia de seguridad
  del proyecto y su base de datos.

---

**Proyecto:** RefugiPet  
**Programa:** Tecnólogo en Análisis y Desarrollo de Software  
**Ficha:** 3407187  
**Institución:** SENA  
**Año:** 2026
