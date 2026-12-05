MANUAL TÉCNICO DE INSTALACIÓN Y DESPLIEGUE — REFUGIPET
Proyecto: RefugiPet — Plataforma web de adopción de mascotas
Programa: Tecnólogo en Análisis y Desarrollo de Software (ADSO)
Institución: Servicio Nacional de Aprendizaje (SENA)
Ficha: 3407187
Año: 2026
Versión del documento: 1.0
Estado: Guía de instalación y despliegue; algunos valores deben verificarse en el repositorio actualizado.
1. Introducción
Este manual explica cómo preparar un equipo para ejecutar RefugiPet, instalar sus dependencias, configurar los servicios y poner en funcionamiento el frontend y el backend. También describe el despliegue en la nube y cómo identificar errores frecuentes.

Se redacta a partir de la arquitectura y los procedimientos utilizados durante el desarrollo del proyecto. Los nombres exactos de variables, puertos, dependencias y comandos de Docker deben contrastarse con los archivos actuales del repositorio antes de ejecutar una instalación nueva.
2. Objetivo
Documentar el proceso técnico necesario para instalar, configurar, ejecutar, probar y desplegar RefugiPet, de manera que otro integrante del equipo pueda reproducir el ambiente de desarrollo de forma segura.
2.1 Objetivos específicos
- Identificar los componentes y herramientas necesarias.
- Explicar la instalación local del frontend y backend.
- Describir la conexión a PostgreSQL local o en Neon.
- Establecer el tratamiento correcto de variables de entorno.
- Mostrar cómo comprobar la API y la interfaz.
- Documentar la publicación en Vercel y Render.
- Registrar errores frecuentes y recomendaciones de seguridad.
3. Descripción y arquitectura del sistema
RefugiPet conecta a personas interesadas en adoptar mascotas con los recursos de la plataforma. El sistema contempla usuarios, administradores y refugios.
Navegador (usuario)
       |
       v
React + Vite (frontend)
       | Solicitudes a /api
       v
FastAPI (backend)
       |             \
       v              v
PostgreSQL       Cloudinary
(local o Neon)   (fotografías)
Componente	Herramienta	Función
Frontend	React + Vite + CSS	Interfaces, formularios y navegación
Backend	Python + FastAPI	API, autenticación y reglas de negocio
ORM	SQLAlchemy	Comunicación con PostgreSQL
Base de datos	PostgreSQL	Almacenamiento de información
Imágenes	Cloudinary	Almacenamiento de fotografías de mascotas
Versionamiento	Git y GitHub	Control y colaboración del código
Contenedores	Docker / Docker Compose	Apoyo al entorno local
Frontend publicado	Vercel	Hospedaje de la interfaz
Backend publicado	Render	Hospedaje de la API
BD en la nube	Neon	PostgreSQL remoto


4. Estructura del repositorio
La organización general del proyecto es:
Refugipet-3407187/
├── backend/
│   ├── app/
│   └── ...
├── frontend/
│   ├── src/
│   ├── package.json
│   └── ...
├── database/
├── docs/
├── docker-compose.yml
└── ...
Los tres puntos (...) representan archivos o carpetas adicionales. La estructura exacta debe revisarse después de clonar la versión vigente.

Repositorio: https://github.com/Valu77/Refugipet-3407187
5. Requisitos previos
Para el desarrollo local se necesita:
- Computador con Windows, Linux o macOS.
- Conexión a Internet para clonar el repositorio e instalar dependencias.
- Visual Studio Code u otro editor de código.
- Git instalado.
- Node.js y npm compatibles con la versión del frontend.
- Python compatible con las dependencias del backend.
- PostgreSQL local o acceso autorizado a una base de datos Neon.
- Docker Desktop, solo si se decide usar el servicio de base de datos del archivo Compose.
- Acceso autorizado a Cloudinary si se van a probar fotografías nuevas.
Verificación en terminal:
 git --version
 node --version
 npm --version
 python --version
 docker --version
Si algún comando no se reconoce, instalar la herramienta correspondiente y volver a abrir la terminal. La versión requerida debe confirmarse en los archivos del proyecto.
6. Obtener el código fuente
1. Abrir PowerShell o la terminal de VS Code.
2. Ir a la carpeta donde se guardará el proyecto.
3. Ejecutar:
git clone https://github.com/Valu77/Refugipet-3407187.git
cd Refugipet-3407187
4. Comprobar la rama y el estado:
git branch --show-current
git status
5. Si se requiere una rama distinta de main, confirmar que exista en el remoto y cambiar a ella. Durante el desarrollo se utilizó, entre otras, la rama fix/seguridad-adopciones:
git fetch origin
git switch fix/seguridad-adopciones
Nota: cambiar de rama no es obligatorio para todas las instalaciones; depende de cuál se haya seleccionado para la entrega.
7. Instalación del frontend
1. Entrar a la carpeta del frontend:
cd frontend
2. Instalar dependencias de package.json:
npm install
3. Configurar la dirección de la API. En el frontend se ha utilizado la variable VITE_API_URL. Para trabajar con la API local, un ejemplo de archivo frontend/.env.local es:
VITE_API_URL=http://127.0.0.1:8000/api
4. Iniciar Vite:
npm run dev
5. Abrir en el navegador la dirección que muestre la terminal; frecuentemente es http://localhost:5173.
6. Para verificar la compilación de producción:
npm run build
Importante: las variables con prefijo VITE_ se incluyen en el frontend compilado. No guardar contraseñas, tokens privados ni conexiones de base de datos en estas variables.
8. Instalación del backend
En otra terminal, desde la raíz del repositorio:
cd backend
8.1 Crear un entorno virtual (Windows)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
Si la activación de PowerShell está restringida, puede ejecutarse Python directamente desde .venv\Scripts\python.exe sin modificar políticas de seguridad del equipo.
8.2 Instalar las dependencias
Si el repositorio tiene requirements.txt:
python -m pip install -r requirements.txt
Si la instalación usa otro archivo o gestor de paquetes, seguir las instrucciones vigentes del backend. En el proyecto se presentaron errores por dependencias faltantes, como psycopg, python-multipart y email-validator; deben estar declaradas en las dependencias de la versión final, no instalarse sin control de versiones.
8.3 Configurar variables de entorno
Crear el archivo backend/.env a partir de backend/.env.example, si existe. El backend requiere la conexión PostgreSQL y secretos de autenticación. También puede necesitar credenciales de Cloudinary y del servicio de correo.

No se incluyen nombres adicionales ni valores de ejemplo para secretos, porque se deben copiar del archivo de ejemplo o de la configuración real del proyecto. Nunca publicar el .env en GitHub, enviarlo en capturas ni incluirlo en el manual.
8.4 Iniciar FastAPI
Desde la carpeta backend:
python -m uvicorn app.main:app --reload
La API suele quedar en http://127.0.0.1:8000, siempre que el puerto esté disponible. Para revisar la documentación automática, acceder a:
- http://127.0.0.1:8000/docs
El comando corresponde al inicio local utilizado en RefugiPet; si el módulo de entrada cambió, debe actualizarse.
9. Configuración de PostgreSQL
RefugiPet ha utilizado PostgreSQL durante el desarrollo, primero de forma local y posteriormente con Neon para el sistema publicado.
9.1 Alternativa A: base de datos local con Docker
1. Abrir Docker Desktop y confirmar que está funcionando.
2. Desde la raíz del proyecto, revisar el archivo docker-compose.yml antes de ejecutarlo. Confirmar qué servicios, puertos, volúmenes y variables define.
3. Si el archivo está preparado para levantar PostgreSQL, ejecutar:
docker compose up -d
4. Comprobar el estado de los contenedores:
docker compose ps
5. Configurar la conexión del backend usando los datos declarados en Compose.
6. Verificar si el proyecto incluye scripts SQL o migraciones para crear el esquema e importar datos.
Advertencia: clonar el repositorio y ejecutar Docker no garantiza que aparezcan los datos anteriores. Eso requiere que los scripts de inicialización, respaldos o volúmenes estén configurados correctamente. No ejecutar docker compose down -v sin respaldo: puede eliminar los datos almacenados en volúmenes.
9.2 Alternativa B: base de datos Neon
1. Ingresar al proyecto autorizado de Neon.
2. Localizar la cadena de conexión PostgreSQL en el panel privado.
3. Configurarla como variable de entorno del backend, según el nombre esperado por su configuración.
4. Confirmar las tablas necesarias, incluidos los módulos de usuarios, mascotas, adopciones, contactos y refugios.
5. Probar el inicio del backend y las operaciones de lectura/escritura.
Seguridad: no copiar la cadena de conexión a archivos públicos ni capturas destinadas a GitHub.
9.3 Migraciones y datos
No se debe asumir que create_all() sustituye el control de migraciones de un sistema existente. Antes de crear, eliminar o modificar columnas, comprobar el esquema actual y hacer un respaldo. En el proyecto fue necesario ajustar diferencias entre la base local y Neon.
10. Conexión entre frontend y backend
1. Iniciar el backend y verificar que responde.
2. Iniciar el frontend en otra terminal.
3. Asegurarse de que VITE_API_URL apunte a la API correcta.
4. Probar registro e inicio de sesión desde la interfaz.
5. Acceder al catálogo de mascotas.
6. Comprobar en las herramientas de desarrollo del navegador que las solicitudes lleguen al backend esperado.
Si aparece un error de CORS, revisar los orígenes permitidos configurados en FastAPI. No se recomienda habilitar orígenes indiscriminadamente en producción.
11. Ejecución habitual en el computador
Terminal 1 — Backend
cd backend
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
Terminal 2 — Frontend
cd frontend
npm run dev
Si se usa PostgreSQL local con Compose, iniciar el contenedor antes del backend. Si el backend apunta a Neon, verificar Internet y la configuración autorizada.

Para detener los servidores se puede usar Ctrl + C en sus respectivas terminales.
12. Despliegue de producción
En la configuración trabajada durante el desarrollo:
Servicio	Uso	Dirección conocida
Vercel	Frontend	https://refugipet.vercel.app
Render	Backend	https://refugipet-backend.onrender.com
Neon	Base de datos	Proyecto privado del equipo
Cloudinary	Fotografías	Cuenta y configuración privadas


12.1 Frontend en Vercel
1. Abrir frontend y ejecutar:
npm run build
2. Verificar que la variable de entorno de producción VITE_API_URL apunte al backend, por ejemplo:
VITE_API_URL=https://refugipet-backend.onrender.com/api
3. Si se utiliza Vercel CLI, desplegar desde la carpeta vinculada al proyecto:
npx vercel --prod
4. Comprobar que el sitio público carga correctamente, incluidas sus rutas.
12.2 Backend en Render
1. Abrir el servicio autorizado de Render.
2. Confirmar la rama y el commit a desplegar.
3. Revisar el comando de construcción e inicio que realmente estén configurados.
4. Confirmar las variables privadas de conexión, autenticación, imágenes y correo, si corresponden.
5. Desplegar y revisar los registros del servicio.
6. Comprobar el acceso a la documentación de la API y el funcionamiento de endpoints autorizados.
12.3 Base de datos e imágenes
- En Neon, revisar conexión y estructura de tablas sin exponer credenciales.
- En Cloudinary, comprobar que las nuevas fotografías se almacenen y sus URL funcionen.
- Verificar las restricciones de seguridad y los límites de los servicios contratados.
13. Pruebas recomendadas después de instalar
N.º	Prueba	Resultado esperado	Estado de evidencia
1	Abrir página principal	Carga sin errores	Probado anteriormente
2	Registrar usuario	Cuenta creada	Probado anteriormente
3	Iniciar sesión	Acceso con credenciales válidas	Probado anteriormente
4	Consultar mascotas	Catálogo con registros	Probado anteriormente
5	Publicar mascota desde admin	Se guarda y aparece en catálogo	Probado anteriormente
6	Enviar solicitud de adopción	Solicitud registrada	Verificación final pendiente
7	Aprobar/rechazar solicitud	Estado actualizado	Verificación final pendiente
8	Registrar y aprobar refugio	Flujo autorizado	Verificación final pendiente
9	Recuperar contraseña	Enlace y cambio correctos	Verificación final pendiente
10	Probar en móvil	Navegación y formularios utilizables	Verificación final pendiente


Nota: los estados anteriores describen evidencia conocida en el desarrollo, no una ejecución de pruebas realizada al elaborar este manual.
14. Solución de problemas frecuentes
Problema	Posible causa	Qué revisar
npm no se reconoce	Node.js no instalado o fuera de PATH	node --version, npm --version
ModuleNotFoundError	Dependencia Python faltante	Entorno virtual y archivo de dependencias
python-multipart faltante	Formularios con archivos	Dependencias del backend
Error de psycopg	Controlador PostgreSQL faltante	Dependencias instaladas
Error de conexión a la BD	URL incorrecta, servicio caído o red	Configuración privada y estado de PostgreSQL
Error CORS	Origen no autorizado	Configuración CORS del backend
Registro o login no funciona	API mal apuntada o error del servidor	VITE_API_URL, consola y logs
Imágenes no cargan	Enlace o integración de almacenamiento	URL, permisos y Cloudinary
Pantalla blanca del frontend	Error de JavaScript o compilación	Consola del navegador y npm run build
Puerto 5173 o 8000 ocupado	Otro proceso en ejecución	Mensaje de terminal y puertos usados


15. Buenas prácticas de seguridad
- Guardar contraseñas y tokens fuera del repositorio.
- Mantener .env y .env.local excluidos mediante .gitignore cuando contienen datos sensibles.
- Utilizar roles y permisos del backend; no confiar solo en ocultar botones del frontend.
- No subir bases de datos completas ni datos personales reales al repositorio.
- Validar entradas, restringir cargas de archivos y conservar dependencias actualizadas.
- Crear respaldos antes de cambios en el esquema PostgreSQL.
- Evitar publicar capturas con correos personales, claves o cadenas de conexión.
16. Copias de seguridad y mantenimiento
Antes de cambios importantes:
1. Identificar la base de datos que realmente utiliza la versión publicada.
2. Exportar un respaldo con una herramienta compatible con PostgreSQL o el servicio autorizado.
3. Guardar el respaldo en un lugar protegido, fuera del repositorio público.
4. Registrar fecha, responsable, versión del esquema y procedimiento de recuperación.
5. Realizar una prueba de restauración en una base de datos de ensayo antes de considerar validado el respaldo.
Para mantenimiento, revisar periódicamente logs, dependencias, errores reportados y funcionamiento de las rutas principales. No se afirma que exista una rutina de respaldo automático mientras no se compruebe su configuración.
17. Evidencias que se deben anexar para el SENA
- Captura del repositorio y su estructura.
- Captura de la terminal con frontend funcionando.
- Captura de FastAPI /docs.
- Captura de las tablas de PostgreSQL, sin credenciales.
- Captura del panel de Vercel con despliegue realizado.
- Captura del servicio Render funcionando.
- Captura de una mascota creada desde el administrador y visible en el catálogo.
- Matriz de pruebas con fecha, resultado y responsable.
- Evidencia de respaldo y restauración de base de datos cuando se complete.
18. Conclusión
RefugiPet combina un frontend React, un backend FastAPI y una base de datos PostgreSQL. El proyecto también utiliza servicios en la nube para publicar la aplicación y gestionar imágenes.

Este manual recoge el procedimiento general de instalación y los pasos empleados durante el desarrollo. Para cerrar la entrega técnica, el equipo debe confirmar los nombres de variables y dependencias actuales, ejecutar la instalación en un equipo limpio y registrar evidencias de las pruebas pendientes.
Fin del Manual Técnico de Instalación — RefugiPet