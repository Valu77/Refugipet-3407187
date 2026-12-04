
"""Servicio compartido para gestionar adopciones de RefugiPet."""

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from .models import Adopcion, Mascota
from .services_notificaciones import crear_notificacion


def gestionar_solicitud_adopcion(
    db: Session,
    adopcion_id: int,
    estado_nuevo: str,
    motivo_rechazo: str | None = None,
) -> tuple[Adopcion, Mascota]:

    if estado_nuevo not in {"Aprobada", "Rechazada"}:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Solo puedes aprobar o rechazar una solicitud pendiente."
        )

    solicitud = db.query(Adopcion).filter(
        Adopcion.id == adopcion_id
    ).first()

    if not solicitud:
        raise HTTPException(
            status_code=404,
            detail="Solicitud no encontrada."
        )

    # Bloquea la mascota durante la transacción.
    # PostgreSQL evita dos aprobaciones simultáneas.
    mascota = (
        db.query(Mascota)
        .filter(Mascota.id == solicitud.mascota_id)
        .with_for_update()
        .first()
    )

    if not mascota:
        raise HTTPException(
            status_code=404,
            detail="Mascota no encontrada."
        )

    db.refresh(solicitud)

    if solicitud.estado != "Pendiente":
        raise HTTPException(
            status_code=400,
            detail="Esta solicitud ya fue gestionada anteriormente."
        )

    if estado_nuevo == "Aprobada":

        if mascota.estado != "Disponible":
            raise HTTPException(
                status_code=400,
                detail="La mascota ya no está disponible para adopción."
            )

        aprobada_previa = db.query(Adopcion.id).filter(
            Adopcion.mascota_id == mascota.id,
            Adopcion.estado == "Aprobada"
        ).first()

        if aprobada_previa:
            raise HTTPException(
                status_code=400,
                detail="Esta mascota ya tiene una solicitud aprobada."
            )

        solicitud.estado = "Aprobada"
        solicitud.motivo_rechazo = None
        mascota.estado = "Adoptada"

        crear_notificacion(
            db=db,
            usuario_id=solicitud.usuario_id,
            titulo=f"¡Solicitud aprobada para {mascota.nombre}!",
            mensaje=(
                f"Tu solicitud de adopción para {mascota.nombre} "
                "fue aprobada. Pronto se comunicarán contigo."
            ),
            tipo="adopcion_aprobada",
            enlace="/mis-solicitudes"
        )

        # Rechazar las demás solicitudes pendientes.
        otras_pendientes = db.query(Adopcion).filter(
            Adopcion.mascota_id == mascota.id,
            Adopcion.id != solicitud.id,
            Adopcion.estado == "Pendiente"
        ).all()

        for otra in otras_pendientes:
            otra.estado = "Rechazada"
            otra.motivo_rechazo = "La mascota ya fue adoptada."

            crear_notificacion(
                db=db,
                usuario_id=otra.usuario_id,
                titulo=f"Actualización de solicitud para {mascota.nombre}",
                mensaje=(
                    f"Tu solicitud para {mascota.nombre} no fue "
                    "seleccionada porque la mascota ya fue adoptada."
                ),
                tipo="adopcion_rechazada",
                enlace="/mis-solicitudes"
            )

    else:
        motivo = (motivo_rechazo or "").strip()

        if len(motivo) < 5:
            raise HTTPException(
                status_code=400,
                detail="Indica un motivo de rechazo de al menos 5 caracteres."
            )

        solicitud.estado = "Rechazada"
        solicitud.motivo_rechazo = motivo

        crear_notificacion(
            db=db,
            usuario_id=solicitud.usuario_id,
            titulo=f"Actualización de solicitud para {mascota.nombre}",
            mensaje=(
                f"Tu solicitud para {mascota.nombre} fue rechazada. "
                f"Motivo: {motivo}"
            ),
            tipo="adopcion_rechazada",
            enlace="/mis-solicitudes"
        )

    db.flush()

    return solicitud, mascota
