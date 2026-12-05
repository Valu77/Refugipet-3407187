
# Requerimientos No Funcionales - RefugiPet

## 1. Descripción

Los requerimientos no funcionales establecen
las condiciones de calidad que debe cumplir
RefugiPet para garantizar su seguridad,
rendimiento, disponibilidad, usabilidad
y correcto funcionamiento.

Estos requerimientos complementan las
funcionalidades del sistema y sirven como
referencia para realizar pruebas de calidad.

---

## RNF-001 - Seguridad

El sistema deberá proteger la información
de los usuarios y garantizar que solamente
las personas autorizadas puedan acceder
a las funciones correspondientes.

Se deberán cumplir las siguientes condiciones:

- Las contraseñas deberán almacenarse
  mediante algoritmos seguros de hash.
- El sistema deberá utilizar autenticación JWT.
- Los permisos deberán controlarse según
  los roles de usuario, refugio y administrador.
- Los endpoints protegidos deberán requerir
  autenticación y autorización.
- Se deberá utilizar HTTPS en la versión publicada.
- Las credenciales y claves privadas no deberán
  almacenarse directamente en el repositorio.

---

## RNF-002 - Disponibilidad

La plataforma deberá estar publicada
y ser accesible a través de Internet,
permitiendo a los usuarios consultar
las funcionalidades del sistema.

Se establece como objetivo mantener
el servicio disponible las 24 horas del día.

La disponibilidad dependerá de los servicios
de alojamiento utilizados, como Vercel,
Render y Neon.

Se deberá tener en cuenta que algunos servicios
gratuitos pueden presentar periodos de inactividad
o demoras al reactivarse.

---

## RNF-003 - Rendimiento

El sistema deberá ofrecer tiempos de respuesta
adecuados para las operaciones principales.

Se establecen las siguientes condiciones:

- Las consultas comunes deberán tener como objetivo
  responder en menos de 3 segundos.
- La interfaz deberá mostrar indicadores de carga
  durante las operaciones que requieran espera.
- Las búsquedas de mascotas deberán ejecutarse
  sin bloquear la navegación.
- El backend deberá procesar las solicitudes
  de manera eficiente.

El objetivo de 3 segundos se evaluará
con el servidor activo y bajo condiciones
normales de funcionamiento.

---

## RNF-004 - Usabilidad

La interfaz de RefugiPet deberá ser clara,
organizada y fácil de utilizar.

Se deberán cumplir las siguientes condiciones:

- Los menús deberán ser comprensibles.
- Los formularios deberán presentar etiquetas
  e instrucciones claras.
- El sistema deberá mostrar mensajes de error
  cuando los datos sean incorrectos.
- Los usuarios deberán identificar fácilmente
  las opciones de registro, inicio de sesión,
  consulta de mascotas y adopción.
- Se deberá mantener un diseño visual coherente
  en las diferentes páginas.

---

## RNF-005 - Compatibilidad

La aplicación deberá funcionar correctamente
en navegadores modernos.

Se deberán considerar:

- Google Chrome.
- Microsoft Edge.
- Mozilla Firefox.
- Navegadores móviles compatibles.

La interfaz deberá adaptarse a diferentes
resoluciones de pantalla, incluyendo
computadores, tabletas y celulares.

---

## RNF-006 - Escalabilidad

La arquitectura de RefugiPet deberá permitir
la incorporación de nuevas funcionalidades
sin requerir una reconstrucción completa
del sistema.

Para ello:

- El frontend y el backend deberán mantener
  una separación de responsabilidades.
- Las funcionalidades deberán organizarse
  mediante componentes y módulos.
- La base de datos deberá permitir agregar
  nuevas entidades y relaciones.
- Los servicios de alojamiento deberán poder
  ampliarse según las necesidades del proyecto.

---

## RNF-007 - Mantenibilidad

El código del proyecto deberá seguir
buenas prácticas de organización,
programación y documentación.

Se deberán considerar:

- Organización de los archivos por módulos.
- Nombres claros para variables y funciones.
- Separación entre frontend, backend
  y base de datos.
- Documentación técnica actualizada.
- Uso de Git y GitHub para controlar versiones.
- Registro y corrección de errores.
- Realización de pruebas después
  de modificaciones importantes.

---

## RNF-008 - Base de Datos e Integridad

La información de RefugiPet deberá
almacenarse mediante PostgreSQL.

Se deberán cumplir las siguientes condiciones:

- Utilizar claves primarias para identificar
  los registros.
- Utilizar claves foráneas para relacionar
  las tablas.
- Evitar duplicidad de correos electrónicos.
- Mantener la integridad de la información.
- Validar los datos antes de almacenarlos.
- Gestionar las operaciones mediante SQLAlchemy.
- Proteger el acceso a la base de datos.

La versión publicada utilizará PostgreSQL
alojado en Neon.

---

## RNF-009 - Respaldo de Información

Se deberán realizar copias de seguridad
periódicas de la base de datos para reducir
el riesgo de pérdida de información.

El procedimiento deberá contemplar:

- Generación de respaldos de PostgreSQL.
- Almacenamiento seguro de las copias.
- Verificación de los archivos de respaldo.
- Documentación del procedimiento
  de recuperación.
- Pruebas de restauración de datos.
- Protección de la información respaldada.

---

## RNF-010 - Diseño Responsive

La interfaz deberá adaptarse a diferentes
tamaños de pantalla sin perder
sus funcionalidades principales.

Se deberán considerar:

- Menús adaptables.
- Formularios que se ajusten
  al tamaño de pantalla.
- Imágenes correctamente visualizadas.
- Botones accesibles.
- Tablas y paneles con una presentación
  adecuada en dispositivos pequeños.

---

## RNF-011 - Confiabilidad

El sistema deberá manejar adecuadamente
los errores para evitar comportamientos
inesperados.

Se deberán cumplir las siguientes condiciones:

- Validar los datos recibidos.
- Mostrar mensajes comprensibles al usuario.
- Evitar operaciones no autorizadas.
- Manejar errores de conexión.
- Mantener la consistencia de la información.
- Evitar mostrar información sensible
  en los mensajes de error.

---

## RNF-012 - Protección de Datos

El sistema deberá proteger los datos
personales registrados por los usuarios.

Para ello:

- Se deberá limitar el acceso a la información
  según los permisos de cada rol.
- Las contraseñas no deberán almacenarse
  en texto plano.
- Las conexiones públicas deberán utilizar HTTPS.
- Las credenciales de servicios externos
  deberán mantenerse privadas.
- La información personal deberá utilizarse
  únicamente para las funcionalidades
  autorizadas de la plataforma.

---

## RNF-013 - Accesibilidad

La interfaz deberá facilitar la navegación
y el uso de las funcionalidades principales.

Se deberán considerar:

- Textos legibles.
- Contraste adecuado entre colores.
- Etiquetas claras en los formularios.
- Navegación mediante teclado cuando corresponda.
- Mensajes comprensibles.
- Elementos interactivos fáciles de identificar.

---

## RNF-014 - Organización y Control de Versiones

El proyecto deberá mantener organizado
su código fuente y documentación mediante
Git y GitHub.

Se deberán cumplir las siguientes condiciones:

- Mantener una estructura clara de carpetas.
- Registrar los cambios realizados.
- Utilizar ramas para desarrollar mejoras.
- Evitar subir contraseñas y archivos secretos.
- Mantener actualizada la documentación.
- Conservar una versión estable del proyecto.

---

## 2. Tecnologías Relacionadas

| Tecnología | Función |
|---|---|
| React y Vite | Interfaz web |
| FastAPI | Backend y API REST |
| PostgreSQL | Base de datos relacional |
| SQLAlchemy | Gestión de datos |
| Neon | Alojamiento de la base de datos |
| Render | Alojamiento del backend |
| Vercel | Alojamiento del frontend |
| Cloudinary | Almacenamiento de imágenes |
| Git y GitHub | Control de versiones |
| Docker | Desarrollo local |

---

## 3. Objetivo

Establecer las condiciones de calidad
que deberá cumplir RefugiPet en aspectos
como seguridad, disponibilidad,
rendimiento, usabilidad, compatibilidad,
mantenibilidad y protección de datos.

Estos requerimientos servirán como referencia
para evaluar la calidad de la plataforma
y orientar futuras mejoras.

---

## 4. Conclusión

Los requerimientos no funcionales de RefugiPet
permiten definir las características de calidad
necesarias para ofrecer una plataforma web
segura, organizada y fácil de utilizar.

Su cumplimiento deberá comprobarse
mediante pruebas técnicas y funcionales
durante el desarrollo y mantenimiento
del sistema.
