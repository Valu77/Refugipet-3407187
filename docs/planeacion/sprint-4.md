Sprint 4 - Registro y gestión de refugios
Proyecto: RefugiPet
Duración de referencia: 2 semanas
Fechas reales: Por confirmar con el equipo
Estado: En verificación.
Objetivo
Incorporar el registro de organizaciones de refugio y un proceso de aprobación antes de concederles permisos de gestión.
Historias de usuario relacionadas
- Como representante de un refugio, quiero solicitar el registro de mi organización.
- Como administrador, quiero aprobar o rechazar refugios.
- Como refugio aprobado, quiero gestionar mis mascotas desde un panel propio.
- Como administrador, quiero restringir el acceso de refugios pendientes, rechazados o suspendidos.
Asignar códigos HU únicamente cuando se comprueben en el backlog original.

Tareas
- [x] Crear los modelos Refugio y su relación con Usuario.
- [x] Implementar formulario de registro de refugios en React.
- [x] Definir rutas y validaciones para registro y aprobación de refugios.
- [x] Incorporar validaciones de estado en autenticación.
- [ ] Probar la solicitud completa de registro desde la web publicada.
- [ ] Verificar aprobación y rechazo desde el panel de administrador.
- [ ] Probar que un refugio aprobado ingresa a su panel.
- [ ] Verificar la publicación y administración de mascotas propias.
Criterios de aceptación
- El sistema registra refugios con estado inicial pendiente.
- Solo un administrador autorizado puede cambiar el estado de aprobación.
- Los refugios no aprobados no pueden acceder a funciones protegidas.
- Los refugios aprobados solo pueden administrar las mascotas permitidas.
Evidencias sugeridas
- Formulario de registro de refugio.
- Registro pendiente en el panel de administración.
- Aprobación o rechazo y respuesta visible al usuario.
- Sesión del refugio aprobado y publicación de una mascota.
Resultado y observaciones
El código contempla cuentas de refugio y estados de aprobación. El flujo completo no se ha confirmado con evidencias suficientes y debe quedar en revisión.