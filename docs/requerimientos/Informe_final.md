REFUGIPET

Informe final de desarrollo de software

Plataforma web para la adopción responsable de mascotas

Servicio Nacional de Aprendizaje – SENA

Tecnología en Análisis y Desarrollo de Software

Ficha 3407187

Integrantes:

Dana Gabriela Gonzalez Jimenez

Danna Michelle Campos Samacá

Jose Alejandro Velasco Saavedra

Melanye Yulith Contreras Martinez

Valentina Cañón Gallego

Instructor: Miriam Malpica

Versión 1.0 4 de diciembre de 2026

Bogotá D. C., Colombia

Contenido

01 Introducción

02 Planteamiento del problema

03 Justificación

04 Objetivos

05 Alcance del proyecto

06 Metodología de desarrollo

07 Tecnologías utilizadas

08 Arquitectura del sistema

09 Módulos del sistema

10 Requerimientos del software

11 Diseño y desarrollo del software

12 Aseguramiento de la calidad

13 Gestión de riesgos

14 Implantación del sistema

15 Entregables del proyecto

16 Resultados obtenidos

17 Lecciones aprendidas

18 Recomendaciones y mejoras futuras

19 Conclusiones

20 Referencias bibliográficas

21 Anexos

22 Aprobación y cierre del proyecto
1. Introducción
RefugiPet es una plataforma web orientada a facilitar los procesos de adopción de mascotas, conectando a los adoptantes con un refugio de animales. Busca centralizar la información de las mascotas disponibles, mejorar la gestión de solicitudes y facilitar la comunicación. Durante el proyecto se aplicaron conocimientos de análisis de requisitos, diseño, programación, bases de datos, metodologías ágiles, pruebas y documentación técnica.
2. Planteamiento del problema
Algunos refugios gestionan las adopciones mediante redes sociales, mensajes personales y registros manuales. Esto puede ocasionar pérdida de información, demoras en las respuestas y dificultades de seguimiento. RefugiPet propone centralizar estas actividades en una plataforma web.
3. Justificación
El proyecto contribuye a la transformación digital de los procesos de adopción animal, facilita el acceso a la información y promueve la adopción responsable. Asimismo, permite aplicar las competencias adquiridas durante la formación profesional.
4. Objetivos
4.1. Objetivo general
Desarrollar una plataforma web que facilite la adopción responsable de mascotas mediante la centralización de información, la gestión de solicitudes y la interacción entre usuarios y el refugio.
4.2. Objetivos específicos
- Identificar los requerimientos funcionales y no funcionales.
- Diseñar una interfaz intuitiva y accesible.
- Implementar autenticación y control de acceso.
- Desarrollar módulos de mascotas y solicitudes de adopción.
- Implementar una base de datos para administrar la información.
- Evaluar la calidad mediante pruebas funcionales y no funcionales.
- Elaborar documentación técnica y de usuario.
- Establecer un proceso de implantación y mantenimiento.
5. Alcance del proyecto
El alcance inicial contempla un solo refugio. La siguiente tabla describe el alcance previsto, no la certificación de implementación.
Funcionalidad	Incluida
Registro e inicio de sesión	Sí
Consulta, búsqueda y filtros de mascotas	Sí
Detalle de mascotas	Sí
Solicitudes y seguimiento de adopción	Sí
Gestión de mascotas y solicitudes	Sí
Programación de citas	Sí
Administración de usuarios	Sí
Actualización de perfil	Sí


6. Metodología de desarrollo
Se adoptó Scrum como marco de trabajo para organizar actividades, priorizar requerimientos y realizar entregas incrementales.
6.1. Roles del equipo
Rol	Responsabilidad
Product Owner	Definición y priorización de requerimientos.
Scrum Master	Coordinación y seguimiento del equipo.
Líder técnico	Supervisión de decisiones técnicas.
Desarrollador	Implementación e integración de componentes.
Responsable QA	Verificación de calidad y seguimiento de pruebas.
Equipo de documentación	Elaboración y actualización de entregables.


6.2. Fases
- Análisis de requerimientos e historias de usuario.
- Diseño de interfaces, arquitectura y base de datos.
- Desarrollo e integración de componentes.
- Pruebas, análisis de calidad y gestión de defectos.
- Preparación de la implantación.
- Cierre documental y mantenimiento.
7. Tecnologías utilizadas
Tecnología	Aplicación
React, Vite, JavaScript	Interfaces y entorno frontend.
HTML y CSS	Estructura y presentación visual.
Python y FastAPI	Backend y servicios API REST.
SQLModel	Modelado y acceso a datos.
PostgreSQL	Motor de base de datos definido.
Uvicorn	Servidor de aplicaciones backend.
Git y GitHub	Control de versiones y repositorio.
Visual Studio Code	Entorno de desarrollo.
Flake8	Análisis estático.
Radon	Evaluación de complejidad y mantenibilidad.


8. Arquitectura del sistema
La arquitectura cliente-servidor separa la interfaz, la lógica de negocio y la persistencia de datos.
Capa	Componente
Presentación	Navegador, React y Vite.
Comunicación	Solicitudes HTTP e intercambio JSON.
Lógica de negocio	Python, FastAPI y SQLModel.
Persistencia	PostgreSQL (motor definido).


Flujo general: usuario → frontend → API REST → base de datos. La respuesta retorna por las mismas capas.
9. Módulos del sistema
Módulo	Descripción
Autenticación	Registro, inicio de sesión y control de acceso.
Usuarios	Información personal y perfiles.
Mascotas	Registro, consulta, búsqueda y actualización.
Adopciones	Envío, consulta y gestión de solicitudes.
Refugio	Administración de mascotas y adopciones.
Citas	Programación de encuentros (alcance previsto).
Administración	Supervisión y gestión de la plataforma.
Contacto	Recepción de consultas.


10. Requerimientos del software
10.1. Historias de usuario
Código	Historia de usuario
HU-001	Registro de usuario
HU-002	Inicio de sesión
HU-003	Consulta de mascotas
HU-004	Búsqueda de mascotas
HU-005	Solicitud de adopción
HU-006	Registro de mascotas
HU-007	Gestión de solicitudes
HU-008	Administración de la plataforma
HU-009	Detalle de mascota
HU-010	Seguimiento de solicitudes
HU-011	Programación de citas
HU-012	Actualización de mascotas
HU-013	Actualización del perfil


10.2. Requerimientos no funcionales
Código / atributo	Descripción
RNF-001 Seguridad	Protección de credenciales e información.
RNF-002 Disponibilidad	Acceso continuo como objetivo.
RNF-003 Rendimiento	Respuesta inferior a tres segundos como objetivo.
RNF-004 Usabilidad	Interfaz clara e intuitiva.
RNF-005 Compatibilidad	Principales navegadores.
RNF-006 Escalabilidad	Incorporación de nuevas funcionalidades.
RNF-007 Mantenibilidad	Código organizado y documentado.
RNF-008 Persistencia	Almacenamiento en PostgreSQL.
RNF-009 Respaldo	Copias de seguridad periódicas.


11. Diseño y desarrollo del software
El desarrollo se organizó mediante una estructura modular. El frontend utiliza componentes de interfaz y el backend comprende rutas, modelos, esquemas, configuraciones y mecanismos de seguridad. Git y GitHub permiten conservar el historial de cambios y facilitar el trabajo colaborativo.

Repositorio: https://github.com/Valu77/Refugipet-3407187
12. Aseguramiento de la calidad
El aseguramiento de calidad contempla revisión de requisitos, evaluación de historias de usuario, diseño de casos de prueba, análisis de código y gestión de incidencias.
12.1. Estado de las pruebas
Prueba	Objetivo	Evidencia
Funcionales	Verificar funcionalidades	Ejecutado
Seguridad	Autenticación y permisos	Ejecutado
Rendimiento	Tiempos de respuesta	Ejecutado
Usabilidad	Facilidad de navegación	Ejecutado
Compatibilidad	Navegadores	Ejecutado
Análisis estático	Buenas prácticas	Ejecutado
Complejidad	Mantenibilidad	Ejecutado
Integración	Comunicación entre capas	Ejecutado


12.2. Resultados conocidos
Flake8: la última ejecución conocida registró dos incidencias E501 relacionadas con longitud de líneas. Radon: calificación general A de mantenibilidad, con algunas funciones de complejidad superior que conviene revisar. Estos resultados corresponden a ejecuciones previas, no a una validación de la versión final.
13. Gestión de riesgos
Riesgo	Impacto	Prevención
Pérdida de información	Alto	Copias de seguridad
Acceso no autorizado	Alto	Autenticación y permisos
Fallas de conexión	Alto	Validar servicios y configuración
Errores de código	Medio	Pruebas y revisiones
Retrasos	Medio	Seguimiento del backlog
Documentación desactualizada	Medio	Actualizar repositorio
Fallas de implantación	Alto	Plan de reversión


14. Implantación del sistema
Actividad	Descripción
Preparación	Configurar herramientas y dependencias.
Base de datos	Crear y validar conexión.
Backend	Configurar servicios y variables de entorno.
Frontend	Integrar servicios del backend.
Validación	Ejecutar pruebas de aceptación.
Capacitación	Orientar mediante manual de usuario.
Liberación	Autorizar la versión tras verificar evidencias.
Soporte	Atender incidencias posteriores.
Reversión	Restaurar una versión estable ante fallas.


15. Entregables del proyecto
N.º	Entregable previsto para el cierre
1	Requerimientos funcionales
2	Requerimientos no funcionales
3	Historias de usuario
4	Product Backlog
5	Diagramas UML
6	Modelo de base de datos
7	Código fuente
8	Manual técnico
9	Manual de usuario
10	Matriz de trazabilidad
11	Matriz de casos de prueba
12	Reporte de incidencias y defectos
13	Bitácora SQA
14	Dossier de calidad
15	Plan de implantación
16	Acta de liberación
17	Informe final
18	Presentación final
19	Evidencias de pruebas
20	README del repositorio


16. Resultados obtenidos
- Definición de requerimientos y alcance.
- Diseño de arquitectura modular cliente-servidor.
- Desarrollo de componentes frontend y backend.
- Desarrollo de servicios de mascotas y adopciones.
- Organización del código mediante control de versiones.
- Aplicación de herramientas de evaluación de código.
- Elaboración de documentación técnica y funcional.
- Fortalecimiento de competencias técnicas y colaborativas.
17. Lecciones aprendidas
El proyecto permitió reconocer la importancia de la planificación, la comunicación, la documentación y las pruebas tempranas. También fortaleció conocimientos en integración, bases de datos, control de versiones y resolución de errores. La actualización periódica del repositorio facilita el cierre y mantenimiento.
18. Recomendaciones y mejoras futuras
- Incorporar notificaciones automáticas de solicitudes.
- Mejorar la accesibilidad de interfaces.
- Automatizar pruebas y respaldos.
- Fortalecer la seguridad y optimizar consultas.
- Incorporar estadísticas de adopción.
- Evaluar una aplicación móvil.
- Mantener actualizada la documentación.
Estas propuestas corresponden a mejoras futuras, no a obligaciones de la versión inicial.
19. Conclusiones
RefugiPet representa una propuesta tecnológica orientada a mejorar los procesos de adopción responsable. La arquitectura cliente-servidor y las tecnologías seleccionadas permiten organizar el software y proyectar su crecimiento. Scrum favoreció la distribución de responsabilidades y el seguimiento de actividades. El análisis de calidad permitió identificar oportunidades de mejora. El proyecto integra competencias del programa ADSO con un propósito social; su cierre operativo queda sujeto a la comprobación de las evidencias pendientes.
20. Referencias bibliográficas
Fuente	Enlace
React	https://react.dev/
FastAPI	https://fastapi.tiangolo.com/
Python	https://docs.python.org/
PostgreSQL	https://www.postgresql.org/docs/
SQLModel	https://sqlmodel.tiangolo.com/
Guía Scrum	https://scrumguides.org/
GitHub	https://docs.github.com/


21. Anexos
Anexo	Evidencia por adjuntar
A	Página principal
B	Registro e inicio de sesión
C	Catálogo de mascotas
D	Detalle de mascota
E	Solicitud de adopción
F	Panel del refugio
G	Diagrama de base de datos
H	API en Swagger
I	Resultado Flake8
J	Resultado Radon
K	Casos de prueba
L	Repositorio GitHub
M	Implantación
N	Acta de liberación


22. Aprobación y cierre del proyecto
La aprobación debe realizarse por los responsables después de verificar el cumplimiento de los criterios de aceptación y las evidencias de cierre.
Responsable	Nombre	Firma
Product Owner	________________	____________
Scrum Master	________________	____________
Líder técnico	________________	____________
Responsable QA	________________	____________
Instructor líder	________________	____________