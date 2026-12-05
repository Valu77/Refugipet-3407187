Sprint 5 - Seguridad, pruebas y corrección de errores
Proyecto: RefugiPet
Duración de referencia: 2 semanas
Fechas reales: Por confirmar con el equipo
Estado: En proceso de cierre y verificación.
Objetivo
Reforzar la seguridad y la estabilidad de RefugiPet, corregir errores detectados y documentar los resultados de las pruebas.
Historias de usuario y tareas técnicas relacionadas
- Como usuario, quiero que mis credenciales estén protegidas.
- Como usuario, quiero recuperar mi contraseña cuando la olvide.
- Como administrador, quiero que las operaciones protegidas respeten los permisos.
- Como equipo de desarrollo, queremos detectar y corregir defectos antes de la entrega.
Tareas
- [x] Almacenar las contraseñas mediante hash.
- [x] Utilizar JWT para las solicitudes autenticadas.
- [x] Configurar CORS para la comunicación Vercel-Render.
- [x] Corregir el formulario que consultaba 127.0.0.1 desde producción.
- [x] Corregir diferencias de columnas entre el modelo Contacto y Neon.
- [x] Integrar el servicio de correo mediante API HTTPS de Brevo en el código.
- [ ] Verificar la recepción efectiva del correo de restablecimiento.
- [ ] Completar las pruebas de permisos y validaciones.
- [ ] Actualizar la matriz de casos de prueba y el reporte de incidencias.
Criterios de aceptación
- No se almacenan contraseñas en texto plano.
- Los endpoints protegidos rechazan peticiones sin autorización válida.
- Los errores de validación se comunican al usuario.
- Los defectos corregidos tienen evidencias de prueba.
- Se documentan honestamente los defectos pendientes.
Evidencias sugeridas
- Pruebas de registro e inicio de sesión.
- Respuestas 401/403 de endpoints protegidos sin mostrar tokens.
- Registro de incidencias corregidas.
- Resultados de pruebas automáticas y manuales.
Resultado y observaciones
Se corrigieron varios problemas durante el despliegue y uso real. La recuperación de contraseña y el cierre formal de las pruebas siguen sujetos a verificación; no se presenta el correo como funcionalidad comprobada.