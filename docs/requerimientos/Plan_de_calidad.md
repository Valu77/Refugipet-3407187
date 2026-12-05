PLAN DE ASEGURAMIENTO DE CALIDAD DEL SOFTWARE
Proyecto: RefugiPet — Plataforma web de adopción de mascotas
Programa: Tecnólogo en Análisis y Desarrollo de Software (ADSO)
Institución: Servicio Nacional de Aprendizaje (SENA)
Ficha: 3407187
Versión: 1.0
Fecha: Diciembre de 2026
Estado: Plan elaborado; ejecución y aprobación de pruebas finales pendientes de consolidar
Repositorio: Refugipet-3407187
1. Introducción
El presente Plan de Aseguramiento de Calidad del Software (PACS) define cómo evaluar, documentar y mejorar la calidad de RefugiPet. El proyecto integra un frontend construido con React y Vite, un backend en Python y FastAPI, una base de datos PostgreSQL y servicios externos para publicar la plataforma.

La calidad no se limita a que la página abra: también comprende la corrección de las funciones, el manejo de errores, la seguridad de las cuentas, la integridad de la información, la accesibilidad básica y la posibilidad de mantener el sistema. El plan establece las pruebas que deben ejecutarse, cómo registrar sus resultados y cuáles son las condiciones para declarar una versión lista para la sustentación.
Aclaración sobre el estado: este documento es un plan. Las pruebas indicadas como pendientes no deben presentarse como ejecutadas o aprobadas hasta contar con evidencias. El 85 % de avance técnico utilizado en el backlog es una estimación del desarrollo, no una tasa de éxito de pruebas.

2. Objetivos
2.1 Objetivo general
Establecer los procedimientos, responsables, criterios y evidencias necesarias para verificar que RefugiPet cumpla sus requisitos funcionales y no funcionales antes de su entrega y sustentación.
2.2 Objetivos específicos
- Definir el alcance de las pruebas por módulo y rol.
- Identificar riesgos que afecten la calidad de la aplicación.
- Organizar casos de prueba, datos, resultados y evidencias.
- Verificar autenticación, permisos y protección de información.
- Evaluar disponibilidad, rendimiento y compatibilidad con los entornos de uso.
- Registrar defectos, su corrección y las pruebas de regresión.
- Determinar criterios claros de aceptación y cierre de la versión.
3. Alcance del plan
Incluye: página pública, navegación, registro, inicio y cierre de sesión, catálogo y filtros de mascotas, solicitudes de adopción, panel de administración, gestión de refugios, formulario de contacto, recuperación de contraseña si está disponible, integración API–base de datos, comportamiento móvil y operación en la nube.

Fuera del alcance de una validación automática por este documento: certificaciones externas de seguridad, auditorías profesionales de penetración, garantías de disponibilidad del proveedor y módulos que no estén implementados en la versión revisada. Si una función aún es prototipo o demostración debe identificarse de esa forma.
4. Descripción del sistema y entornos
Componente	Tecnología / servicio	Función principal
Interfaz web	React, Vite, JavaScript y CSS	Navegación y formularios
API	FastAPI (Python)	Reglas de negocio y validación
Persistencia	PostgreSQL / SQLAlchemy	Usuarios, mascotas y solicitudes
Base de datos publicada	Neon	PostgreSQL en la nube
Aplicación frontend publicada	Vercel	Acceso desde navegador
Backend publicado	Render	Servicio de API
Imágenes	Cloudinary	Almacenamiento de fotografías
Control de versiones	Git y GitHub	Historial de código y documentación
Entorno local	VS Code; Docker cuando se utilice	Desarrollo y pruebas


Entorno publicado conocido: https://refugipet.vercel.app y https://refugipet-backend.onrender.com. Las rutas internas y variables de entorno deben verificarse contra la versión actual del repositorio; las credenciales y cadenas de conexión nunca se anexan a este documento.
5. Roles y responsabilidades
Rol	Responsabilidad	Evidencia esperada
Equipo de desarrollo	Implementar requisitos y corregir fallas	Commits, pull requests, capturas y registros
Responsable de pruebas (designado por el equipo)	Ejecutar casos, registrar resultados y defectos	Matriz de casos de prueba
Responsable de despliegue	Revisar configuración, publicación y recuperación	Registro de versión, comprobación de servicios
Revisor académico / instructor	Evaluar evidencias y criterios de entrega	Observaciones y acta de revisión


Nota: los responsables específicos y fechas deben asignarse por el equipo antes de ejecutar el plan. No se presume que el instructor ya haya aprobado resultados.
6. Características de calidad y criterios
Característica	Qué se revisará	Criterio propuesto
Adecuación funcional	Requisitos y acciones esperadas	Casos críticos aprobados
Fiabilidad	Errores de carga y consistencia	No perder datos ni duplicar operaciones
Seguridad	Identidad, roles, contraseñas, sesiones	Sin exposición de secretos o acceso indebido
Usabilidad	Claridad de navegación y mensajes	Tareas principales comprensibles
Compatibilidad	Navegadores y tamaños de pantalla	Sin fallas bloqueantes en los entornos probados
Rendimiento	Respuesta de páginas y API	Medir y comparar con RNF vigentes
Mantenibilidad	Código, dependencias, documentación	Compilación y procedimientos reproducibles
Recuperabilidad	Copia y restauración de datos	Restauración de prueba documentada


El objetivo de respuesta menor a 3 segundos mencionado en los RNF se toma como referencia a validar. Debe definirse qué página o endpoint se mide, cantidad de pruebas y condiciones de red; no se afirma que ya se cumpla.
7. Estrategia de aseguramiento
7.1 Revisión estática
Antes de ejecutar una versión se revisarán: rutas, componentes y variables de entorno; ausencia de claves en Git; validaciones de formularios; organización de commits; coherencia entre documentación y comportamiento real. Se usarán también las advertencias que emitan el compilador y las herramientas disponibles en el proyecto.
7.2 Pruebas funcionales
Se ejecutarán pruebas de caja negra por rol (visitante, adoptante, administrador y refugio autorizado), comprobando acciones válidas e inválidas, mensajes de respuesta y persistencia de datos.
7.3 Pruebas de integración
Se verificarán las solicitudes entre React y FastAPI, el guardado en PostgreSQL/Neon, los permisos del backend y las operaciones de imágenes mediante Cloudinary. También se probará el comportamiento cuando alguno de los servicios no responda.
7.4 Pruebas de regresión
Cada corrección relevante debe volver a probar el caso afectado y los flujos relacionados: por ejemplo, un cambio en login debe comprobar también el registro, los permisos por rol y el cierre de sesión.
7.5 Pruebas de aceptación
El equipo deberá mostrar al instructor los flujos completos con evidencias y explicar los pendientes o limitaciones de la versión entregada.
8. Matriz propuesta de casos de prueba
Los IDs son propuestos para este plan y deben relacionarse con las historias y códigos RF/RNF oficiales de la matriz de trazabilidad. “Pendiente” significa que falta registrar una ejecución formal; una prueba informal conocida no reemplaza su evidencia.
Caso	Módulo	Escenario resumido	Resultado esperado	Estado documental
CP-01	Registro	Crear usuario con datos válidos	Cuenta registrada	Prueba informal reportada; formal pendiente
CP-02	Registro	Repetir correo existente	Rechazo claro sin duplicación	Pendiente
CP-03	Registro	Contraseñas distintas o datos inválidos	Mensajes de validación	Pendiente
CP-04	Login	Ingresar credenciales válidas	Acceso según rol	Prueba informal reportada; formal pendiente
CP-05	Login	Credenciales incorrectas	Acceso rechazado	Pendiente
CP-06	Sesión	Cerrar sesión e intentar volver a ruta protegida	Requiere autenticación	Pendiente
CP-07	Catálogo	Consultar mascotas publicadas	Lista y estados coherentes	Prueba informal reportada; formal pendiente
CP-08	Catálogo	Filtrar por nombre, especie, tamaño y edad	Solo resultados coincidentes	Pendiente
CP-09	Administración	Crear mascota con fotografía	Aparece en administrador y catálogo	Prueba informal reportada; formal pendiente
CP-10	Administración	Editar y eliminar mascota	Cambios persistentes y confirmación	Pendiente
CP-11	Autorización	Usuario común intenta acción de administrador	Solicitud rechazada por API	Pendiente
CP-12	Adopciones	Enviar solicitud válida	Registro con estado inicial esperado	Pendiente
CP-13	Adopciones	Intentar solicitar mascota no disponible	Operación bloqueada y aviso	Pendiente
CP-14	Adopciones	Administrador aprueba o rechaza	Estado actualizado y visible donde corresponda	Pendiente
CP-15	Refugios	Registrar refugio	Estado inicial registrado correctamente	Pendiente
CP-16	Refugios	Aprobar refugio y acceder al panel	Permisos del rol aplicados	Pendiente
CP-17	Contacto	Enviar mensaje válido y repetir clic	Una sola solicitud y confirmación	Pendiente
CP-18	Recuperación	Solicitar restablecimiento de contraseña	Flujo de recuperación válido, si habilitado	Pendiente
CP-19	Diseño adaptable	Navegar desde celular y escritorio	Sin desbordes ni controles inaccesibles	Pendiente
CP-20	Servicios	Simular respuesta de error de la API	Mensaje claro; interfaz recuperable	Pendiente
CP-21	Seguridad	Consultar datos ajenos sin autorización	Respuesta denegada	Pendiente
CP-22	Respaldo	Restaurar copia en base de prueba aislada	Datos y relaciones consistentes	Pendiente


Advertencia: los casos CP-18, CP-15 y CP-16 deben ajustarse al alcance realmente implementado. No se debe aprobar una función por el solo hecho de que exista su interfaz.
9. Procedimiento de ejecución de pruebas
1. Preparación: identificar versión de Git (commit), entorno, navegador, rol, datos de prueba y servicios disponibles.
2. Revisión inicial: comprobar que las variables de entorno necesarias están configuradas sin revelar secretos.
3. Ejecución: seguir el procedimiento del caso, anotar resultado esperado y resultado obtenido.
4. Evidencia: tomar captura de pantalla o adjuntar salida de consola/log sin contraseñas, tokens ni datos personales.
5. Clasificación: marcar Aprobado, Fallido, Bloqueado o No ejecutado.
6. Defecto: si falla, crear registro de incidencia con ID, pasos de reproducción y severidad.
7. Corrección: asociar cambio de código o ajuste de configuración al defecto.
8. Reprueba y regresión: ejecutar otra vez el caso y sus dependencias.
9. Cierre: actualizar matriz, trazabilidad y conclusiones con fecha y responsable.
9.1 Plantilla de evidencia por caso
Campo	Valor por completar
ID de caso	CP-__
Historia / requisito asociado	HU-__ / RF-__ / RNF-__
Fecha y responsable	Pendiente
Versión / commit	Pendiente
Ambiente y navegador	Pendiente
Datos de prueba	Ficticios / controlados
Pasos ejecutados	Pendiente
Resultado esperado	Pendiente
Resultado obtenido	Pendiente
Estado	No ejecutado
Evidencia (ruta o enlace)	Pendiente
Defecto asociado	Ninguno / BUG-__


10. Gestión de incidencias y defectos
Se registrarán fallas detectadas durante desarrollo o pruebas con identificadores consecutivos, por ejemplo BUG-001.
Severidad	Descripción	Tratamiento recomendado
Crítica	Exposición de credenciales, pérdida de datos o acceso indebido	Bloquea liberación; corregir y reprobar
Alta	No funciona un proceso principal de registro, login, adopción o administración	Corregir antes de la entrega funcional
Media	Funcionalidad secundaria incorrecta, existe alternativa segura	Planificar corrección y documentar
Baja	Detalle visual o redacción sin afectar el flujo	Registrar y priorizar


Ciclo de vida: Nuevo → En análisis → En corrección → Listo para prueba → Cerrado; si persiste el error, se reabre. No debe marcarse “resuelto” sin comprobar la corrección.

Campos mínimos: ID, título, entorno, severidad, pasos de reproducción, resultado esperado, resultado observado, captura o log, responsable, fecha, commit de corrección y resultado de reprueba.
11. Seguridad y protección de información
Se revisarán, en un entorno de pruebas autorizado, los siguientes controles:
- Las contraseñas se almacenan mediante un algoritmo de hash; nunca aparecen en respuestas ni en pantalla administrativa.
- Las rutas protegidas y operaciones de administración se validan en el backend, no solamente ocultando botones.
- Los usuarios sin permisos no pueden modificar mascotas, refugios ni solicitudes de terceros.
- Las sesiones y el cierre de sesión no dejan accesos indebidos a rutas protegidas.
- El registro rechaza entradas inválidas, correos repetidos y formularios incompletos.
- Los mensajes de error no revelan secretos, consultas SQL, tokens ni datos internos.
- Las variables de entorno sensibles no se guardan en commits ni capturas.
- Los datos utilizados en evidencia académica son ficticios o están debidamente anonimizados.
Criterio: cualquier falla crítica de seguridad bloquea la aceptación de la versión hasta su corrección y comprobación.
12. Compatibilidad, usabilidad y accesibilidad básica
Se propone ejecutar flujos principales en Chrome y Edge de escritorio y en al menos un navegador móvil. Las pruebas deben indicar las versiones efectivamente utilizadas.

Verificar: visibilidad de la navegación, botones alcanzables, formularios legibles, mensajes de error cerca del campo, tamaños de imágenes, contraste suficiente, texto alternativo en fotografías relevantes, foco de teclado en elementos interactivos y funcionamiento sin desplazamiento horizontal innecesario.
13. Rendimiento y disponibilidad
Las mediciones deben registrarse con hora, URL, navegador, condiciones de red y cantidad de repeticiones. Se recomienda medir tiempos de carga de la página principal, catálogo, registro y una consulta representativa del backend.
Indicador	Método propuesto	Evidencia
Tiempo de carga	Herramientas del navegador; al menos 5 mediciones por escenario	Captura o tabla de tiempos
Respuesta de API	Solicitudes controladas y registro de latencia	Resultados de peticiones
Errores HTTP	Revisar respuestas 4xx/5xx inesperadas	Bitácora de ejecución
Disponibilidad durante revisión	Accesos repetidos en sesiones de prueba	Fechas y resultados
Recuperación de interrupciones	Repetir flujo después de error temporal	Evidencia de recuperación


Los entornos gratuitos pueden presentar pausas de inicio o límites del servicio. Si afectan una prueba, registrarlo como condición del entorno y repetir la medición sin ocultar el primer resultado.
14. Integridad de datos y respaldos
Se verificará que las operaciones se reflejen correctamente en PostgreSQL y que las relaciones entre usuarios, mascotas, adopciones y refugios permanezcan consistentes. Las pruebas que impliquen eliminación se ejecutarán con registros de prueba, no con datos reales.

La restauración de respaldos deberá hacerse en una base de prueba separada. No realizar importaciones destructivas directamente sobre Neon de producción. El procedimiento completo se documenta en docs/implantacion/Plan_Copias_Seguridad_Migracion_RefugiPet.md si se utiliza la estructura documental propuesta.
15. Herramientas y evidencias
Herramienta o documento	Uso previsto
Navegador y DevTools	Consola, peticiones, tiempos y diseño adaptable
VS Code y terminal	Ejecución local y revisión de errores
npm run build	Comprobar compilación del frontend
FastAPI / documentación OpenAPI	Revisar y probar endpoints autorizados
GitHub	Registrar versión, commits y cambios
Matriz de casos de prueba	Pasos, estados y evidencias
Matriz de trazabilidad (RTM)	Relación entre RF/RNF, HU y CP
Registro de bugs	Severidad, corrección y reprueba
Neon / PostgreSQL	Comprobar persistencia con acceso autorizado


Organización sugerida de evidencias:
docs/
  calidad/
    Plan_Aseguramiento_Calidad_RefugiPet.md
    evidencias/
      registro/
      login/
      mascotas/
      adopciones/
      refugios/
      administracion/
      seguridad/
      rendimiento/
    registro_defectos.md
    informe_final_pruebas.md
No es obligatorio crear carpetas vacías en GitHub. Los archivos de evidencia deben incorporarse a medida que se obtengan y respetar la privacidad de los datos.
16. Indicadores de calidad y fórmulas
Indicador	Cálculo	Interpretación
Ejecución de pruebas (%)	(Ejecutadas / Planificadas) × 100	Cobertura operativa del plan
Aprobación (%)	(Aprobadas / Ejecutadas) × 100	Éxito de los casos ejecutados
Defectos cerrados (%)	(Cerrados y reprobados satisfactoriamente / Reportados) × 100	Avance de corrección
Cobertura de requisitos (%)	(Requisitos con al menos una prueba / Requisitos aplicables) × 100	Cobertura de la trazabilidad
Regresión satisfactoria (%)	(Regresiones aprobadas / Regresiones ejecutadas) × 100	Estabilidad después de cambios


Ejemplo únicamente ilustrativo (no es resultado de RefugiPet): si se ejecutan 18 casos de 22 previstos, la ejecución sería 81,8 %. No registrar porcentajes reales hasta completar la matriz de ejecución.
17. Criterios de entrada y salida
17.1 Para iniciar pruebas
- Ambiente disponible y versión identificada.
- Funciones correspondientes implementadas o marcadas explícitamente como no disponibles.
- Acceso a cuentas de prueba con roles definidos.
- Datos de prueba preparados.
- Casos y criterios de aceptación escritos.
17.2 Para recomendar la entrega
- Todos los casos críticos del alcance entregado ejecutados y aprobados.
- Ningún defecto crítico o alto abierto que impida los flujos principales o comprometa datos.
- Defectos de severidad media y baja documentados con responsable y acción posterior.
- Matrices de casos y de trazabilidad actualizadas.
- Evidencia de compilación y de funcionamiento del despliegue.
- Restricciones y módulos no terminados declarados al evaluador.
- Copia de seguridad y recuperación revisadas conforme al plan correspondiente.
Decisión: “Aprobado”, “Aprobado con observaciones” o “No aprobado”, consignada en acta por el equipo responsable y, cuando corresponda, validada por el instructor.
18. Cronograma propuesto para el cierre
Fase	Actividad	Entregable
1	Actualizar requisitos, historias y casos	Matrices revisadas
2	Preparar entorno y datos de prueba	Bitácora de configuración
3	Ejecutar pruebas funcionales por rol	Casos con evidencia
4	Ejecutar pruebas de seguridad e integración	Registro de hallazgos
5	Corregir fallas y repetir casos	Commits y repruebas
6	Evaluar RNF y respaldos	Mediciones y restauración de prueba
7	Consolidar resultados y sustentación	Informe final de pruebas


Las fechas exactas y responsables se completarán en el cronograma del proyecto; esta tabla no representa actividades ya terminadas.
19. Estado conocido y aspectos por verificar
19.1 Avances reportados durante el desarrollo
- Se ha podido registrar e iniciar sesión con cuentas de prueba.
- Se ha ingresado al panel de administración.
- Se ha registrado una mascota desde administración y observado su aparición en el catálogo de un usuario.
- La interfaz y la API se han publicado mediante Vercel y Render, con base de datos PostgreSQL en Neon.
- Se realizaron correcciones de conexión, autenticación y esquema de datos durante el despliegue.
Estos puntos son observaciones informales comunicadas durante el trabajo; para la entrega del SENA es necesario trasladarlos a casos de prueba con fecha, responsable, capturas y versión.
19.2 Verificaciones prioritarias pendientes
- Flujo completo de solicitudes de adopción, con revisión y resultado.
- Registro y aprobación de refugios, permisos y acceso a su panel.
- Recuperación de contraseña de principio a fin, si se incluye en la versión.
- Cierre de sesión y autorización real del backend.
- Formulario de contacto, persistencia y gestión de mensajes en la versión actual.
- Compatibilidad móvil, indicadores de rendimiento y restauración de un respaldo.
20. Riesgos de calidad y acciones preventivas
Riesgo	Posible consecuencia	Acción preventiva
Diferencia entre base local y Neon	Errores en consultas y formularios	Revisar esquema y migraciones antes de publicar
Cambio en API sin actualizar frontend	Funciones que dejan de responder	Pruebas de integración y regresión
Falta de validación de permisos	Acceso indebido	Probar endpoints con roles diferentes
Fallo de proveedor externo	Interrupción parcial de la aplicación	Mensajes de error y planes de contingencia
Imágenes no disponibles	Catálogo incompleto	Validar URLs y carga de imágenes
Falta de evidencia	Imposibilidad de demostrar cumplimiento	Registrar resultados al ejecutar cada caso
Datos personales en capturas	Exposición de información	Usar cuentas ficticias y ocultar secretos


21. Conclusiones
El aseguramiento de calidad de RefugiPet debe acompañar la etapa final de desarrollo y no limitarse a corregir errores visibles. Las pruebas funcionales, de integración, seguridad, rendimiento y recuperación permiten comprobar que las diferentes partes de la plataforma cumplen lo esperado.

RefugiPet cuenta con componentes publicados y funcionalidades relevantes reportadas como operativas. No obstante, todavía es necesario consolidar pruebas reproducibles y evidencias para determinar el nivel real de cumplimiento de requisitos y aprobar una versión final.

La aplicación de este plan facilitará la entrega académica, la identificación de riesgos y el mantenimiento posterior del proyecto.
22. Anexos recomendados
1. Matriz de casos de prueba de RefugiPet (archivo Excel existente, actualizado).
2. Matriz de trazabilidad de requisitos (RTM, versión vigente).
3. Lista de requisitos funcionales y no funcionales.
4. Registro de defectos con capturas, fechas y repruebas.
5. Evidencias del frontend, backend y servicios desplegados.
6. Plan de copias de seguridad y migración.
7. Informe final de pruebas y defectos, que se elabora después de ejecutar y consolidar las pruebas.
Documento: Plan de Aseguramiento de Calidad del Software
Proyecto: RefugiPet
Versión: 1.0
Estado: Elaborado para revisión y ejecución de pruebas