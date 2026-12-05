PLAN DE IMPLANTACIÓN DEL SISTEMA — REFUGIPET
Proyecto: RefugiPet — Plataforma web de adopción de mascotas
Programa: Tecnólogo en Análisis y Desarrollo de Software (ADSO)
Institución: Servicio Nacional de Aprendizaje (SENA)
Ficha: 3407187
Año: 2026
Versión del documento: 1.0
Estado: Implantación inicial realizada; cierre de verificación pendiente
1. Introducción
Este plan describe la implantación de RefugiPet, una plataforma web para apoyar la adopción responsable de mascotas. Incluye los recursos técnicos, la preparación del ambiente, la publicación del frontend y el backend, la configuración de la base de datos y las imágenes, las pruebas de aceptación, las medidas de seguridad, el respaldo y el procedimiento de recuperación ante fallos.

La plataforma cuenta con una versión accesible en Internet. Sin embargo, la publicación del sistema no equivale a la validación completa de todos sus módulos; por eso se diferencian las actividades realizadas de las que aún requieren pruebas y evidencias.
2. Objetivo general
Establecer y documentar el procedimiento de implantación de RefugiPet en un entorno de producción, asegurando que los componentes del sistema puedan comunicarse correctamente y que exista un proceso para probar, mantener y recuperar el servicio.
2.1. Objetivos específicos
- Identificar los servicios y recursos necesarios para operar RefugiPet.
- Describir el proceso de despliegue del frontend, backend, base de datos e imágenes.
- Definir las variables de entorno y las precauciones para proteger información sensible.
- Establecer pruebas de funcionamiento y criterios de aceptación.
- Definir responsables, riesgos, medidas de contingencia y respaldo.
- Registrar las evidencias necesarias para la entrega al SENA.
3. Alcance
El plan cubre los siguientes componentes:
Componente	Alcance de la implantación
Frontend	Publicar la aplicación React + Vite y verificar las rutas y formularios.
Backend	Publicar la API en FastAPI y comprobar el acceso desde el frontend.
Base de datos	Conectar PostgreSQL alojado en Neon y revisar que el esquema corresponda a la aplicación.
Imágenes	Configurar Cloudinary y comprobar la publicación y consulta de imágenes.
Autenticación	Probar registro, inicio de sesión y restricciones de acceso por rol.
Operación	Verificar mascotas, solicitudes de adopción, refugios y contactos.
Seguridad y continuidad	Proteger credenciales, conservar respaldos y documentar recuperación ante fallos.


Fuera del alcance de este documento: afirmar que los módulos aún no probados están completamente terminados o que existe un respaldo automatizado sin evidencia de su configuración.
4. Descripción de la arquitectura
RefugiPet utiliza una arquitectura web con componentes separados:
Usuario (navegador web)
          |
          v
Frontend React + Vite (Vercel)
          |
          | Solicitudes HTTP/HTTPS a la API
          v
Backend Python + FastAPI (Render)
          |                  |
          v                  v
PostgreSQL (Neon)      Imágenes (Cloudinary)
Recurso	Tecnología/servicio	Uso
Interfaz de usuario	React, Vite, CSS	Presentación, navegación y formularios.
API	Python, FastAPI	Reglas de negocio, autenticación y operaciones.
Acceso a datos	SQLAlchemy	Modelos y consultas a la base de datos.
Datos	PostgreSQL / Neon	Información de usuarios, mascotas, adopciones y refugios.
Archivos de imágenes	Cloudinary	Almacenamiento de imágenes de mascotas.
Frontend en producción	Vercel	Alojamiento y entrega de la interfaz.
Backend en producción	Render	Ejecución de la API.
Repositorio	GitHub	Historial y colaboración del código.
Desarrollo local	VS Code, Git, Docker	Edición, pruebas y trabajo en el equipo.


4.1. Direcciones conocidas
- Frontend: https://refugipet.vercel.app
- Backend (base): https://refugipet-backend.onrender.com
- Repositorio: https://github.com/Valu77/Refugipet-3407187
- Base de la API usada por el frontend de producción: https://refugipet-backend.onrender.com/api
Las direcciones anteriores corresponden a la configuración trabajada durante el proyecto. Deben revisarse al realizar la sustentación, ya que la disponibilidad de los servicios puede variar.

5. Requisitos previos
5.1. Requisitos técnicos
- Código actualizado en el repositorio del proyecto.
- Node.js y npm para compilar el frontend.
- Python y dependencias del backend para pruebas locales.
- Acceso autorizado a los proyectos de Vercel, Render, Neon y Cloudinary.
- Variables de entorno configuradas de forma segura.
- Conexión a Internet para realizar el despliegue y las pruebas.
- Base de datos compatible con los modelos actuales del backend.
5.2. Requisitos de seguridad
- No subir archivos .env, claves privadas ni tokens a GitHub.
- Mantener las contraseñas y cadenas de conexión en las variables de entorno de cada servicio.
- Verificar el hash de contraseñas y las validaciones de autenticación.
- Restringir operaciones de administración a usuarios con permisos autorizados.
- Conservar copias de seguridad antes de cambios importantes en el esquema de datos.
6. Plan de trabajo de implantación
Fase	Actividad	Resultado esperado	Estado según avances del proyecto
1. Preparación	Organizar repositorio, dependencias y configuración.	Código listo para desplegar.	Realizada; revisar cambios locales pendientes.
2. Datos	Configurar PostgreSQL en Neon y conectar el backend.	Consultas funcionales.	Realizada y usada en pruebas.
3. Backend	Publicar FastAPI en Render.	API accesible en Internet.	Realizada.
4. Imágenes	Integrar Cloudinary.	Imágenes de mascotas disponibles.	Integrada; pruebas finales recomendadas.
5. Frontend	Compilar y publicar React en Vercel.	Página disponible públicamente.	Realizada.
6. Integración	Configurar URL de la API y comprobar comunicación.	Frontend conectado al backend.	Comprobada en registro, login y mascotas.
7. Validación	Probar todos los roles y procesos completos.	Matriz de pruebas aprobada.	Parcial; completar.
8. Cierre	Registrar evidencias, responsables y aprobación.	Implantación documentada y aceptada.	Pendiente de consolidación.


7. Procedimiento de implantación
7.1. Preparación del repositorio
1. Abrir el proyecto RefugiPet en Visual Studio Code.
2. Verificar la rama activa y revisar los archivos modificados:
   git branch --show-current
   git status
3. Comprobar que el código a publicar corresponde a la versión validada.
4. Confirmar que no se incluyen archivos .env ni credenciales.
5. Realizar un commit y subir únicamente los archivos que realmente deben publicarse.
6. Conservar la referencia del commit utilizado para la implantación.
Precaución: no ejecutar comandos que borren cambios locales sin revisarlos previamente.
7.2. Configuración de base de datos (Neon)
1. Ingresar con una cuenta autorizada al proyecto de Neon.
2. Comprobar que la base de datos PostgreSQL existe y se encuentra accesible.
3. Verificar que se hayan creado las tablas y columnas requeridas por los modelos del backend, incluidas las relacionadas con usuarios, mascotas, adopciones, contactos y refugios.
4. Configurar la cadena de conexión exclusivamente en el entorno privado del backend.
5. Realizar consultas de prueba y verificar los datos esperados.
6. Antes de modificar tablas o migrar datos, crear un respaldo y comprobar cómo se restauraría.
Evidencia sugerida: captura del listado de tablas sin mostrar contraseñas ni cadenas de conexión.
7.3. Implantación del backend en Render
1. Comprobar que las dependencias del backend y el comando de inicio estén correctamente definidos en el servicio de Render.
2. Revisar que las variables privadas utilizadas por FastAPI estén configuradas en Render.
3. Vincular el backend con Neon y Cloudinary según corresponda.
4. Desplegar la versión del backend preparada para producción.
5. Consultar los registros del servicio para detectar errores de importación, conexión o arranque.
6. Comprobar que la API responde y que sus endpoints pueden atender solicitudes autorizadas.
Nota: el comando de inicio y los nombres exactos de variables deben copiarse de la configuración real del proyecto; no se incluyen valores inventados en este documento.
7.4. Implantación del frontend en Vercel
1. Abrir una terminal en la carpeta frontend.
2. Instalar dependencias cuando sea necesario:
   npm install
3. Comprobar la compilación:
   npm run build
4. Revisar en Vercel la variable utilizada para la URL de la API:
   VITE_API_URL=https://refugipet-backend.onrender.com/api
5. Publicar la versión validada con el procedimiento utilizado en el proyecto:
   npx vercel --prod
6. Abrir https://refugipet.vercel.app y comprobar las páginas principales.
Nota: actualizar GitHub y publicar en Vercel son acciones diferentes cuando el despliegue se realiza manualmente con la CLI.
7.5. Integración de Cloudinary
1. Confirmar la configuración de credenciales en el entorno correspondiente.
2. Subir una imagen de prueba desde una cuenta autorizada.
3. Comprobar que la imagen se muestra desde la interfaz de la mascota.
4. Revisar que no se filtren credenciales de Cloudinary al navegador o al repositorio.
7.6. Validación de la conexión entre componentes
1. Abrir la interfaz publicada de RefugiPet.
2. Registrar un usuario de prueba.
3. Iniciar sesión y comprobar la información obtenida desde la API.
4. Entrar con una cuenta administrativa autorizada.
5. Publicar una mascota de prueba y comprobar que aparece en la vista de usuario.
6. Revisar el resultado en la base de datos y los registros del backend.
7. Ejecutar los casos de prueba pendientes de adopciones, refugios, contactos y recuperación de contraseña.
8. Plan de pruebas de aceptación
Se propone completar la siguiente matriz para respaldar el cierre de la implantación:
ID	Prueba	Resultado esperado	Estado actual de evidencia
PI-01	Abrir página publicada	Carga la página principal.	Comprobado previamente.
PI-02	Registrar usuario	Cuenta creada correctamente.	Comprobado previamente.
PI-03	Iniciar sesión	Acceso con credenciales válidas.	Comprobado previamente.
PI-04	Acceder como administrador	Se muestran las funciones autorizadas.	Comprobado parcialmente.
PI-05	Publicar mascota	Se registra una mascota desde administración.	Comprobado previamente.
PI-06	Consultar mascota publicada	Visible desde cuenta de usuario.	Comprobado previamente.
PI-07	Solicitar adopción	Se registra la solicitud sin errores.	Pendiente de prueba final.
PI-08	Aprobar o rechazar adopción	Estado actualizado correctamente.	Pendiente de prueba final.
PI-09	Registrar y aprobar refugio	Se respeta el flujo de autorización.	Pendiente de prueba final.
PI-10	Recuperar contraseña	El correo y enlace funcionan.	Pendiente de prueba final.
PI-11	Enviar contacto	Mensaje registrado correctamente.	Pendiente de consolidar evidencia.
PI-12	Abrir en móvil	Interfaz usable sin desbordamientos graves.	Pendiente de prueba final.
PI-13	Probar permisos	Usuario común no accede a operaciones de admin.	Pendiente de prueba final.


Criterio de cierre: las pruebas críticas de registro, login, roles, publicación de mascotas, adopción, refugios y persistencia de datos deben completarse con resultado y evidencia. Si alguna falla, debe registrarse como incidencia antes de aprobar la implantación.
9. Plan de seguridad
- Usar HTTPS en los servicios publicados.
- Almacenar contraseñas mediante algoritmos de hash seguros, nunca en texto plano.
- Verificar los tokens JWT y sus fechas de expiración.
- Aplicar permisos por roles en el backend, no solo en los botones de la interfaz.
- Mantener las configuraciones sensibles fuera del repositorio.
- Validar los datos recibidos en formularios y endpoints.
- Revisar los permisos y la configuración CORS para los dominios autorizados.
- Evitar utilizar datos personales reales durante las demostraciones y pruebas públicas.
- Revisar los registros de errores sin exponer información confidencial.
10. Plan de respaldo y recuperación
10.1. Elementos que se deben respaldar
Elemento	Método propuesto
Código fuente	Repositorio GitHub y referencia del commit estable.
Base de datos	Exportación de PostgreSQL o herramienta de respaldo disponible en Neon.
Imágenes	Verificación de disponibilidad y mecanismos de recuperación de Cloudinary según el plan contratado.
Configuración	Inventario privado de variables y servicios, sin copiar secretos al repositorio.
Documentación	Documentos del proyecto versionados en docs/.


10.2. Frecuencia propuesta
- Antes de cada modificación importante: realizar respaldo de la base de datos.
- Durante la operación: programar respaldos de acuerdo con el uso real y las posibilidades del servicio.
- Después de cambios importantes: comprobar la integridad de datos y la disponibilidad de la plataforma.
La frecuencia anterior es una propuesta; no se afirma que ya exista una tarea automática configurada.
10.3. Recuperación ante fallos
1. Identificar si el problema corresponde al frontend, backend, base de datos o imágenes.
2. Revisar el estado de Vercel, Render, Neon y Cloudinary.
3. Consultar registros del servicio afectado.
4. Si el problema comenzó tras un despliegue, volver a la última versión estable mediante el mecanismo autorizado del proveedor.
5. Si hubo pérdida o corrupción de datos, recuperar el respaldo verificado siguiendo el procedimiento de PostgreSQL/Neon.
6. Ejecutar nuevamente las pruebas de registro, login y consulta de mascotas.
7. Registrar la incidencia, la solución y las medidas para evitar que se repita.
Importante: no restaurar un respaldo sobre producción sin comprobar su origen, fecha, compatibilidad y posible pérdida de datos nuevos.
11. Riesgos y contingencias
Riesgo	Consecuencia	Prevención o contingencia
Fallo de Render	La API no responde.	Revisar el servicio y los registros; restaurar el despliegue estable.
Fallo de Vercel	La interfaz no carga.	Revisar compilación, despliegue y variables de entorno.
Fallo de conexión a Neon	No se pueden guardar o consultar datos.	Comprobar conectividad y credenciales; tener respaldo verificado.
Diferencia de esquema	Errores por tablas o columnas faltantes.	Aplicar cambios de base de datos controlados y documentados.
Falla de Cloudinary	Imágenes no disponibles.	Revisar credenciales y servicio; comprobar mecanismos de recuperación.
Credenciales expuestas	Riesgo de acceso no autorizado.	Revocar/rotar secretos y mantenerlos fuera de GitHub.
Error en cambios de código	Se rompe una función existente.	Compilar, probar y conservar una versión estable.
Problemas en correo de recuperación	Usuarios no pueden recuperar acceso.	Probar el servicio y registrar la incidencia hasta resolverla.


12. Responsables
Rol	Responsabilidad
Equipo de desarrollo	Preparar código, configurar servicios, realizar pruebas y registrar evidencias.
Responsable del backend	Revisar API, permisos, variables de entorno y conexión a datos.
Responsable del frontend	Compilar, publicar interfaz y verificar navegación y formularios.
Responsable de base de datos	Comprobar estructura, integridad y respaldos.
Responsable de calidad	Ejecutar matriz de pruebas y consolidar incidencias.
Instructor/evaluador	Revisar evidencias y criterios de evaluación, según corresponda.


Asignación de nombres: pendiente de confirmar por el equipo. Una persona puede asumir más de una función.
13. Cronograma de cierre propuesto
Orden	Actividad	Evidencia requerida
1	Verificar versión publicada y servicios.	Capturas de Vercel, Render y página accesible.
2	Revisar datos y configuración segura.	Captura de tablas, sin mostrar credenciales.
3	Ejecutar pruebas por rol.	Matriz de pruebas con resultados.
4	Probar adopciones, refugios y contraseña.	Capturas de flujos y registro de incidencias.
5	Verificar respaldo y recuperación.	Registro del respaldo y prueba controlada.
6	Actualizar manuales y documentación.	Archivos revisados y versionados.
7	Realizar revisión final para sustentación.	Lista de chequeo firmada o validada por el equipo.


No se asignan fechas ni duraciones inventadas. Deben establecerse según el cronograma real de entrega.
14. Evidencias para entregar al SENA
Se recomienda incluir capturas de pantalla o registros de:
1. Página inicial de RefugiPet funcionando en Vercel.
2. Registro e inicio de sesión exitosos.
3. Panel administrativo.
4. Creación de una mascota y visualización en la cuenta de usuario.
5. Estado del servicio de backend en Render.
6. Estructura de la base de datos en Neon, sin exponer secretos.
7. Imágenes funcionando desde Cloudinary.
8. Prueba del proceso de adopción completo.
9. Registro y aprobación de refugios.
10. Matriz de pruebas con resultados y registro de incidencias.
11. Registro de respaldo y comprobación de restauración.
12. Historial de versiones o commit correspondiente al despliegue.
Las evidencias aún no obtenidas deben marcarse como pendientes, nunca como realizadas.
15. Criterios de aceptación de la implantación
La implantación podrá considerarse cerrada cuando:
- La página y la API estén disponibles a través de sus direcciones de producción.
- El registro, inicio de sesión y consulta de mascotas funcionen correctamente.
- Los roles y permisos impidan accesos no autorizados.
- El proceso de adopción y la gestión de refugios hayan sido probados.
- La información se guarde de manera consistente en PostgreSQL.
- Las imágenes puedan visualizarse correctamente.
- Las incidencias críticas estén resueltas o claramente documentadas y aceptadas.
- Existan evidencias de las pruebas y un procedimiento verificable de respaldo.
- El equipo haya revisado y aprobado la versión destinada a la sustentación.
16. Estado actual y conclusión
RefugiPet cuenta con un frontend publicado en Vercel, un backend implementado en FastAPI y desplegado en Render, una base de datos PostgreSQL en Neon y un servicio de imágenes integrado con Cloudinary. Se han comprobado previamente flujos importantes, como el registro, el inicio de sesión y la publicación de mascotas desde administración con visualización posterior desde una cuenta de usuario.

La implantación técnica inicial está realizada, pero el cierre formal depende de completar las pruebas de adopciones, refugios, recuperación de contraseña, permisos, respaldo y revisión de evidencias. Esto permite presentar al SENA un informe fiel al progreso del proyecto, diferenciando los logros obtenidos de las actividades pendientes.
Documento: Plan de Implantación — RefugiPet
Programa: Tecnólogo en Análisis y Desarrollo de Software
Ficha: 3407187
Año: 2026