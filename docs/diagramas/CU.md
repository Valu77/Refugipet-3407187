
# Diagrama de Casos de Uso - RefugiPet

## 1. Descripción

El diagrama de casos de uso representa las principales
funcionalidades de RefugiPet y la interacción de los
diferentes actores con la plataforma.

RefugiPet es una aplicación web que permite registrar
usuarios, publicar mascotas, solicitar adopciones y
administrar refugios.

## 2. Actores del Sistema

### 2.1 Visitante

Persona que ingresa a la plataforma sin iniciar sesión.

Puede:
- Consultar mascotas disponibles.
- Buscar mascotas mediante filtros.
- Crear una cuenta de usuario.
- Solicitar el registro de un refugio.
- Iniciar sesión.
- Solicitar recuperación de contraseña.

### 2.2 Usuario o Adoptante

Persona registrada que busca adoptar una mascota.

Puede:
- Iniciar sesión.
- Consultar y buscar mascotas.
- Actualizar su perfil.
- Guardar mascotas como favoritas.
- Enviar solicitudes de adopción.
- Consultar sus solicitudes.
- Recibir notificaciones.

### 2.3 Refugio

Organización registrada en RefugiPet.

Sus funciones contempladas son:
- Registrar su cuenta.
- Consultar el estado de aprobación.
- Acceder al panel cuando esté autorizado.
- Registrar mascotas.
- Editar información de sus mascotas.
- Actualizar el estado de las mascotas.
- Consultar las solicitudes relacionadas
  con sus mascotas, según sus permisos.

### 2.4 Administrador

Persona encargada de supervisar el sistema.

Puede:
- Iniciar sesión en el panel administrativo.
- Consultar usuarios registrados.
- Gestionar mascotas.
- Aprobar o rechazar refugios.
- Gestionar solicitudes de adopción.
- Consultar estadísticas del sistema.
- Gestionar mensajes de contacto.

---

## 3. Diagrama de Casos de Uso

```mermaid
flowchart LR
    V["Visitante"]
    U["Usuario / Adoptante"]
    R["Refugio"]
    A["Administrador"]

    subgraph SISTEMA["Sistema RefugiPet"]
        CU1(["Registrarse"])
        CU2(["Iniciar sesión"])
        CU3(["Consultar mascotas"])
        CU4(["Buscar mascotas"])
        CU5(["Solicitar recuperación de contraseña"])
        CU6(["Actualizar perfil"])
        CU7(["Guardar favoritos"])
        CU8(["Solicitar adopción"])
        CU9(["Consultar solicitudes"])
        CU10(["Registrar refugio"])
        CU11(["Consultar estado del refugio"])
        CU12(["Gestionar mascotas del refugio"])
        CU13(["Consultar solicitudes del refugio"])
        CU14(["Gestionar mascotas"])
        CU15(["Aprobar / rechazar refugios"])
        CU16(["Gestionar adopciones"])
        CU17(["Consultar usuarios"])
        CU18(["Consultar estadísticas"])
        CU19(["Gestionar mensajes"])
    end

    V --- CU1
    V --- CU2
    V --- CU3
    V --- CU4
    V --- CU5
    V --- CU10

    U --- CU2
    U --- CU3
    U --- CU4
    U --- CU6
    U --- CU7
    U --- CU8
    U --- CU9

    R --- CU2
    R --- CU11
    R --- CU12
    R --- CU13

    A --- CU2
    A --- CU14
    A --- CU15
    A --- CU16
    A --- CU17
    A --- CU18
    A --- CU19
```

**Nota:** Este diagrama representa las funcionalidades
contempladas para RefugiPet. Se utiliza Mermaid para
visualizar las interacciones, aunque no corresponde
a la notación UML estricta.

---

## 4. Reglas de Acceso

- Los visitantes pueden consultar mascotas y registrarse.
- Los adoptantes deben iniciar sesión para solicitar
  adopciones y acceder a sus funciones privadas.
- Los refugios necesitan aprobación para acceder
  a las funcionalidades protegidas de su panel.
- Los administradores tienen acceso a las operaciones
  de gestión según los permisos definidos en el backend.

---

## 5. Estado de Verificación

### Funcionalidades comprobadas
- Registro de usuarios.
- Inicio de sesión.
- Acceso al panel de administración.
- Publicación de mascotas desde administración.
- Consulta de mascotas desde una cuenta normal.

### Funcionalidades pendientes de verificación final
- Recuperación de contraseña.
- Gestión completa del panel de refugio.
- Aprobación y rechazo de refugios.
- Gestión completa de solicitudes de adopción.
- Favoritos y notificaciones.

---

## 6. Objetivo

Representar los actores de RefugiPet y sus principales
interacciones con el sistema, facilitando la comprensión
de las funcionalidades y los permisos establecidos.

Este documento sirve de apoyo para las pruebas,
la documentación técnica y la sustentación del proyecto.
