
# Diccionario de Datos - RefugiPet

## 1. Introducción

Este documento describe la estructura de la base de datos
del proyecto RefugiPet, una plataforma web para facilitar
la adopción responsable de mascotas.

La base de datos utiliza PostgreSQL, alojado en Neon.
El backend está desarrollado con FastAPI y utiliza
SQLAlchemy para gestionar la información.

## 2. Tabla: usuarios

Almacena la información de las personas registradas
en RefugiPet, incluyendo usuarios, administradores
y responsables de refugios.

| Campo | Tipo | Descripción |
|---|---|---|
| id | INTEGER (PK) | Identificador único del usuario |
| nombre | VARCHAR(100) | Nombre completo |
| correo | VARCHAR(150) | Correo electrónico único |
| password | VARCHAR(255) | Contraseña almacenada mediante hash |
| rol | VARCHAR(20) | Rol: usuario, admin o refugio |
| creado_en | TIMESTAMPTZ | Fecha de creación de la cuenta |

**Clave primaria:** id.

**Restricciones:** el correo debe ser único.
El nombre, correo, contraseña y rol son obligatorios.

**Valor predeterminado:** rol = "usuario".

---

## 3. Tabla: refugios

Almacena los refugios registrados en la plataforma
y su estado de aprobación.

| Campo | Tipo | Descripción |
|---|---|---|
| id | INTEGER (PK) | Identificador del refugio |
| usuario_id | INTEGER (FK) | Usuario responsable del refugio |
| nombre_refugio | VARCHAR(150) | Nombre del refugio |
| nombre_responsable | VARCHAR(100) | Persona encargada |
| telefono | VARCHAR(30) | Número de contacto |
| ciudad | VARCHAR(100) | Ciudad del refugio |
| direccion | VARCHAR(200) | Dirección del refugio |
| estado | VARCHAR(30) | Estado de aprobación |
| motivo_rechazo | TEXT | Justificación del rechazo |
| motivo_suspension | TEXT | Motivo de suspensión |
| creado_en | TIMESTAMPTZ | Fecha de registro |

**Clave primaria:** id.

**Clave foránea:** usuario_id → usuarios.id.

**Restricción:** usuario_id es único.

**Valor predeterminado:** estado = "pendiente".

Los estados utilizados por el sistema incluyen
pendiente, aprobado, rechazado y suspendido.

---

## 4. Tabla: mascotas

Almacena las mascotas publicadas para adopción.

| Campo | Tipo | Descripción |
|---|---|---|
| id | INTEGER (PK) | Identificador de la mascota |
| refugio_id | INTEGER (FK) | Refugio responsable, si aplica |
| nombre | VARCHAR(100) | Nombre de la mascota |
| tipo | VARCHAR(50) | Tipo de animal |
| edad | INTEGER | Edad registrada de la mascota |
| tamaño | VARCHAR(50) | Tamaño de la mascota |
| descripcion | TEXT | Información de la mascota |
| imagen | VARCHAR(500) | Dirección de la imagen |
| estado | VARCHAR(30) | Estado de disponibilidad |
| creado_en | TIMESTAMPTZ | Fecha de publicación |

**Clave primaria:** id.

**Clave foránea:** refugio_id → refugios.id.

**Valor predeterminado:** estado = "Disponible".

El campo refugio_id puede ser nulo, por ejemplo,
cuando una mascota es publicada desde administración
sin asociarla a un refugio.

Las imágenes pueden almacenarse externamente
en Cloudinary, mientras que la base de datos
guarda su dirección URL.

---

## 5. Tabla: adopciones

Almacena las solicitudes de adopción realizadas
por los usuarios.

| Campo | Tipo | Descripción |
|---|---|---|
| id | INTEGER (PK) | Identificador de la solicitud |
| usuario_id | INTEGER (FK) | Usuario solicitante |
| mascota_id | INTEGER (FK) | Mascota solicitada |
| telefono | VARCHAR(30) | Teléfono del solicitante |
| ciudad | VARCHAR(100) | Ciudad donde reside |
| vivienda | VARCHAR(50) | Tipo de vivienda |
| otras_mascotas | VARCHAR(10) | Indica si tiene otras mascotas |
| motivo | TEXT | Motivo para adoptar |
| experiencia_mascotas | TEXT | Experiencia con mascotas |
| convivencia | VARCHAR(200) | Información de convivencia |
| referencias | TEXT | Referencias adicionales |
| estado | VARCHAR(30) | Estado de la solicitud |
| motivo_rechazo | TEXT | Justificación del rechazo |
| fecha | TIMESTAMPTZ | Fecha de la solicitud |

**Clave primaria:** id.

**Claves foráneas:**
- usuario_id → usuarios.id.
- mascota_id → mascotas.id.

**Valor predeterminado:** estado = "Pendiente".

Los estados de las solicitudes son Pendiente,
Aprobada y Rechazada.

---

## 6. Tabla: contactos

Almacena los mensajes enviados por los visitantes
a través del formulario de contacto.

| Campo | Tipo | Descripción |
|---|---|---|
| id | INTEGER (PK) | Identificador del mensaje |
| nombre | VARCHAR(100) | Nombre del remitente |
| correo | VARCHAR(150) | Correo del remitente |
| asunto | VARCHAR(200) | Asunto del mensaje |
| mensaje | TEXT | Contenido del mensaje |
| estado | VARCHAR(30) | Estado de lectura |
| archivado | BOOLEAN | Indica si está archivado |
| leido_en | TIMESTAMPTZ | Fecha de lectura |
| respuesta_admin | TEXT | Respuesta del administrador |
| respondido_en | TIMESTAMPTZ | Fecha de respuesta |
| respondido_por | INTEGER (FK) | Administrador que respondió |
| fecha | TIMESTAMPTZ | Fecha de creación |

**Clave primaria:** id.

**Clave foránea:** respondido_por → usuarios.id.

**Valores predeterminados:**
- estado = "No leído".
- archivado = FALSE.

Permite consultar, responder y archivar
los mensajes recibidos.

---

## 7. Tabla: password_reset_tokens

Almacena los tokens utilizados para recuperar
contraseñas de forma segura.

| Campo | Tipo | Descripción |
|---|---|---|
| id | INTEGER (PK) | Identificador |
| usuario_id | INTEGER (FK) | Usuario solicitante |
| token_hash | VARCHAR(128) | Hash del token de recuperación |
| expira_en | TIMESTAMPTZ | Fecha de expiración |
| usado | BOOLEAN | Indica si ya fue utilizado |
| creado_en | TIMESTAMPTZ | Fecha de generación |

**Clave primaria:** id.

**Clave foránea:** usuario_id → usuarios.id.

**Restricción:** token_hash es único.

**Valor predeterminado:** usado = FALSE.

El sistema almacena el hash del token y no
el token original. Los enlaces de recuperación
tienen una vigencia de 30 minutos.

---

## 8. Tabla: favoritos

Permite que los usuarios guarden mascotas
en su lista de favoritos.

| Campo | Tipo | Descripción |
|---|---|---|
| id | INTEGER (PK) | Identificador del favorito |
| usuario_id | INTEGER (FK) | Usuario que guarda la mascota |
| mascota_id | INTEGER (FK) | Mascota seleccionada |
| creado_en | TIMESTAMPTZ | Fecha de registro |

**Clave primaria:** id.

**Claves foráneas:**
- usuario_id → usuarios.id.
- mascota_id → mascotas.id.

**Restricción:** un usuario no puede registrar
dos veces la misma mascota como favorita.

---

## 9. Tabla: notificaciones

Almacena las notificaciones internas
generadas por el sistema.

| Campo | Tipo | Descripción |
|---|---|---|
| id | INTEGER (PK) | Identificador |
| usuario_id | INTEGER (FK) | Usuario destinatario |
| titulo | VARCHAR(150) | Título de la notificación |
| mensaje | TEXT | Contenido de la notificación |
| tipo | VARCHAR(40) | Categoría de la notificación |
| leida | BOOLEAN | Indica si fue leída |
| enlace | VARCHAR(200) | Ruta relacionada |
| creado_en | TIMESTAMPTZ | Fecha de creación |

**Clave primaria:** id.

**Clave foránea:** usuario_id → usuarios.id.

**Valores predeterminados:**
- tipo = "info".
- leida = FALSE.

---

## 10. Relaciones entre tablas

Las relaciones principales de RefugiPet son:

| Tabla origen | Tabla destino | Relación |
|---|---|---|
| usuarios | refugios | Uno a uno |
| refugios | mascotas | Uno a muchos |
| usuarios | adopciones | Uno a muchos |
| mascotas | adopciones | Uno a muchos |
| usuarios | favoritos | Uno a muchos |
| mascotas | favoritos | Uno a muchos |
| usuarios | notificaciones | Uno a muchos |
| usuarios | password_reset_tokens | Uno a muchos |
| usuarios | contactos | Uno a muchos, para respuestas administrativas |

La relación entre refugios y mascotas es opcional,
porque una mascota puede no estar asociada a un refugio.

La relación entre usuarios y contactos corresponde
al administrador que responde el mensaje, si existe.

---

## 11. Tecnologías utilizadas

| Tecnología | Función |
|---|---|
| PostgreSQL | Sistema gestor de base de datos |
| Neon | Alojamiento de PostgreSQL en la nube |
| SQLAlchemy | Modelado y acceso a los datos |
| FastAPI | Backend de la aplicación |
| Docker | PostgreSQL durante el desarrollo local |
| Cloudinary | Almacenamiento externo de imágenes |

---

## 12. Conclusión

La base de datos de RefugiPet permite almacenar
y relacionar la información de usuarios,
refugios, mascotas, solicitudes de adopción,
mensajes, favoritos y notificaciones.

Se utiliza PostgreSQL para gestionar los datos
y Neon para mantener la base de datos en la nube.

Este diccionario documenta las entidades
definidas en el modelo de datos del proyecto.
