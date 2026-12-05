
# Diagrama Entidad-Relación (DER) - RefugiPet

## 1. Descripción

El Diagrama Entidad-Relación (DER) representa la
estructura de la base de datos de RefugiPet, sus
entidades, atributos principales y relaciones.

RefugiPet utiliza PostgreSQL como sistema gestor
de base de datos, alojado en Neon.

El backend utiliza SQLAlchemy para definir los
modelos y trabajar con la información.

---

## 2. Entidades del Sistema

### 2.1 Usuario

**Tabla:** usuarios

Almacena los datos de las personas registradas
en la plataforma.

Atributos principales:
- id (PK)
- nombre
- correo
- password
- rol
- creado_en

Los roles contemplados son usuario, admin y refugio.

### 2.2 Refugio

**Tabla:** refugios

Almacena la información de los refugios registrados,
incluyendo su responsable y estado de aprobación.

Atributos principales:
- id (PK)
- usuario_id (FK)
- nombre_refugio
- nombre_responsable
- telefono
- ciudad
- direccion
- estado
- motivo_rechazo
- motivo_suspension
- creado_en

Cada refugio está asociado a una cuenta de usuario.

### 2.3 Mascota

**Tabla:** mascotas

Almacena la información de los animales
registrados en RefugiPet.

Atributos principales:
- id (PK)
- refugio_id (FK, opcional)
- nombre
- tipo
- edad
- tamaño
- descripcion
- imagen
- estado
- creado_en

Una mascota puede estar asociada a un refugio
o ser publicada sin asociación a uno.

### 2.4 Adopción

**Tabla:** adopciones

Registra las solicitudes de adopción realizadas
por los usuarios.

Atributos principales:
- id (PK)
- usuario_id (FK)
- mascota_id (FK)
- telefono
- ciudad
- vivienda
- otras_mascotas
- motivo
- experiencia_mascotas
- convivencia
- referencias
- estado
- motivo_rechazo
- fecha

Cada adopción corresponde a un usuario
y una mascota.

### 2.5 Contacto

**Tabla:** contactos

Almacena los mensajes recibidos desde el
formulario de contacto.

Atributos principales:
- id (PK)
- nombre
- correo
- asunto
- mensaje
- estado
- archivado
- leido_en
- respuesta_admin
- respondido_en
- respondido_por (FK, opcional)
- fecha

### 2.6 Favorito

**Tabla:** favoritos

Registra las mascotas guardadas como favoritas
por los usuarios.

Atributos principales:
- id (PK)
- usuario_id (FK)
- mascota_id (FK)
- creado_en

Un usuario no puede guardar dos veces la misma
mascota como favorita.

### 2.7 Notificación

**Tabla:** notificaciones

Almacena las notificaciones internas enviadas
a los usuarios de RefugiPet.

Atributos principales:
- id (PK)
- usuario_id (FK)
- titulo
- mensaje
- tipo
- leida
- enlace
- creado_en

### 2.8 Token de recuperación

**Tabla:** password_reset_tokens

Almacena los tokens utilizados para restablecer
contraseñas de manera segura.

Atributos principales:
- id (PK)
- usuario_id (FK)
- token_hash
- expira_en
- usado
- creado_en

---

## 3. Diagrama Entidad-Relación

El siguiente diagrama representa las ocho tablas
definidas en los modelos principales del sistema.

```mermaid
erDiagram

    usuarios {
        INTEGER id PK
        VARCHAR nombre
        VARCHAR correo UK
        VARCHAR password
        VARCHAR rol
        TIMESTAMPTZ creado_en
    }

    refugios {
        INTEGER id PK
        INTEGER usuario_id FK,UK
        VARCHAR nombre_refugio
        VARCHAR nombre_responsable
        VARCHAR telefono
        VARCHAR ciudad
        VARCHAR direccion
        VARCHAR estado
        TEXT motivo_rechazo
        TEXT motivo_suspension
        TIMESTAMPTZ creado_en
    }

    mascotas {
        INTEGER id PK
        INTEGER refugio_id FK
        VARCHAR nombre
        VARCHAR tipo
        INTEGER edad
        VARCHAR tamaño
        TEXT descripcion
        VARCHAR imagen
        VARCHAR estado
        TIMESTAMPTZ creado_en
    }

    adopciones {
        INTEGER id PK
        INTEGER usuario_id FK
        INTEGER mascota_id FK
        VARCHAR telefono
        VARCHAR ciudad
        VARCHAR vivienda
        VARCHAR otras_mascotas
        TEXT motivo
        TEXT experiencia_mascotas
        VARCHAR convivencia
        TEXT referencias
        VARCHAR estado
        TEXT motivo_rechazo
        TIMESTAMPTZ fecha
    }

    contactos {
        INTEGER id PK
        VARCHAR nombre
        VARCHAR correo
        VARCHAR asunto
        TEXT mensaje
        VARCHAR estado
        BOOLEAN archivado
        TIMESTAMPTZ leido_en
        TEXT respuesta_admin
        TIMESTAMPTZ respondido_en
        INTEGER respondido_por FK
        TIMESTAMPTZ fecha
    }

    favoritos {
        INTEGER id PK
        INTEGER usuario_id FK
        INTEGER mascota_id FK
        TIMESTAMPTZ creado_en
    }

    notificaciones {
        INTEGER id PK
        INTEGER usuario_id FK
        VARCHAR titulo
        TEXT mensaje
        VARCHAR tipo
        BOOLEAN leida
        VARCHAR enlace
        TIMESTAMPTZ creado_en
    }

    password_reset_tokens {
        INTEGER id PK
        INTEGER usuario_id FK
        VARCHAR token_hash UK
        TIMESTAMPTZ expira_en
        BOOLEAN usado
        TIMESTAMPTZ creado_en
    }

    usuarios ||--o| refugios : registra
    refugios |o--o{ mascotas : administra
    usuarios ||--o{ adopciones : solicita
    mascotas ||--o{ adopciones : recibe
    usuarios ||--o{ favoritos : guarda
    mascotas ||--o{ favoritos : favorita
    usuarios ||--o{ notificaciones : recibe
    usuarios ||--o{ password_reset_tokens : solicita
    usuarios |o--o{ contactos : responde

```

---

## 4. Relaciones entre Entidades

| Relación | Cardinalidad | Descripción |
|---|---|---|
| Usuario - Refugio | 1 a 0..1 | Un usuario puede tener un refugio asociado |
| Refugio - Mascota | 1 a muchos | Un refugio puede administrar varias mascotas |
| Usuario - Adopción | 1 a muchos | Un usuario puede realizar varias solicitudes |
| Mascota - Adopción | 1 a muchos | Una mascota puede tener varias solicitudes |
| Usuario - Favorito | 1 a muchos | Un usuario puede guardar varias mascotas |
| Mascota - Favorito | 1 a muchos | Una mascota puede ser favorita de varios usuarios |
| Usuario - Notificación | 1 a muchos | Un usuario puede recibir varias notificaciones |
| Usuario - Token | 1 a muchos | Un usuario puede solicitar varios enlaces |
| Usuario - Contacto | 1 a muchos | Un administrador puede responder varios mensajes |

**Importante:** la relación entre refugios y mascotas
es opcional desde la mascota, porque `refugio_id`
permite valores nulos.

También es opcional el administrador relacionado
con un contacto mediante `respondido_por`.

---

## 5. Integridad Referencial

La base de datos utiliza claves primarias y
foráneas para mantener las relaciones entre
las diferentes tablas.

Algunas reglas definidas en los modelos son:

- El correo de usuario debe ser único.
- Cada refugio tiene un usuario responsable único.
- Una mascota puede existir sin refugio asociado.
- Cada solicitud de adopción debe tener un usuario
  y una mascota registrados.
- Un usuario no puede guardar dos veces la misma
  mascota en favoritos.
- Al eliminar un refugio, las mascotas asociadas
  pueden permanecer sin refugio mediante SET NULL.
- Al eliminar un usuario, sus tokens de recuperación
  asociados se eliminan mediante CASCADE.

---

## 6. Objetivo

Representar de forma organizada las entidades,
atributos y relaciones que conforman la base
de datos de RefugiPet.

Este diagrama facilita la comprensión de la
estructura de información, permite identificar
las relaciones entre tablas y sirve como apoyo
para el desarrollo, las pruebas y el mantenimiento.

---

## 7. Conclusión

La base de datos de RefugiPet está diseñada
para administrar usuarios, refugios, mascotas,
adopciones, contactos, favoritos, notificaciones
y procesos de recuperación de contraseña.

Las relaciones entre las tablas permiten
mantener organizada la información y aplicar
reglas de integridad referencial.

El DER está basado en los modelos definidos
en SQLAlchemy y sirve como referencia para
la estructura de PostgreSQL utilizada por RefugiPet.
```
