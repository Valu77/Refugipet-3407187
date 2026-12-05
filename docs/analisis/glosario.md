
# Glosario - RefugiPet

Este glosario contiene los principales términos
y tecnologías utilizados durante el análisis,
desarrollo y despliegue del proyecto RefugiPet.

---

## API

Interfaz de programación de aplicaciones que permite
la comunicación entre el frontend y el backend
para consultar, registrar, actualizar y eliminar datos.

---

## Backend

Parte del sistema encargada de procesar las solicitudes,
aplicar la lógica de negocio, gestionar la seguridad
y comunicarse con la base de datos.

En RefugiPet se desarrolló utilizando Python y FastAPI.

---

## Frontend

Parte visual de la aplicación con la que interactúan
los usuarios para registrarse, iniciar sesión,
consultar mascotas y realizar solicitudes de adopción.

En RefugiPet se desarrolló utilizando React y Vite.

---

## PostgreSQL

Sistema gestor de bases de datos relacional utilizado
por RefugiPet para almacenar información de usuarios,
refugios, mascotas, adopciones y otros registros.

---

## Neon

Servicio en la nube que permite alojar bases de datos
PostgreSQL.

RefugiPet utiliza Neon para mantener su base de datos
disponible sin depender de un computador local.

---

## FastAPI

Framework de Python utilizado para desarrollar
el backend y los endpoints de la API de RefugiPet.

---

## React

Biblioteca de JavaScript utilizada para construir
las interfaces y componentes de la página web.

---

## Vite

Herramienta utilizada para crear, ejecutar y compilar
el frontend desarrollado con React.

---

## Python

Lenguaje de programación utilizado para desarrollar
el backend de RefugiPet.

---

## JavaScript

Lenguaje de programación utilizado para desarrollar
las funcionalidades interactivas del frontend.

---

## CRUD

Conjunto de operaciones básicas que permiten
crear, leer, actualizar y eliminar información
dentro de un sistema.

En RefugiPet se utiliza, por ejemplo,
para administrar las mascotas registradas.

---

## Git

Sistema de control de versiones que permite
registrar los cambios realizados en el código
y la documentación del proyecto.

---

## GitHub

Plataforma utilizada para almacenar el repositorio
de RefugiPet y facilitar el trabajo colaborativo
entre los integrantes del equipo.

---

## Docker

Herramienta que permite ejecutar aplicaciones
y servicios mediante contenedores.

Durante el desarrollo de RefugiPet se utilizó
para ejecutar PostgreSQL localmente.

---

## SQLAlchemy

Biblioteca de Python que permite trabajar con
bases de datos relacionales mediante modelos
y consultas desde el backend.

---

## Base de datos

Conjunto organizado de información que permite
almacenar y consultar los datos necesarios
para el funcionamiento de una aplicación.

---

## Vercel

Plataforma de alojamiento en la nube utilizada
para publicar el frontend de RefugiPet.

---

## Render

Plataforma de alojamiento en la nube utilizada
para publicar el backend desarrollado con FastAPI.

---

## Cloudinary

Servicio en la nube utilizado para almacenar
y gestionar las imágenes de las mascotas.

La base de datos guarda las direcciones
de las imágenes publicadas.

---

## Autenticación

Proceso mediante el cual el sistema verifica
la identidad de un usuario utilizando
sus credenciales de acceso.

---

## Autorización

Proceso que permite determinar las funciones
a las que puede acceder un usuario
según los permisos de su cuenta.

---

## JWT

Token utilizado para identificar de manera
segura a un usuario autenticado durante
sus solicitudes al backend.

JWT significa JSON Web Token.

---

## Hash de contraseña

Resultado de aplicar una función criptográfica
a una contraseña para almacenarla de manera
más segura sin guardar el texto original.

---

## Rol de usuario

Categoría que determina los permisos
y las funcionalidades disponibles para
una cuenta dentro de RefugiPet.

El sistema contempla los roles de usuario,
administrador y refugio.

---

## Administrador

Usuario autorizado para acceder al panel
administrativo y gestionar funcionalidades
como mascotas, usuarios, refugios y adopciones.

---

## Refugio

Organización o entidad registrada en RefugiPet
que puede gestionar mascotas disponibles
para adopción, según los permisos aprobados.

---

## Adoptante

Usuario registrado en la plataforma
que consulta mascotas disponibles
y puede realizar solicitudes de adopción.

---

## Mascota

Animal registrado en RefugiPet que cuenta
con información como nombre, tipo, edad,
tamaño, descripción y estado de disponibilidad.

---

## Solicitud de adopción

Petición realizada por un usuario para adoptar
una mascota registrada en RefugiPet.

La solicitud contiene información del interesado
y puede encontrarse en estado pendiente,
aprobado o rechazado.

---

## Panel de administración

Interfaz utilizada por los administradores
para consultar información y gestionar
las diferentes funcionalidades de RefugiPet.

---

## Panel de refugio

Interfaz destinada a los refugios autorizados
para gestionar sus mascotas y las funciones
asignadas a su cuenta.

---

## Endpoint

Dirección específica de una API que permite
realizar una operación determinada.

Por ejemplo, un endpoint puede utilizarse
para registrar usuarios o consultar mascotas.

---

## HTTP

Protocolo utilizado para intercambiar
información entre el navegador y el servidor.

---

## HTTPS

Versión de HTTP que utiliza una conexión
cifrada para proteger la información
transmitida entre el cliente y el servidor.

---

## CORS

Mecanismo de seguridad del navegador
que controla las solicitudes realizadas
entre aplicaciones de diferentes orígenes.

En RefugiPet se configura para permitir
la comunicación entre Vercel y Render.

---

## Despliegue

Proceso de publicar una aplicación en un
servidor o plataforma para permitir
que los usuarios accedan a ella.

---

## Migración de base de datos

Proceso mediante el cual se trasladan
o actualizan datos y estructuras
de una base de datos.

En RefugiPet se realizó el traslado
de PostgreSQL local a Neon.

---

## Copia de seguridad

Respaldo de la información que permite
recuperar los datos en caso de pérdida,
fallos o problemas durante el desarrollo.

---

## Backlog

Lista organizada de funcionalidades,
historias de usuario, tareas y mejoras
que deben desarrollarse en un proyecto.

Permite identificar actividades completadas,
pendientes y prioridades.

---

## Historia de usuario

Descripción breve de una funcionalidad
desde la perspectiva de quien utilizará
el sistema, indicando qué necesita
y para qué lo necesita.

---

## Pruebas de software

Actividades realizadas para comprobar
que las funcionalidades de una aplicación
trabajan correctamente y cumplen
los requisitos establecidos.

---

## Bug

Error o defecto encontrado en el software
que puede afectar su funcionamiento
o producir resultados inesperados.

---

## Requisitos funcionales

Características y acciones que debe
realizar el sistema, como registrar usuarios,
publicar mascotas o gestionar adopciones.

---

## Requisitos no funcionales

Condiciones de calidad que debe cumplir
el sistema, relacionadas con aspectos
como seguridad, rendimiento,
disponibilidad y facilidad de uso.

---
