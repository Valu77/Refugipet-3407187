Manual de Usuario — RefugiPet
Sistema web para la gestión y adopción de mascotas
Versión del documento: 2.0 (revisión y actualización)
Año: 2026
Programa: Tecnólogo en Análisis y Desarrollo de Software (ADSO) — SENA
Ficha: 3407187
Ciudad: Bogotá D. C., Colombia

Integrantes del proyecto:
- Dana Gabriela González Jiménez
- Danna Michelle Campos Samacá
- José Alejandro Velasco Saavedra
- Melanye Yulith Contreras Martínez
- Valentina Cañón Gallego
Nota de versión: Este manual actualiza el documento anterior y conserva sus capturas. Algunas imágenes son ilustraciones o reflejan versiones anteriores; por ello se señalan como referencias visuales y no como pruebas del estado actual en producción. Los procedimientos que no han sido probados de principio a fin se marcan como «pendientes de verificación».

1. Introducción
RefugiPet es una plataforma web orientada a facilitar la consulta y adopción responsable de mascotas. Permite explorar animales disponibles, registrar usuarios, iniciar sesión, completar solicitudes de adopción y ponerse en contacto con el equipo. Incluye herramientas administrativas para la gestión de mascotas y contempla funcionalidades para refugios.

Este manual explica cómo utilizar las funciones principales y diferencia las operaciones verificadas de las que necesitan pruebas finales.
2. Objetivo y alcance
Objetivo: orientar a visitantes, adoptantes y administradores para utilizar la plataforma de manera clara y segura.

Alcance: ingreso a la plataforma, registro, autenticación, consulta de mascotas, filtros, solicitudes, contacto, operaciones administrativas y recomendaciones de seguridad. El flujo de refugios se describe como función sujeta a verificación integral.
3. Requisitos para utilizar RefugiPet
- Un computador, tableta o celular con navegador actualizado (Chrome, Edge, Firefox u otro compatible).
- Conexión a Internet para la versión publicada.
- Una cuenta para enviar solicitudes de adopción y acceder a funciones privadas.
- Permisos de administrador o refugio autorizado para sus paneles correspondientes.
Dirección pública: https://refugipet.vercel.app
Entorno local (si Vite usa el puerto habitual): http://localhost:5173
4. Acceso a la plataforma
1. Abrir el navegador y escribir la dirección pública de RefugiPet.
2. En la página de inicio, revisar la información de la plataforma.
3. Seleccionar «Encontrar mi mascota» para avanzar hacia el acceso al catálogo o «Conoce el proceso» para revisar los pasos de adopción.
4. Elegir «Iniciar sesión» o «Registrarse», según corresponda.

Figura 1. Página de inicio incluida en la versión anterior del manual.
5. Registro de usuario
1. Seleccionar «Registrarse».
2. Diligenciar nombre, correo electrónico, teléfono si el formulario lo solicita, contraseña y confirmación.
3. Revisar los datos y aceptar las condiciones que aparezcan en pantalla, cuando corresponda.
4. Seleccionar el botón para crear la cuenta.
5. Si se confirma el registro, dirigirse al inicio de sesión.
Recomendaciones: utilizar un correo propio, evitar contraseñas compartidas y no registrar información falsa en una solicitud de adopción.

Figura 2. Ejemplo visual del registro.

Figura 3. Confirmación de creación de cuenta.
6. Inicio de sesión
1. Seleccionar «Iniciar sesión».
2. Escribir el correo electrónico y la contraseña registrados.
3. Seleccionar «Iniciar sesión».
4. Comprobar que se abra la sección correspondiente al rol de la cuenta.
El acceso de usuarios y la entrada al panel administrativo se han comprobado durante el desarrollo. Si aparecen errores de acceso, revisar el correo, la contraseña y la conectividad.

Figura 4. Pantalla de acceso de referencia.
7. Página principal del usuario
Después de iniciar sesión, el usuario puede encontrar opciones de navegación hacia el inicio, el catálogo de mascotas, la sección de adopciones o contacto (según la versión de la interfaz) y el cierre de sesión. La disposición del menú puede cambiar en celulares.
8. Consulta y búsqueda de mascotas
1. Abrir «Mascotas» o «Adopción» desde el menú disponible.
2. Revisar las tarjetas con nombre, tipo, edad, tamaño, descripción, imagen y estado.
3. Utilizar el buscador por nombre y los filtros visibles para reducir resultados.
4. Usar «Limpiar filtros» para restablecer el catálogo, si esta opción aparece.
5. Seleccionar una mascota disponible para iniciar el proceso de solicitud.
La publicación de mascotas desde el panel administrador y su visualización desde una cuenta de usuario sí se han comprobado. Las combinaciones de búsqueda y filtros requieren evidencias adicionales para cerrar las pruebas.

Figura 5. Catálogo mostrado en el manual anterior.

Figura 6. Buscador y filtros de referencia.

Figura 7. Ilustración de datos y acciones de una mascota; no es evidencia de una pantalla de detalle independiente.
9. Proceso de adopción
El proceso explicado en la página de inicio se compone de cinco etapas:
1. Explorar mascotas: consultar el catálogo y elegir una mascota disponible.
2. Registrarse o iniciar sesión: acceder con una cuenta de usuario.
3. Enviar la solicitud: diligenciar el formulario de adopción con los datos requeridos.
4. Esperar revisión: el personal autorizado revisa la solicitud.
5. Consultar el resultado: verificar si la solicitud fue aprobada o rechazada mediante los medios disponibles en el sistema.
Importante: estos son los pasos previstos por RefugiPet. El flujo completo de aprobación, rechazo y consulta del estado por parte del adoptante está pendiente de verificación final; el manual no debe presentarlo como una prueba ya completada.
9.1. Cómo enviar una solicitud
1. Iniciar sesión y entrar al catálogo.
2. Elegir una mascota marcada como disponible.
3. Pulsar «Solicitar adopción» si el botón está habilitado.
4. Completar los campos solicitados, que pueden incluir teléfono, ciudad, vivienda, experiencia, motivo y convivencia.
5. Revisar y enviar la solicitud.
6. Registrar el mensaje de confirmación o cualquier error observado.

Figura 8. Formulario ilustrativo; los campos pueden variar según la versión desplegada.
9.2. Confirmación de solicitud
Una solicitud se considera enviada cuando la aplicación confirma el registro. Si aparece un error, no se debe asumir que fue guardada: primero se debe revisar el estado o contactar al equipo. El administrador podrá revisar su gestión únicamente después de comprobar los permisos y la actualización de estados del sistema.
10. Contacto
1. Abrir «Contacto» o desplazarse hasta el formulario de la página pública.
2. Diligenciar nombre, correo electrónico, asunto y mensaje.
3. Revisar los datos y seleccionar «Enviar mensaje».
4. Verificar la confirmación o el error que muestre el sistema.
La versión actual del formulario principal envía solicitudes al backend mediante la API de contactos. Por eso, el texto del manual anterior que hablaba únicamente de mensajes guardados en el navegador debe considerarse desactualizado para ese formulario. La consulta administrativa de mensajes requiere comprobarse por separado.

Figura 9. Formulario de contacto de referencia.

Figura 10. Ejemplo visual de confirmación.
11. Roles y permisos
Rol	Funciones previstas	Estado de comprobación
Visitante	Consultar la página pública y acceder a registro e inicio de sesión	Comprobado en navegación general
Adoptante	Iniciar sesión, consultar mascotas y solicitar adopción	Acceso y catálogo comprobados; flujo completo de adopción pendiente
Administrador	Acceder a panel y gestionar mascotas; revisar otras operaciones	Acceso y publicación de mascotas comprobados; resto por verificar
Refugio	Registrar organización y utilizar panel después de aprobación	Implementación en desarrollo; flujo integral por verificar


Seguridad: los permisos deben validarse desde el servidor, no solo ocultando botones en la interfaz.
12. Panel administrativo
Para utilizarlo es necesario contar con una cuenta autorizada como administrador.
12.1. Acceso
1. Seleccionar «Iniciar sesión».
2. Acceder con la cuenta que tenga el rol de administrador.
3. Revisar que la plataforma abra el panel administrativo.
12.2. Publicar mascotas
1. Abrir la opción «Mascotas» del panel.
2. Seleccionar «Agregar mascota».
3. Diligenciar los campos visibles: nombre, tipo, edad, tamaño, descripción e imagen cuando corresponda.
4. Guardar el registro.
5. Comprobar que aparezca en el listado administrativo.
6. Cerrar la sesión administrativa, entrar como usuario y confirmar que la mascota esté visible.
Estado: la publicación desde administración y la visualización desde usuario se han comprobado durante el proyecto.
12.3. Editar y eliminar mascotas
1. Localizar la mascota en el listado.
2. Seleccionar «Editar» o «Eliminar», según la acción necesaria.
3. Revisar las modificaciones o confirmar la eliminación.
4. Verificar el resultado en el listado.
Estado: es necesario anexar evidencias de las operaciones de edición y eliminación en la versión publicada.

Figura 11. Ilustración de opciones administrativas; no es captura de una prueba reciente.
12.4. Usuarios, adopciones y mensajes
El panel contempla secciones para estas funciones. Las pantallas del documento anterior incluían datos de demostración y mensajes locales; como la aplicación ha cambiado, debe verificarse la conexión actual de cada sección antes de afirmar que su contenido es real y persistente.
13. Registro y gestión de refugios
RefugiPet contempla el registro de organizaciones, la revisión administrativa de su estado y un panel de refugio.

Procedimiento previsto, pendiente de prueba integral:
1. Entrar a la opción de registro de refugio, si está disponible.
2. Completar la información de la organización y del responsable.
3. Enviar el registro.
4. Esperar la revisión por una cuenta administradora.
5. Ingresar con la cuenta de refugio aprobada y comprobar las funciones habilitadas.
No se debe marcar este módulo como finalizado hasta verificar registro, aprobación, permisos y publicación de mascotas.
14. Cierre de sesión
1. Seleccionar «Cerrar sesión» en el menú correspondiente.
2. Comprobar que el sistema regrese a la pantalla pública o de acceso.
3. Intentar abrir nuevamente una ruta privada para confirmar que solicita autenticación.
Verificación importante: el manual anterior señalaba un posible problema en el cierre de sesión del administrador. Esa observación debe comprobarse en la versión actual; cerrar una pantalla no garantiza que el token de autenticación haya sido eliminado.
15. Errores frecuentes y soluciones
Situación	Acción recomendada
Campos obligatorios incompletos	Completar los campos señalados
Las contraseñas no coinciden	Escribir la misma contraseña en ambos campos
Correo ya registrado	Utilizar la cuenta existente o un correo distinto
Credenciales incorrectas	Revisar correo y contraseña
No hay conexión al servidor	Revisar conexión e intentar nuevamente más tarde
No aparecen mascotas	Limpiar filtros y actualizar el catálogo
No se puede solicitar adopción	Comprobar inicio de sesión y disponibilidad de la mascota
No se puede acceder al panel	Verificar que la cuenta tenga el rol correcto
No aparece confirmación del mensaje	Revisar si el formulario mostró error; evitar enviar varias veces sin comprobar


16. Seguridad y protección de datos
- Utilizar contraseñas únicas y privadas.
- No compartir credenciales o códigos de recuperación.
- Cerrar la sesión en equipos compartidos y verificar que las rutas privadas queden protegidas.
- No publicar datos personales en capturas de evidencia.
- Utilizar información de prueba ficticia en demostraciones.
- Evitar compartir claves de API, archivos .env o información sensible del backend.
17. Funciones que requieren verificación final
Función	Verificación pendiente
Registro y aprobación de refugios	Probar el flujo con cuentas de refugio y administrador
Adopciones	Enviar, aprobar/rechazar y consultar estado
Recuperación de contraseña	Confirmar recepción del correo, cambio y expiración
Administración de mensajes	Confirmar lectura de mensajes persistidos en el servidor
Búsqueda y filtros	Probar combinaciones de filtros y casos sin resultados
Cierre de sesión administrativo	Comprobar eliminación efectiva del acceso
Favoritos, perfil y notificaciones	Verificar implementación antes de documentarlas como funciones disponibles


18. Evidencias recomendadas para la entrega
- Captura actual de la página principal y de «Conoce el proceso».
- Capturas del registro y del inicio de sesión.
- Captura del catálogo con mascotas reales de prueba.
- Evidencia de publicación desde el panel y visualización desde usuario.
- Captura del formulario de adopción y, cuando se confirme, su resultado.
- Capturas del registro y aprobación de refugios, una vez probados.
- Evidencia del formulario de contacto y su confirmación.
- Captura de pruebas de cierre de sesión y manejo de errores.
Todas las capturas deben ocultar correos privados, teléfonos reales, contraseñas y tokens.
19. Conclusión
RefugiPet cuenta con una plataforma web publicada e integra funciones importantes de autenticación y gestión de mascotas. Este manual describe los procedimientos de utilización y distingue las funciones comprobadas de aquellas que todavía deben probarse. Su contenido deberá mantenerse actualizado con las evidencias y cambios finales del proyecto.
Documento: Manual de Usuario de RefugiPet
Versión: 2.0 — diciembre de 2026
Uso: Evidencia académica y documentación del repositorio