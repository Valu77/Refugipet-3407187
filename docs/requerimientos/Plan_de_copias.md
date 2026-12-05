PLAN DE COPIAS DE SEGURIDAD Y MIGRACIÓN DE DATOS
Proyecto: RefugiPet - Plataforma web de adopción de mascotas
Programa: Tecnólogo en Análisis y Desarrollo de Software (ADSO)
Institución: Servicio Nacional de Aprendizaje (SENA)
Ficha: 3407187
Versión del documento: 1.0
Fecha: Diciembre de 2026
Estado: Plan documentado; pruebas formales de recuperación pendientes de registrar
1. Introducción
RefugiPet utiliza una base de datos PostgreSQL para almacenar información necesaria para el funcionamiento de la plataforma, como cuentas de usuario, mascotas, refugios y solicitudes de adopción. Durante el desarrollo se trabajó con PostgreSQL en entornos locales, incluido Docker, y posteriormente se configuró una base de datos alojada en Neon para la versión publicada.

Este documento establece procedimientos de respaldo, restauración y migración destinados a reducir la pérdida de información y facilitar la recuperación del sistema ante errores, cambios de equipo o problemas de configuración. Es un plan operativo: no constituye evidencia de que todos los procedimientos hayan sido ejecutados y aprobados.
2. Objetivos
2.1. Objetivo general
Definir un proceso organizado y verificable para realizar copias de seguridad, restaurar y migrar los datos de RefugiPet, procurando su integridad, disponibilidad y confidencialidad.
2.2. Objetivos específicos
- Identificar la información y los servicios que requieren respaldo.
- Establecer responsables, frecuencia de ejecución y criterios de conservación.
- Describir cómo generar y comprobar respaldos de PostgreSQL.
- Documentar una restauración de prueba sin afectar la base de datos de producción.
- Registrar el procedimiento de migración desde un entorno local a Neon.
- Definir acciones ante errores y evidencias para la entrega al SENA.
3. Alcance
El plan cubre:
- Base de datos PostgreSQL: usuarios, mascotas, adopciones, refugios y otras tablas presentes en la versión vigente del proyecto.
- Código fuente y documentación: repositorio Git de RefugiPet y archivos Markdown de docs/.
- Configuración: nombres y finalidad de variables de entorno, sin publicar sus valores secretos.
- Imágenes: archivos almacenados en Cloudinary y cualquier archivo local de mascotas que todavía sea relevante.
No se considera que una copia del repositorio sustituya una copia de PostgreSQL. Las fotografías alojadas externamente requieren una estrategia de conservación independiente, de acuerdo con las opciones del proveedor.
4. Entornos y componentes
Componente	Entorno	Función	Consideración de respaldo
React + Vite	Local / Vercel	Interfaz de usuario	Git y configuración del despliegue
FastAPI	Local / Render	API y lógica del sistema	Git, dependencias y variables documentadas
PostgreSQL	Local / Docker	Datos de desarrollo	Exportación pg_dump y volúmenes pertinentes
PostgreSQL en Neon	Nube	Base de datos utilizada por la aplicación publicada	Exportación lógica y mecanismos del proveedor, si están habilitados
Cloudinary	Nube	Imágenes de mascotas	Revisar conservación y exportación de recursos
GitHub	Nube	Código y documentación	Mantener ramas y una copia independiente cuando sea necesario
Estado conocido: se realizó el paso desde una base de datos de desarrollo a Neon, se configuró el backend en Render y el frontend en Vercel. La existencia de un calendario de respaldos ejecutándose automáticamente no está verificada.
5. Información prioritaria
Prioridad	Información	Riesgo de pérdida
Alta	Cuentas, roles y relaciones entre usuarios	Pérdida de acceso y permisos
Alta	Mascotas y su disponibilidad	Catálogo incompleto o desactualizado
Alta	Solicitudes y estados de adopción	Pérdida del seguimiento del trámite
Alta	Datos de refugios y aprobaciones	Alteración del proceso de administración
Media	Mensajes de contacto guardados en la base de datos	Pérdida de comunicaciones
Media	Fotografías y referencias de imágenes	Mascotas sin fotografía
Alta	Código fuente y estructura de migraciones	Dificultad para recuperar o reinstalar el sistema
Nota: el conjunto exacto de tablas debe verificarse con el esquema actual de Neon. No se deben dar por existentes tablas que aún no hayan sido creadas o migradas.
6. Política propuesta de copias de seguridad
Se propone la siguiente política como punto de partida, pendiente de aprobación por el equipo:
Tipo	Frecuencia propuesta	Conservación propuesta	Destino
Copia completa de PostgreSQL de producción	Diaria	7 copias diarias	Almacenamiento privado separado del servidor
Copia semanal de PostgreSQL	Semanal	4 copias semanales	Ubicación privada con acceso restringido
Copia previa a cambios críticos	Antes de migraciones o cambios de esquema	Hasta completar la validación del cambio	Almacenamiento privado
Copia de código y documentación	En cada cambio relevante	Historial Git y copia adicional periódica	GitHub y respaldo independiente
Revisión de imágenes externas	Mensual	Según política del proveedor y necesidades del proyecto	Cloudinary / destino autorizado
Estas frecuencias no significan que actualmente exista un trabajo automático activo. Para implementarlas se deberá asignar una herramienta, un responsable y comprobar el resultado de cada ejecución.
6.1. Seguridad de los respaldos
- Guardar los archivos de respaldo en una carpeta fuera del repositorio público.
- Limitar el acceso al equipo autorizado y cifrar los respaldos cuando se almacenen o transporten.
- No escribir contraseñas, tokens ni cadenas DATABASE_URL completas dentro de la documentación o capturas.
- No compartir respaldos que incluyan datos personales reales mediante enlaces públicos.
- Comprobar que el almacenamiento tenga espacio suficiente y que los archivos se puedan leer.
- Aplicar la política de eliminación de copias antiguas solo después de verificar que existen copias recuperables.
7. Procedimiento de respaldo de PostgreSQL en Neon
Requisitos previos: disponer de PostgreSQL Client Tools (pg_dump y pg_restore), conectividad autorizada a Neon y permisos sobre la base de datos.
7.1. Preparar el destino
Crear una carpeta local de respaldo fuera de la carpeta del repositorio, por ejemplo C:\RespaldosRefugiPet. El nombre del archivo puede incluir la fecha de ejecución.
7.2. Ejecutar desde PowerShell en Windows
La variable DATABASE_URL debe cargarse de manera privada en la sesión, sin copiarla en los entregables ni enviarla a GitHub. Si está configurada, se puede ejecutar:
New-Item -ItemType Directory -Force "C:\RespaldosRefugiPet"
$fecha = Get-Date -Format "yyyy-MM-dd_HH-mm"
$archivo = "C:\RespaldosRefugiPet\refugipet_$fecha.dump"
pg_dump --dbname="$env:DATABASE_URL" --format=custom --no-owner --no-privileges --file="$archivo"
if ($LASTEXITCODE -ne 0) { throw "El respaldo falló" }
pg_restore --list "$archivo"
Importante: si DATABASE_URL no está definida, pg_dump no podrá conectarse. La URL se obtiene desde la configuración autorizada de Neon. No se debe mostrar ni registrar su valor en el informe.
7.3. Qué registrar como evidencia
- Fecha y hora.
- Entorno respaldado: producción o pruebas.
- Nombre del archivo (sin exponer credenciales).
- Tamaño del archivo y ubicación protegida.
- Resultado del comando y comprobación con pg_restore --list.
- Nombre del responsable.
Que pg_restore --list funcione no garantiza por sí solo que la restauración completa sea exitosa; para validarlo se debe ejecutar una restauración de prueba.
8. Respaldo de PostgreSQL con Docker (entorno local)
En el equipo donde se utilice Docker Compose:
docker compose ps
Consultar el nombre del servicio de PostgreSQL en docker-compose.yml. El ejemplo siguiente usa db como nombre ilustrativo y postgres como usuario ilustrativo. Sustituirlos por los nombres definidos realmente en el proyecto:
docker compose exec -T db pg_dump -U postgres -d refugipet -Fc > "C:\RespaldosRefugiPet\refugipet_local.dump"
Precaución en Windows: la redirección de PowerShell puede alterar datos binarios en ciertas versiones. Para un respaldo binario seguro, preferir pg_dump --file ejecutado dentro del contenedor y extraerlo con docker cp, o realizar el respaldo desde las herramientas PostgreSQL instaladas en el equipo mediante una conexión TCP. Ejemplo genérico:
docker compose exec db sh -c 'pg_dump -U postgres -d refugipet -Fc -f /tmp/refugipet_local.dump'
# Reemplazar <nombre_contenedor> por el obtenido con docker compose ps.
docker cp <nombre_contenedor>:/tmp/refugipet_local.dump "C:\RespaldosRefugiPet\refugipet_local.dump"
Los parámetros deben ajustarse tras revisar el docker-compose.yml real. No eliminar los volúmenes de Docker durante el procedimiento de respaldo.
9. Verificación y restauración de prueba
La prueba debe realizarse en una base de datos nueva y aislada, nunca directamente sobre la base de producción.
9.1. Pasos
1. Crear una base de datos de prueba vacía a la que se tenga autorización de acceso.
2. Registrar su conexión en una variable privada, por ejemplo RESTORE_DATABASE_URL.
3. Restaurar el archivo generado con pg_restore.
4. Comprobar que las tablas esperadas existan y que se puedan consultar registros de prueba.
5. Comparar cantidades y relaciones principales contra el origen autorizado.
6. Probar que la aplicación o la API pueda consultar el entorno restaurado, usando credenciales de prueba.
7. Registrar el resultado y eliminar los datos de prueba según la política del proyecto.
9.2. Comandos ilustrativos
pg_restore --dbname="$env:RESTORE_DATABASE_URL" --no-owner --no-privileges --exit-on-error "C:\RespaldosRefugiPet\refugipet_FECHA.dump"
if ($LASTEXITCODE -ne 0) { throw "Falló la restauración" }
psql "$env:RESTORE_DATABASE_URL" -c "SELECT tablename FROM pg_tables WHERE schemaname = 'public' ORDER BY tablename;"
Se debe reemplazar refugipet_FECHA.dump por el nombre del respaldo real. El destino tiene que ser una base vacía o preparada expresamente para restaurar. No utilizar las opciones --clean ni --create en producción sin una autorización y un procedimiento específico de recuperación.
9.3. Criterios de éxito
- La restauración termina sin errores.
- Se observan las tablas que corresponden al esquema vigente.
- Las relaciones y claves foráneas se mantienen.
- Los registros de prueba se pueden consultar.
- Las credenciales y datos personales no se exponen.
10. Plan de migración de PostgreSQL local a Neon
10.1. Situación del proyecto
Durante el desarrollo de RefugiPet se utilizó PostgreSQL en equipos locales y se trabajó con Docker para facilitar la ejecución en diferentes computadores. Posteriormente se adoptó Neon para disponer de una base de datos accesible por el backend publicado en Render.

En el proceso de configuración se detectaron diferencias de esquema, como columnas que debían ajustarse en la base remota. Esto demuestra por qué es necesario comparar las estructuras antes de considerar terminada una migración.
10.2. Procedimiento documentado y recomendado
1. Inventario: identificar tablas, índices, restricciones, relaciones y versión de PostgreSQL.
2. Respaldo previo: generar una copia completa del origen y comprobar que el archivo sea legible.
3. Destino: crear la base o rama de pruebas en Neon y obtener acceso autorizado.
4. Revisión de esquema: comparar estructura local y remota; preparar los cambios necesarios mediante scripts versionados.
5. Migración: restaurar un respaldo compatible o aplicar scripts SQL/migraciones controladas.
6. Configuración: actualizar DATABASE_URL en el servicio backend mediante las variables seguras de Render, no dentro del repositorio.
7. Validación: comprobar integridad de tablas y relaciones, login, consulta y publicación de mascotas.
8. Puesta en servicio: habilitar el acceso de la aplicación después de validar los resultados.
9. Seguimiento: supervisar errores de conexión, fallos en consultas y comportamiento de las funciones principales.
Aclaración: los pasos anteriores describen un procedimiento ordenado para documentar y repetir una migración. No implican que cada paso haya quedado evidenciado en una ejecución formal anterior.
11. Plan de recuperación ante incidentes
Incidente	Acción inicial	Recuperación propuesta
Eliminación accidental de datos	Detener operaciones que agraven el incidente	Identificar copia válida y restaurar en entorno aislado antes de sustituir datos
Migración defectuosa	Suspender despliegue o cambio	Recuperar esquema/datos desde copia previa y documentar corrección
Error de conexión a Neon	Verificar configuración y estado del proveedor	Corregir variables, redes o servicio; evitar cambiar datos sin diagnóstico
Pérdida de archivos locales	Recuperar repositorio y respaldos autorizados	Reinstalar dependencias y restaurar recursos necesarios
Imágenes faltantes	Verificar referencias almacenadas	Recuperar recursos desde el almacenamiento autorizado si existe copia
Acceso no autorizado	Restringir acceso y revocar credenciales comprometidas	Revisar registros, rotar secretos y restaurar solo datos confiables
La restauración de datos reales debe coordinarse con el responsable del proyecto y considerar la posible pérdida de cambios realizados desde la última copia.
12. Responsables propuestos
Rol	Responsabilidad
Equipo de desarrollo	Ejecutar respaldos, comprobar archivos y documentar resultados
Encargado de base de datos (designar)	Revisar integridad y coordinar migraciones/restauraciones
Encargado de despliegue (designar)	Verificar conexión entre Neon y Render tras los cambios
Equipo de pruebas	Validar funcionalidades después de restaurar o migrar
Instructor / evaluador	Revisar las evidencias de acuerdo con la lista de chequeo
Pendiente: asignar los nombres reales de los responsables y aprobar la frecuencia de respaldos.
13. Registro de ejecución de respaldos
Completar una fila por cada copia o prueba efectuada:
Fecha	Entorno	Tipo de copia	Archivo / ubicación protegida	Verificación	Responsable	Observaciones
Pendiente	Producción / pruebas	Completa	Por registrar	Pendiente	Por asignar	Primera ejecución documentada
14. Registro de restauración de prueba
Elemento	Resultado
Fecha de prueba	Pendiente
Nombre de base de prueba	Pendiente
Copia utilizada	Pendiente
Restauración sin errores	Sin verificar
Tablas y relaciones comprobadas	Sin verificar
Consulta desde aplicación / API	Sin verificar
Responsable	Por asignar
Evidencias	Por adjuntar
Resultado general	Pendiente de ejecución
15. Evidencias para la lista de chequeo del SENA
Guardar capturas o registros sin datos privados de:
1. Estructura de las tablas de PostgreSQL en Neon (ocultando credenciales).
2. Comando de respaldo finalizado con éxito y archivo creado.
3. Comprobación del respaldo con pg_restore --list.
4. Restauración ejecutada en una base de pruebas separada.
5. Consulta de las tablas y registros de prueba después de restaurar.
6. Conexión correcta de la API con la base restaurada (cuando se ejecute esta prueba).
7. Registro de fecha, responsable y observaciones.
Sugerencia de carpeta: docs/implantacion/evidencias-respaldo/. Subir únicamente capturas depuradas y registros sin contraseñas, URL privadas, tokens o datos personales.
16. Riesgos y medidas preventivas
Riesgo	Medida preventiva
Copia incompleta o corrupta	Validar archivo y restaurar periódicamente en pruebas
Copias en el mismo equipo de origen	Mantener una segunda copia en almacenamiento independiente
Exposición de datos personales	Acceso restringido, cifrado y no publicar archivos .dump
Diferencias entre esquema local y nube	Comparar tablas y aplicar migraciones controladas
Cambio accidental de base de producción	Identificar claramente los entornos antes de cada comando
Falta de seguimiento	Mantener un registro de copias, verificaciones e incidencias
17. Indicadores de seguimiento propuestos
- Tasa de respaldos exitosos: respaldos completados / respaldos programados × 100.
- Tasa de restauraciones exitosas: restauraciones válidas / restauraciones probadas × 100.
- Antigüedad de la última copia válida: horas o días desde el último respaldo comprobado.
- Número de incidencias de integridad: errores de datos detectados después de una migración.
No se asignan resultados numéricos porque aún no se dispone de una bitácora de ejecuciones verificable.
18. Conclusiones
RefugiPet cuenta con una arquitectura que utiliza PostgreSQL para sus datos, Neon como servicio de base de datos en la nube, Render para el backend y Vercel para el frontend. Disponer del código en GitHub contribuye a conservar el desarrollo, pero no reemplaza los respaldos de la base de datos ni de los recursos externos.

El plan propone una política de copias, procedimientos para generarlas y restaurarlas, y medidas preventivas para reducir errores durante futuras migraciones. Para cerrar este entregable con evidencia técnica se debe ejecutar al menos un respaldo y una restauración de prueba, documentar sus resultados y definir responsables reales.
19. Lista de verificación antes de entregar
- [x] Inventario general de componentes documentado.
- [x] Política de respaldos propuesta.
- [x] Procedimiento de respaldo de PostgreSQL descrito.
- [x] Procedimiento de restauración de prueba descrito.
- [x] Procedimiento de migración a Neon descrito.
- [x] Riesgos, responsables y evidencias definidos.
- [ ] Respaldo real ejecutado y registrado.
- [ ] Restauración de prueba ejecutada y comprobada.
- [ ] Capturas y registros agregados al repositorio, sin secretos.
- [ ] Responsables y frecuencia aprobados por el equipo.
Ruta recomendada en el repositorio: docs/implantacion/Plan_Copias_Seguridad_Migracion_RefugiPet.md.