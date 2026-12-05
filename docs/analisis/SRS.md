
# Especificación de Requisitos del Software (SRS)

# Proyecto RefugiPet

**Programa:** Tecnólogo en Análisis y Desarrollo de Software (ADSO)  
**Ficha:** 3407187  
**Estado:** Versión funcional desplegada, en verificación final

---

## 1. Introducción

### 1.1 Propósito

El presente documento describe los requisitos funcionales
y no funcionales del sistema RefugiPet.

RefugiPet es una plataforma web desarrollada para facilitar
la adopción responsable de mascotas mediante la comunicación
entre adoptantes, refugios y administradores.

Este documento sirve como referencia para el desarrollo,
las pruebas, el mantenimiento y la evaluación final del sistema.

### 1.2 Alcance

RefugiPet contempla las siguientes funcionalidades:

- Registro de usuarios y autenticación.
- Gestión de perfiles de usuario.
- Registro de cuentas de refugio.
- Aprobación, rechazo y administración de refugios.
- Publicación y administración de mascotas.
- Consulta de mascotas disponibles.
- Búsqueda de mascotas mediante filtros.
- Registro y seguimiento de solicitudes de adopción.
- Administración de usuarios y solicitudes.
- Comunicación mediante mensajes de contacto.
- Recuperación de contraseñas por correo electrónico.
- Gestión de favoritos y notificaciones internas.

El sistema está dirigido a personas interesadas en adoptar
mascotas y a refugios que buscan encontrar hogares
responsables para los animales.

### 1.3 Definiciones

- **Usuario:** Persona registrada en la plataforma.
- **Adoptante:** Usuario interesado en adoptar una mascota.
- **Refugio:** Organización registrada que publica y gestiona
  mascotas de acuerdo con sus permisos.
- **Administrador:** Usuario encargado de supervisar
  el funcionamiento de RefugiPet.
- **Mascota:** Animal registrado y publicado en la plataforma.
- **Solicitud de adopción:** Petición de un usuario para adoptar
  una mascota disponible.
- **API:** Interfaz que permite la comunicación entre
  el frontend y el backend.
- **JWT:** Token utilizado para autenticar solicitudes.

Para las demás definiciones se utiliza el documento Glosario.md.

---

## 2. Descripción General

### 2.1 Perspectiva del producto

RefugiPet es una aplicación web que permite centralizar
la información de mascotas, refugios y solicitudes
de adopción.

Su arquitectura separa el frontend, el backend
y la base de datos.

Se utilizan las siguientes tecnologías:

| Componente | Tecnología |
|---|---|
| Frontend | React y Vite |
| Backend | Python y FastAPI |
| Base de datos | PostgreSQL |
| Acceso a los datos | SQLAlchemy |
| Alojamiento frontend | Vercel |
| Alojamiento backend | Render |
| Base de datos en la nube | Neon |
| Almacenamiento de imágenes | Cloudinary |
| Desarrollo local | Docker |
| Control de versiones | Git y GitHub |

### 2.2 Usuarios del sistema

#### Adoptante

Puede registrarse, iniciar sesión, consultar mascotas,
utilizar filtros de búsqueda y enviar solicitudes
de adopción.

#### Refugio

Puede registrar una cuenta y solicitar autorización
para utilizar las funcionalidades correspondientes
a la gestión de mascotas.

Su acceso al panel está sujeto a la aprobación
del administrador.

#### Administrador

Tiene permisos para supervisar la plataforma
y gestionar usuarios, mascotas, refugios,
solicitudes de adopción y mensajes.

### 2.3 Restricciones

- El sistema requiere conexión a Internet para utilizar
  la versión publicada en la nube.
- Las funcionalidades protegidas requieren autenticación.
- Los permisos dependen del rol del usuario.
- La base de datos utiliza PostgreSQL.
- La comunicación entre frontend y backend se realiza
  mediante una API REST.
- Los servicios gratuitos de alojamiento pueden presentar
  tiempos de activación y límites de recursos.
- Las contraseñas no deben almacenarse en texto plano.

---

## 3. Requisitos Funcionales

Los requisitos funcionales describen las acciones
que debe realizar RefugiPet.

### 3.1 Gestión de usuarios

**RF-01. Registro de usuarios**

El sistema debe permitir que una persona cree una cuenta
ingresando su nombre, correo electrónico y contraseña.

**RF-02. Inicio de sesión**

El sistema debe permitir que los usuarios registrados
inicien sesión mediante correo electrónico y contraseña.

**RF-03. Validación de cuentas**

El sistema debe verificar que no existan correos
electrónicos duplicados durante el registro.

**RF-04. Gestión de perfil**

El sistema debe permitir que el usuario autenticado
consulte y actualice los datos de perfil autorizados.

**RF-05. Cambio de contraseña**

El sistema debe permitir cambiar la contraseña
mediante la validación de la contraseña actual.

**RF-06. Recuperación de contraseña**

El sistema debe permitir solicitar un enlace temporal
para restablecer una contraseña olvidada.

### 3.2 Gestión de refugios

**RF-07. Registro de refugios**

El sistema debe permitir registrar una cuenta de refugio
con los datos de la organización y su responsable.

**RF-08. Aprobación de refugios**

El administrador debe poder aprobar o rechazar
las solicitudes de registro de refugios.

**RF-09. Control de acceso de refugios**

El sistema debe restringir el acceso a las funciones
del refugio mientras su registro esté pendiente,
rechazado o suspendido.

**RF-10. Panel de refugio**

El sistema debe proporcionar a los refugios autorizados
un panel para administrar sus funcionalidades.

### 3.3 Gestión de mascotas

**RF-11. Registro de mascotas**

El administrador y los refugios autorizados,
según sus permisos, deben poder registrar mascotas.

**RF-12. Consulta de mascotas**

El sistema debe mostrar las mascotas registradas
y su información general.

**RF-13. Búsqueda y filtros**

El sistema debe permitir buscar y filtrar mascotas
por criterios disponibles, como tipo, edad y tamaño.

**RF-14. Actualización de mascotas**

Los usuarios autorizados deben poder editar
la información de las mascotas.

**RF-15. Eliminación de mascotas**

Los usuarios autorizados deben poder eliminar
registros de mascotas conforme a los permisos
y las restricciones de la base de datos.

**RF-16. Gestión de imágenes**

El sistema debe permitir cargar imágenes
de mascotas y asociarlas a sus registros.

**RF-17. Estado de disponibilidad**

El sistema debe identificar el estado
de disponibilidad de cada mascota.

### 3.4 Gestión de adopciones

**RF-18. Solicitud de adopción**

El usuario autenticado debe poder enviar
una solicitud para adoptar una mascota.

**RF-19. Registro de información de adopción**

El sistema debe almacenar los datos requeridos
para evaluar una solicitud de adopción.

**RF-20. Consulta de solicitudes**

El usuario debe poder consultar sus solicitudes,
de acuerdo con las funciones disponibles para su rol.

**RF-21. Gestión de solicitudes**

El administrador debe poder revisar y actualizar
el estado de las solicitudes de adopción.

**RF-22. Estados de adopción**

El sistema debe permitir gestionar solicitudes
en estado Pendiente, Aprobada o Rechazada.

### 3.5 Administración y comunicación

**RF-23. Panel de administración**

El sistema debe proporcionar un panel de administración
para gestionar los módulos principales de RefugiPet.

**RF-24. Gestión de usuarios**

El administrador debe poder consultar
la información de los usuarios registrados.

**RF-25. Mensajes de contacto**

El sistema debe permitir recibir mensajes enviados
desde el formulario de contacto.

**RF-26. Administración de mensajes**

El administrador debe poder consultar, responder,
marcar como leídos y archivar mensajes.

**RF-27. Favoritos**

El sistema debe permitir a los usuarios guardar
mascotas en su lista de favoritos.

**RF-28. Notificaciones**

El sistema debe permitir almacenar
y consultar notificaciones internas.

---

## 4. Requisitos No Funcionales

Los requisitos no funcionales describen las condiciones
de calidad que debe cumplir el sistema.

### RNF-01. Seguridad de contraseñas

Las contraseñas deben almacenarse mediante
algoritmos seguros de hash, evitando guardar
contraseñas en texto plano.

**Verificación:** consultar el modelo de autenticación
y realizar pruebas de registro e inicio de sesión.

### RNF-02. Control de acceso

El sistema debe restringir las funciones
administrativas según el rol del usuario.

**Verificación:** intentar acceder a operaciones
protegidas mediante cuentas sin autorización.

### RNF-03. Autenticación segura

Las solicitudes protegidas deben utilizar
mecanismos de autenticación basados en tokens.

**Verificación:** realizar peticiones con
y sin un token válido.

### RNF-04. Rendimiento

Como objetivo de calidad, las operaciones comunes
de consulta deben responder en menos de 3 segundos
en condiciones normales, con el backend activo.

**Verificación:** realizar pruebas de tiempo
de respuesta sobre los endpoints principales.

**Observación:** esta meta debe medirse.
El plan gratuito puede presentar demoras cuando
el backend se reactiva después de estar inactivo.

### RNF-05. Usabilidad

La interfaz debe ser clara, comprensible
y permitir que los usuarios identifiquen
las funciones principales.

**Verificación:** realizar pruebas de navegación
y uso de formularios.

### RNF-06. Compatibilidad

La plataforma debe funcionar correctamente
en las versiones modernas de navegadores
como Chrome, Edge y Firefox.

**Verificación:** ejecutar pruebas en diferentes
navegadores y dispositivos.

### RNF-07. Diseño adaptable

La interfaz debe adaptarse a diferentes tamaños
de pantalla, incluyendo computadores y celulares.

**Verificación:** comprobar la visualización
de los formularios, menús y paneles
en diferentes resoluciones.

### RNF-08. Integridad de datos

La base de datos debe mantener la relación
entre usuarios, refugios, mascotas y adopciones
mediante claves primarias y foráneas.

**Verificación:** revisar las restricciones
de PostgreSQL y ejecutar pruebas de integridad.

### RNF-09. Mantenibilidad

El código debe mantenerse organizado
por componentes, módulos y responsabilidades
para facilitar las correcciones y mejoras.

**Verificación:** revisar la estructura
del frontend y del backend.

### RNF-10. Escalabilidad

La arquitectura debe permitir ampliar
las funcionalidades y recursos del sistema
sin necesidad de reconstruirlo completamente.

**Verificación:** evaluar la separación
entre frontend, backend y base de datos.

### RNF-11. Disponibilidad

La aplicación debe estar publicada
en plataformas accesibles por Internet.

**Verificación:** ingresar al sistema
desde un dispositivo externo.

**Observación:** la disponibilidad continua
depende de los límites y condiciones
de los servicios de alojamiento utilizados.

### RNF-12. Respaldo de información

Se debe contar con procedimientos
para realizar copias de seguridad
y recuperar la información de la base de datos.

**Verificación:** documentar y comprobar
el procedimiento de respaldo y restauración.

---

## 5. Arquitectura del Sistema

RefugiPet utiliza una arquitectura web
con separación de responsabilidades.

### 5.1 Frontend

Desarrollado con React y Vite.

Se encarga de mostrar las interfaces,
formularios, listados y paneles
de los diferentes usuarios.

Está publicado en Vercel.

### 5.2 Backend

Desarrollado con Python y FastAPI.

Procesa las solicitudes, aplica
las reglas del negocio, gestiona
la autenticación y consulta la base de datos.

Está publicado en Render.

### 5.3 Base de datos

Se utiliza PostgreSQL para almacenar
los registros del sistema.

La base de datos publicada
está alojada en Neon.

### 5.4 Almacenamiento de imágenes

Se utiliza Cloudinary para almacenar
las imágenes cargadas de las mascotas.

PostgreSQL almacena las direcciones
correspondientes a esas imágenes.

### 5.5 Comunicación entre componentes

El usuario accede al frontend mediante
un navegador web.

React envía solicitudes HTTP/HTTPS
a los endpoints del backend FastAPI.

El backend procesa las solicitudes,
aplica las validaciones necesarias
y consulta PostgreSQL mediante SQLAlchemy.

Los resultados son enviados al frontend
para mostrarlos al usuario.

---

## 6. Casos de Uso Principales

| ID | Caso de uso | Actor |
|---|---|---|
| CU-01 | Registrarse en RefugiPet | Visitante |
| CU-02 | Iniciar sesión | Usuario, refugio, administrador |
| CU-03 | Actualizar perfil | Usuario autenticado |
| CU-04 | Recuperar contraseña | Usuario registrado |
| CU-05 | Consultar mascotas | Visitante o usuario |
| CU-06 | Buscar mascotas | Visitante o usuario |
| CU-07 | Solicitar adopción | Adoptante |
| CU-08 | Consultar solicitudes | Adoptante |
| CU-09 | Registrar refugio | Representante de refugio |
| CU-10 | Aprobar o rechazar refugio | Administrador |
| CU-11 | Gestionar mascotas | Administrador o refugio autorizado |
| CU-12 | Gestionar solicitudes de adopción | Administrador |
| CU-13 | Administrar usuarios | Administrador |
| CU-14 | Enviar mensaje de contacto | Visitante o usuario |
| CU-15 | Gestionar mensajes | Administrador |
| CU-16 | Consultar favoritos | Usuario autenticado |
| CU-17 | Consultar notificaciones | Usuario autenticado |

---

## 7. Estado de Implementación

El proyecto cuenta con una versión
funcional desplegada en la nube.

### Funcionalidades comprobadas

- Registro de usuarios.
- Inicio de sesión.
- Acceso al panel de administración.
- Publicación de mascotas desde administración.
- Visualización de mascotas desde una cuenta normal.
- Conexión entre frontend, backend y base de datos.
- Despliegue del frontend en Vercel.
- Despliegue del backend en Render.
- Uso de PostgreSQL en Neon.

### Funcionalidades pendientes de verificación final

- Registro, aprobación y acceso completo de refugios.
- Gestión de solicitudes de adopción.
- Recuperación de contraseñas en producción.
- Funcionamiento completo del módulo de favoritos.
- Funcionamiento completo de las notificaciones.
- Envío y gestión de mensajes de contacto.
- Compatibilidad y funcionamiento en distintos dispositivos.

Estas funcionalidades forman parte de los requisitos
del sistema, pero requieren pruebas adicionales
para confirmar su funcionamiento completo.

---

## 8. Conclusión

RefugiPet es una plataforma web diseñada
para facilitar la adopción responsable
de mascotas mediante la gestión de usuarios,
refugios, publicaciones y solicitudes.

El proyecto utiliza React, FastAPI
y PostgreSQL, además de servicios
en la nube para su despliegue.

La aplicación cuenta con funcionalidades
principales desarrolladas y una versión
accesible por Internet.

Este documento permite mantener organizados
los requisitos del proyecto y sirve como referencia
para continuar las verificaciones, corregir
posibles errores y preparar la sustentación final.
