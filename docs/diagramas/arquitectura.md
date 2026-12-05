
# Arquitectura del Sistema - RefugiPet

## 1. Descripción General

RefugiPet utiliza una arquitectura cliente-servidor
de tres capas, separando la presentación, la lógica
de negocio y el almacenamiento de la información.

Esta arquitectura permite organizar los componentes
del sistema, facilitar su mantenimiento y realizar
mejoras sin afectar directamente las demás capas.

La plataforma está desarrollada con React, FastAPI
y PostgreSQL, utilizando servicios en la nube
para su funcionamiento.

---

## 2. Tipo de Arquitectura

RefugiPet sigue una arquitectura web de tres capas:

1. **Capa de presentación:** interfaz desarrollada
   con React y Vite.

2. **Capa de lógica de negocio:** API REST
   desarrollada con Python y FastAPI.

3. **Capa de datos:** base de datos PostgreSQL,
   alojada en Neon.

Adicionalmente, se utiliza Cloudinary para
el almacenamiento de imágenes de mascotas.

---

## 3. Componentes del Sistema

### 3.1 Frontend

**Tecnologías:**
- React
- JavaScript
- Vite
- CSS

**Alojamiento:** Vercel.

**Responsabilidades:**

- Mostrar la interfaz gráfica.
- Gestionar la navegación entre páginas.
- Permitir el registro e inicio de sesión.
- Mostrar las mascotas disponibles.
- Permitir búsquedas y filtros.
- Presentar formularios de adopción.
- Mostrar los paneles según el rol del usuario.
- Consumir los endpoints de la API REST.
- Mostrar mensajes de validación y errores.

El frontend se comunica con el backend
mediante solicitudes HTTP/HTTPS.

### 3.2 Backend

**Tecnologías:**
- Python
- FastAPI
- SQLAlchemy
- Pydantic
- JWT

**Alojamiento:** Render.

**Responsabilidades:**

- Recibir y procesar solicitudes del frontend.
- Aplicar la lógica de negocio.
- Validar los datos recibidos.
- Registrar y autenticar usuarios.
- Gestionar roles y permisos.
- Administrar mascotas y refugios.
- Procesar solicitudes de adopción.
- Gestionar mensajes de contacto.
- Consultar y modificar la base de datos.
- Exponer los endpoints de la API REST.

El backend es el componente encargado
de verificar que las operaciones solicitadas
cumplan las reglas y permisos del sistema.

### 3.3 Base de Datos

**Sistema gestor:** PostgreSQL.

**Alojamiento:** Neon.

**Herramienta de acceso:** SQLAlchemy.

**Responsabilidades:**

- Almacenar los usuarios registrados.
- Guardar la información de los refugios.
- Registrar las mascotas.
- Almacenar las solicitudes de adopción.
- Gestionar mensajes de contacto.
- Registrar favoritos y notificaciones.
- Almacenar tokens de recuperación.
- Mantener relaciones entre las entidades.
- Garantizar restricciones de integridad.

La base de datos se comunica directamente
con el backend y no con el navegador.

### 3.4 Almacenamiento de Imágenes

**Servicio:** Cloudinary.

**Responsabilidades:**

- Almacenar imágenes de mascotas.
- Proporcionar direcciones URL para consultarlas.
- Permitir que las fotografías estén disponibles
  desde diferentes dispositivos.

La base de datos almacena las direcciones
de las imágenes asociadas a cada mascota.

### 3.5 Control de Versiones

**Herramientas:**
- Git
- GitHub

**Responsabilidades:**

- Registrar cambios del código fuente.
- Mantener versiones del proyecto.
- Facilitar el trabajo colaborativo.
- Organizar ramas de desarrollo.
- Almacenar la documentación.
- Permitir recuperar versiones anteriores.

---

## 4. Flujo de Comunicación

El funcionamiento general de RefugiPet
se realiza de la siguiente manera:

1. El usuario ingresa a RefugiPet desde un navegador.

2. Vercel entrega el frontend desarrollado con React.

3. El usuario realiza una acción, como iniciar sesión,
   consultar mascotas o enviar una solicitud de adopción.

4. React envía una petición HTTPS a la API de FastAPI
   alojada en Render.

5. FastAPI valida la información y verifica
   los permisos necesarios.

6. Cuando se requiere consultar o guardar datos,
   el backend se comunica con PostgreSQL en Neon
   mediante SQLAlchemy.

7. Cuando se carga una imagen, el backend utiliza
   la integración configurada con Cloudinary.

8. El backend devuelve una respuesta al frontend.

9. React presenta la información o el mensaje
   correspondiente al usuario.

### Diagrama del flujo general

```text
              USUARIO
                 |
                 v
          NAVEGADOR WEB
                 |
                 v
        FRONTEND - REACT
             VERCEL
                 |
            API REST
              HTTPS
                 |
                 v
        BACKEND - FASTAPI
             RENDER
                 |
          SQLALCHEMY
                 |
                 v
         BASE DE DATOS
        POSTGRESQL - NEON

        BACKEND - FASTAPI
                 |
                 v
           CLOUDINARY
        IMÁGENES DE MASCOTAS
```

---

## 5. Seguridad del Sistema

RefugiPet incorpora mecanismos de seguridad
para proteger los datos y controlar el acceso.

### 5.1 Autenticación

Los usuarios ingresan mediante correo
electrónico y contraseña.

El backend valida las credenciales
y genera un token JWT para las
solicitudes autenticadas.

### 5.2 Protección de contraseñas

Las contraseñas se almacenan mediante
funciones criptográficas de hash.

Esto evita que se guarden directamente
en texto plano en la base de datos.

### 5.3 Roles y permisos

El sistema contempla tres roles:

- Usuario
- Administrador
- Refugio

Cada rol tiene permisos diferentes.

Las operaciones administrativas deben
validarse en el backend para impedir
que usuarios no autorizados las ejecuten.

### 5.4 Comunicación segura

La aplicación publicada utiliza HTTPS
para comunicarse entre el navegador
y los servicios del backend.

El backend cuenta con configuración CORS
para permitir las solicitudes desde
el frontend autorizado.

---

## 6. Despliegue del Proyecto

RefugiPet utiliza los siguientes servicios:

| Componente | Tecnología | Servicio |
|---|---|---|
| Frontend | React y Vite | Vercel |
| Backend | Python y FastAPI | Render |
| Base de datos | PostgreSQL | Neon |
| Imágenes | Cloudinary | Cloudinary |
| Repositorio | Git | GitHub |

### Direcciones del sistema

**Aplicación web:**

https://refugipet.vercel.app

**API del backend:**

https://refugipet-backend.onrender.com

**Documentación de la API:**

https://refugipet-backend.onrender.com/docs

---

## 7. Desarrollo Local

Durante el desarrollo de RefugiPet
se utilizaron herramientas como:

- Visual Studio Code.
- Node.js y npm.
- Python.
- Docker.
- PostgreSQL.
- Git y GitHub.

El frontend se ejecuta localmente
mediante Vite.

El backend se ejecuta mediante Uvicorn,
utilizando FastAPI.

Docker se utilizó para ejecutar PostgreSQL
en el entorno de desarrollo local.

Posteriormente, la base de datos se migró
a Neon para utilizarla desde la versión
publicada del proyecto.

---

## 8. Ventajas de la Arquitectura

### Separación de responsabilidades

Cada componente tiene una función específica,
lo que facilita su organización.

### Mantenibilidad

El frontend, backend y base de datos
pueden modificarse de manera independiente,
siempre que se respeten sus interfaces.

### Escalabilidad

La separación de componentes facilita
ampliar recursos y funcionalidades
según las necesidades del proyecto.

### Seguridad

Las operaciones protegidas se validan
en el backend y los datos se almacenan
en la base de datos.

### Accesibilidad

La aplicación publicada puede utilizarse
desde dispositivos con conexión a Internet.

### Trabajo colaborativo

Git y GitHub permiten mantener el código
y la documentación organizados entre
los integrantes del equipo.

---

## 9. Consideraciones de Disponibilidad

RefugiPet utiliza servicios de alojamiento
en la nube que permiten acceder a la aplicación
sin mantener encendido un computador local.

Sin embargo, algunos servicios gratuitos
pueden entrar en reposo después de un
periodo de inactividad.

Por esta razón, la primera solicitud
después de un tiempo sin uso puede presentar
un tiempo de respuesta mayor.

El uso de servicios gratuitos no garantiza
disponibilidad permanente ni tiempos
de respuesta constantes.

---

## 10. Conclusión

La arquitectura de RefugiPet permite integrar
una interfaz web, una API REST y una base
de datos relacional.

La separación entre React, FastAPI
y PostgreSQL facilita el desarrollo,
mantenimiento y actualización del sistema.

El uso de Vercel, Render, Neon y Cloudinary
permite que la plataforma esté publicada
en la nube y no dependa de la ejecución
local de sus componentes.

Esta arquitectura constituye la base
técnica para las funcionalidades actuales
y futuras mejoras de RefugiPet.
