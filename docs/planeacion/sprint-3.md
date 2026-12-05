Sprint 3 - Consulta de mascotas y solicitudes de adopción
Proyecto: RefugiPet
Duración de referencia: 2 semanas
Fechas reales: Por confirmar con el equipo
Estado: Parcialmente verificado.
Objetivo
Permitir que los adoptantes busquen mascotas, consulten su información y registren solicitudes de adopción que puedan ser revisadas por administración.
Historias de usuario relacionadas
- Como visitante, quiero consultar mascotas disponibles.
- Como adoptante, quiero buscar mascotas mediante filtros.
- Como adoptante registrado, quiero solicitar una adopción.
- Como administrador, quiero revisar y actualizar el estado de las solicitudes.
Verificar los identificadores HU contra el backlog del proyecto.

Tareas
- [x] Implementar catálogo y consulta de mascotas.
- [x] Implementar interfaz con filtros de búsqueda.
- [x] Definir modelo y endpoints de adopciones en FastAPI.
- [x] Incorporar estados de solicitud: Pendiente, Aprobada y Rechazada.
- [ ] Probar de principio a fin el envío de una adopción desde una cuenta normal.
- [ ] Comprobar aprobación, rechazo y consulta del estado.
- [ ] Documentar resultados reales y capturas de las pruebas.
Criterios de aceptación
- El usuario puede consultar las mascotas existentes.
- Los filtros muestran resultados acordes con los criterios seleccionados.
- Una solicitud válida queda asociada al usuario y la mascota.
- Solo los roles autorizados pueden gestionar estados de adopción.
- Los errores de validación se muestran de forma comprensible.
Evidencias sugeridas
- Catálogo de mascotas y búsqueda con filtros.
- Formulario de solicitud de adopción.
- Registro generado en Neon sin exponer datos personales.
- Actualización de estado desde la interfaz autorizada.
Resultado y observaciones
La consulta de mascotas está comprobada; el flujo completo de adopciones requiere pruebas finales. No marcar como finalizado hasta reunir dichas evidencias.