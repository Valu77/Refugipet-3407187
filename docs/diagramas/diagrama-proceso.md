
# Diagrama de Proceso - RefugiPet

## 1. Descripción

El diagrama de proceso representa el flujo de adopción
de mascotas en RefugiPet, desde que una persona ingresa
a la plataforma hasta que se gestiona su solicitud.

El sistema permite consultar mascotas disponibles,
registrarse, iniciar sesión y enviar solicitudes
de adopción.

El administrador se encarga de revisar las solicitudes
y actualizar su estado.

---

## 2. Actores del Proceso

- **Visitante:** Consulta las mascotas disponibles.
- **Adoptante:** Usuario registrado que solicita una adopción.
- **Administrador:** Revisa y gestiona las solicitudes.
- **Refugio:** Registra y administra mascotas cuando
  su cuenta está autorizada.

---

## 3. Flujo Principal

1. El visitante ingresa a RefugiPet.
2. Consulta las mascotas disponibles.
3. Utiliza filtros de búsqueda si lo desea.
4. Selecciona una mascota y consulta su información.
5. El sistema comprueba si ha iniciado sesión.
6. Si no tiene cuenta, puede registrarse.
7. El usuario inicia sesión.
8. Selecciona la opción de solicitar adopción.
9. Completa el formulario con sus datos.
10. El sistema valida la información ingresada.
11. La solicitud se registra con estado "Pendiente".
12. El administrador consulta la solicitud.
13. El administrador revisa los datos del adoptante.
14. El administrador aprueba o rechaza la solicitud.
15. El sistema actualiza el estado de la solicitud.
16. El usuario puede consultar el resultado
    desde las funciones de seguimiento disponibles.

---

## 4. Diagrama de Flujo

```mermaid
flowchart TD
    A([Inicio]) --> B[Ingresar a RefugiPet]
    B --> C[Consultar mascotas]
    C --> D[Buscar o aplicar filtros]
    D --> E[Seleccionar mascota]
    E --> F{¿Ha iniciado sesión?}

    F -- No --> G{¿Tiene cuenta?}
    G -- No --> H[Registrarse]
    H --> I[Iniciar sesión]
    G -- Sí --> I

    F -- Sí --> J[Solicitar adopción]
    I --> J

    J --> K[Completar formulario]
    K --> L{¿Datos válidos?}

    L -- No --> M[Mostrar errores]
    M --> K

    L -- Sí --> N[Registrar solicitud pendiente]
    N --> O[Administrador revisa solicitud]
    O --> P{¿Aprueba solicitud?}

    P -- Sí --> Q[Actualizar estado a Aprobada]
    P -- No --> R[Actualizar estado a Rechazada]

    Q --> S[Consultar resultado]
    R --> S

    S --> T([Fin])
```

---

## 5. Procesos Alternativos

### 5.1 Usuario sin cuenta

Si el visitante desea adoptar una mascota,
pero no está registrado, debe crear una cuenta
e iniciar sesión antes de enviar la solicitud.

### 5.2 Datos incorrectos

Si el usuario completa incorrectamente
alguno de los campos del formulario,
el sistema debe mostrar el error
para que pueda corregirlo.

### 5.3 Solicitud aprobada

Cuando el administrador aprueba una solicitud,
el sistema registra el estado "Aprobada".

### 5.4 Solicitud rechazada

Cuando el administrador rechaza una solicitud,
el sistema registra el estado "Rechazada".

El sistema contempla el almacenamiento
de un motivo de rechazo.

---

## 6. Estados de la Solicitud

| Estado | Descripción |
|---|---|
| Pendiente | La solicitud fue registrada y espera revisión |
| Aprobada | El administrador aceptó la solicitud |
| Rechazada | El administrador no aceptó la solicitud |

---

## 7. Beneficios

- Permite comprender el proceso de adopción.
- Identifica las funciones del adoptante
  y del administrador.
- Facilita la detección de errores.
- Sirve como referencia para realizar pruebas.
- Ayuda a documentar el funcionamiento de RefugiPet.
- Facilita la explicación del sistema
  durante la sustentación del proyecto.

---

## 8. Estado de Verificación

Se ha comprobado el registro de usuarios,
el inicio de sesión y la consulta de mascotas.

La gestión completa de solicitudes de adopción
y la consulta de sus resultados requieren
verificación final en la versión publicada.

Este documento representa el flujo previsto
del sistema y no certifica por sí solo
que todas sus etapas hayan sido probadas.

---

## 9. Objetivo

Representar gráficamente el proceso de adopción
de RefugiPet, identificando las actividades,
decisiones y actores que intervienen.

El diagrama sirve como apoyo para el desarrollo,
las pruebas y la sustentación final del proyecto.
