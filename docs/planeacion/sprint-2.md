Sprint 2 - Panel administrativo y gestión de usuarios
Proyecto: RefugiPet
Duración de referencia: 2 semanas
Fechas reales: Por confirmar con el equipo
Estado: Funcionalidades principales comprobadas; trazabilidad histórica por confirmar.
Objetivo
Desarrollar un panel para administrar mascotas, consultar usuarios y supervisar información principal de la plataforma.
Historias de usuario relacionadas
- Como administrador, quiero ingresar a un panel protegido para gestionar RefugiPet.
- Como administrador, quiero consultar los usuarios registrados.
- Como administrador, quiero crear, editar y gestionar mascotas.
- Como administrador, quiero consultar estadísticas generales del sistema.
Asignar los códigos HU que correspondan según el backlog original.

Tareas
- [x] Crear la interfaz del panel administrativo en React.
- [x] Implementar control de acceso por rol de administrador.
- [x] Integrar la consulta de usuarios desde la API.
- [x] Implementar la gestión de mascotas.
- [x] Conectar el panel con el backend publicado.
- [x] Corregir diferencias de estructura de la tabla contactos que afectaban el panel.
- [ ] Verificar y documentar todas las estadísticas y apartados del panel.
Criterios de aceptación
- Una cuenta con rol admin puede iniciar sesión y acceder a su panel.
- Un usuario sin ese rol no debe poder ejecutar operaciones administrativas en el backend.
- Una mascota publicada por administración aparece en el catálogo público.
- El panel muestra mensajes claros ante errores del servidor.
Evidencias sugeridas
- Capturas del inicio de sesión de administrador.
- Capturas del panel y del módulo de mascotas.
- Prueba de una solicitud sin autorización a un endpoint protegido.
- Captura o reporte de la corrección de errores del panel.
Resultado y observaciones
Se ha confirmado el acceso al panel y la publicación de mascotas. La revisión completa de estadísticas, permisos y demás módulos debe quedar respaldada con pruebas. El momento exacto de desarrollo de estas funciones se debe verificar en Git.