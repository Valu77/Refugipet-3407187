Informe Final de Pruebas y Defectos — RefugiPet
Programa: Análisis y Desarrollo de Software (ADSO)
Ficha: 3407187
Institución: SENA
Versión: 1.0
Fecha: 4 de diciembre de 2026
1. Objetivo y alcance
Presentar el resultado del seguimiento funcional y técnico de RefugiPet, plataforma web para la adopción de mascotas, identificando los avances de calidad, las incidencias atendidas y el estado de las pruebas de cierre. El alcance comprende la interfaz web, la API, la base de datos, la autenticación y los módulos de administración, adopciones y refugios.
2. Entorno técnico
Frontend: React y Vite. Backend: FastAPI, Python y SQLAlchemy. Persistencia: PostgreSQL, con configuración mediante Docker. Autenticación: JWT y almacenamiento de contraseñas mediante hash. Control de versiones: Git y GitHub (Valu77/Refugipet-3407187). La revisión se basa en el historial de desarrollo y los resultados registrados en la matriz de trazabilidad.
3. Resultados de la matriz de pruebas
La matriz registra 63 casos asociados a 13 historias de usuario. Se presenta la distribución consignada en dicha matriz, sin equiparar el estado registrado con una nueva ejecución de pruebas.
Estado registrado	Cantidad	Porcentaje
Aprobado	51	80,95 %
Pendiente	12	19,05 %
Fallido	0	0 %
Total	63	100 %


Indicadores: aprobación sobre el total: 51/63; ejecución registrada: 51/63. El cero de fallidos corresponde al registro de la matriz, no a la ausencia de incidencias de desarrollo.
4. Seguimiento funcional
El siguiente registro resume las comprobaciones reportadas durante el desarrollo y el estado de los módulos.
Módulo	Resultado del seguimiento	Estado
Administración y catálogo	Una mascota agregada desde administración apareció en la vista de adopción del usuario.	Comprobado
Backend	Inicio de la API local después de instalar dependencias y configurar el entorno.	Comprobado
Registro e inicio de sesión	Implementación de autenticación, correo único y hash de contraseña.	Implementado
Adopciones	Modelos y rutas para solicitudes y cambio de estado.	Implementado
Refugios	Registro, modelo de datos y flujo de aprobación en desarrollo.	En revisión
Interfaz adaptable	Se identificaron ajustes en barra superior y búsqueda.	En revisión


5. Registro de incidencias técnicas
Las incidencias de desarrollo se gestionan por separado de los casos fallidos registrados en la matriz. Se describen los problemas y las acciones aplicadas durante el trabajo del proyecto.
ID	Incidencia	Acción aplicada	Estado
INC-01	Falta de psycopg	Instalación de la dependencia de PostgreSQL.	Resuelta
INC-02	Falta de python-multipart	Instalación del soporte de formularios.	Resuelta
INC-03	Dependencias de validación y hash	Instalación de email_validator y argon2.	Atendida
INC-04	Error de sintaxis en adopciones.py	Corrección de paréntesis.	Resuelta
INC-05	Configuración local ausente	Configuración del archivo .env para iniciar la API.	Resuelta
INC-06	Archivo .env incluido en Git	Retiro del índice y exclusión mediante .gitignore.	Atendida
INC-07	Restauración de PostgreSQL	Cambio a importación SQL y migración manual.	Atendida
INC-08	Ajuste visual de navegación	Identificación de cambios responsive.	En revisión


6. Requisitos no funcionales
Seguridad: se incorporaron autenticación JWT, hash de contraseñas, correo único y dependencias de autorización. Portabilidad: se utilizó Docker para PostgreSQL y se recuperó la ejecución local del backend en otro equipo. Usabilidad: se identificaron ajustes de navegación y adaptación a pantallas pequeñas. Rendimiento y disponibilidad: no se dispone de mediciones cuantitativas de carga o disponibilidad continua en el registro consultado.
7. Estado de cierre
La integración básica entre administración y catálogo de mascotas fue comprobada durante el desarrollo. El backend también logró iniciarse tras resolver problemas de dependencias y configuración. La matriz conserva 12 casos pendientes; no se cuenta con su desglose individual en el resumen disponible. Los escenarios de permisos por rol, flujo completo de adopción y aprobación de refugios se mantienen como ámbitos de revisión de cierre.
8. Conclusiones
RefugiPet presenta avances funcionales en la gestión y publicación de mascotas, junto con una arquitectura que integra frontend, API y base de datos. El registro de pruebas muestra un 80,95 % de casos aprobados y un 19,05 % pendiente. Las incidencias técnicas atendidas permitieron recuperar la ejecución del sistema y mejorar su configuración. El estado de calidad corresponde a un cierre documental con validación funcional parcial, sin atribuir al sistema una certificación de producción.
Fuentes de seguimiento
Matriz de trazabilidad de RefugiPet (resumen histórico), historial de desarrollo, reportes de ejecución local y prueba funcional de publicación de mascotas.