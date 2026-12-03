from datetime import datetime, timedelta, timezone
from typing import List, Optional

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query,
    Request,
    status
)
from sqlalchemy import or_
from sqlalchemy.orm import Session
from sqlalchemy.sql import func

from ..database import get_db
from ..dependencies import get_current_admin
from ..email_service import enviar_correo_respuesta_contacto, smtp_configurado
from ..models import Contacto, Usuario
from ..rate_limiter import contacto_rate_limiter
from ..schemas import (
    ContactoActualizar,
    ContactoCrear,
    ContactoResponderSolicitud,
    ContactoRespuesta,
    ContactoResumenRespuesta,
)
from ..services_notificaciones import notificar_admins


router = APIRouter(
    prefix="/contactos",
    tags=["Contactos"]
)

ESTADOS_MAP = {
    "no leído": "No leído",
    "no leido": "No leído",
    "pendiente": "No leído",
    "leído": "Leído",
    "leido": "Leído",
    "respondido": "Respondido",
}


# ==========================================
# ENVIAR MENSAJE (PÚBLICO)
# ==========================================

@router.post(
    "/",
    response_model=ContactoRespuesta,
    status_code=status.HTTP_201_CREATED
)
def crear_contacto(
    datos: ContactoCrear,
    request: Request,
    db: Session = Depends(get_db)
):
    ip_cliente = request.client.host if request.client else "desconocida"
    correo_normalizado = datos.correo.strip().lower()
    nombre_limpio = datos.nombre.strip()
    mensaje_limpio = datos.mensaje.strip()
    asunto_limpio = (datos.asunto or "").strip() or "Consulta general"

    # Evitar duplicados accidentales por doble clic en ventana de 15 segundos
    hace_15s = datetime.now(timezone.utc) - timedelta(seconds=15)
    duplicado = db.query(Contacto).filter(
        func.lower(Contacto.correo) == correo_normalizado,
        Contacto.mensaje == mensaje_limpio,
        Contacto.fecha >= hace_15s
    ).order_by(Contacto.id.desc()).first()

    if duplicado:
        return duplicado

    clave_ip = f"contact_ip:{ip_cliente}"
    clave_correo = f"contact_email:{correo_normalizado}"
    contacto_rate_limiter.check_rate_limit(clave_ip, "dirección IP")
    contacto_rate_limiter.check_rate_limit(clave_correo, "cuenta de correo")
    contacto_rate_limiter.record_failed_attempt(clave_ip)
    contacto_rate_limiter.record_failed_attempt(clave_correo)

    contacto = Contacto(
        nombre=nombre_limpio,
        correo=correo_normalizado,
        asunto=asunto_limpio,
        mensaje=mensaje_limpio,
        estado="No leído",
        archivado=False
    )

    db.add(contacto)
    db.flush()

    notificar_admins(
        db=db,
        titulo="Nuevo mensaje de contacto",
        mensaje=(
            f"{nombre_limpio} ({correo_normalizado}) "
            f"escribió sobre: {asunto_limpio}"
        ),
        tipo="contacto_nuevo",
        enlace="/admin"
    )

    db.commit()
    db.refresh(contacto)

    return contacto


# ==========================================
# RESUMEN DE BANDEJA (SOLO ADMIN)
# ==========================================

@router.get(
    "/resumen",
    response_model=ContactoResumenRespuesta
)
def obtener_resumen_contactos(
    db: Session = Depends(get_db),
    admin: Usuario = Depends(get_current_admin)
):
    total = db.query(Contacto).count()
    archivados = db.query(Contacto).filter(
        Contacto.archivado == True  # noqa: E712
    ).count()
    activos = total - archivados
    sin_leer = db.query(Contacto).filter(
        Contacto.archivado == False,  # noqa: E712
        Contacto.estado.in_(["No leído", "Pendiente"])
    ).count()
    leidos = db.query(Contacto).filter(
        Contacto.archivado == False,  # noqa: E712
        Contacto.estado == "Leído"
    ).count()
    respondidos = db.query(Contacto).filter(
        Contacto.archivado == False,  # noqa: E712
        Contacto.estado == "Respondido"
    ).count()

    return {
        "total": total,
        "activos": activos,
        "sin_leer": sin_leer,
        "leidos": leidos,
        "respondidos": respondidos,
        "archivados": archivados,
        "smtp_habilitado": smtp_configurado(),
    }


# ==========================================
# VER MENSAJES (SOLO ADMIN)
# ==========================================

@router.get(
    "/",
    response_model=List[ContactoRespuesta]
)
def obtener_contactos(
    estado: Optional[str] = Query(None, description="Filtrar por estado"),
    archivado: Optional[bool] = Query(
        None, description="Filtrar por estado archivado"
    ),
    q: Optional[str] = Query(
        None,
        description="Buscar por remitente, correo, asunto o contenido"
    ),
    db: Session = Depends(get_db),
    admin: Usuario = Depends(get_current_admin)
):
    query = db.query(Contacto)

    if archivado is not None:
        query = query.filter(Contacto.archivado == archivado)

    if estado:
        estado_norm = ESTADOS_MAP.get(estado.strip().lower())
        if not estado_norm:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Filtro de estado inválido."
            )
        if estado_norm == "No leído":
            query = query.filter(
                Contacto.estado.in_(["No leído", "Pendiente"])
            )
        else:
            query = query.filter(Contacto.estado == estado_norm)

    if q and q.strip():
        termino = f"%{q.strip()}%"
        query = query.filter(
            or_(
                Contacto.nombre.ilike(termino),
                Contacto.correo.ilike(termino),
                Contacto.asunto.ilike(termino),
                Contacto.mensaje.ilike(termino),
            )
        )

    return query.order_by(Contacto.id.desc()).all()


# ==========================================
# DETALLE DE UN MENSAJE (SOLO ADMIN)
# ==========================================

@router.get(
    "/{contacto_id}",
    response_model=ContactoRespuesta
)
def obtener_contacto_detalle(
    contacto_id: int,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(get_current_admin)
):
    contacto = db.query(Contacto).filter(Contacto.id == contacto_id).first()
    if not contacto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mensaje no encontrado"
        )
    return contacto


# ==========================================
# CAMBIAR ESTADO O ARCHIVAR MENSAJE (SOLO ADMIN)
# ==========================================

@router.put(
    "/{contacto_id}",
    response_model=ContactoRespuesta
)
def actualizar_contacto(
    contacto_id: int,
    datos: ContactoActualizar,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(get_current_admin)
):
    contacto = db.query(Contacto).filter(Contacto.id == contacto_id).first()

    if not contacto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mensaje no encontrado"
        )

    if datos.estado is None and datos.archivado is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Debes indicar un cambio de estado o archivo."
        )

    if datos.estado is not None:
        estado_norm = ESTADOS_MAP.get(datos.estado.strip().lower())
        if not estado_norm:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=(
                    "Estado inválido. Debe ser: "
                    "No leído (Pendiente), Leído o Respondido."
                )
            )
        contacto.estado = estado_norm
        if estado_norm in ("Leído", "Respondido"):
            contacto.leido_en = contacto.leido_en or datetime.now(timezone.utc)
        else:
            contacto.leido_en = None

    if datos.archivado is not None:
        contacto.archivado = bool(datos.archivado)

    db.commit()
    db.refresh(contacto)

    return contacto


# ==========================================
# RESPONDER POR CORREO ELECTRÓNICO (SOLO ADMIN)
# ==========================================

@router.post(
    "/{contacto_id}/responder",
    response_model=ContactoRespuesta
)
def responder_contacto_correo(
    contacto_id: int,
    datos: ContactoResponderSolicitud,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(get_current_admin)
):
    contacto = db.query(Contacto).filter(Contacto.id == contacto_id).first()
    if not contacto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mensaje no encontrado"
        )

    if not smtp_configurado():
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=(
                "El envío de correos electrónicos no está configurado "
                "en el servidor. Verifica las variables SMTP en backend/.env."
            )
        )

    asunto_original = contacto.asunto or "Consulta en RefugiPet"
    asunto_respuesta = (
        datos.asunto_respuesta.strip()
        if datos.asunto_respuesta
        else f"Re: {asunto_original}"
    )
    texto_respuesta = datos.respuesta.strip()

    enviado, detalle = enviar_correo_respuesta_contacto(
        destinatario=contacto.correo,
        nombre_destinatario=contacto.nombre,
        asunto_original=asunto_original,
        asunto_respuesta=asunto_respuesta,
        mensaje_respuesta=texto_respuesta,
    )

    if not enviado:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"No se pudo enviar el correo de respuesta: {detalle}"
        )

    ahora = datetime.now(timezone.utc)
    contacto.respuesta_admin = texto_respuesta
    contacto.respondido_en = ahora
    contacto.respondido_por = admin.id
    contacto.estado = "Respondido"
    contacto.leido_en = contacto.leido_en or ahora

    db.commit()
    db.refresh(contacto)

    return contacto


# ==========================================
# ELIMINAR MENSAJE (SOLO ADMIN)
# ==========================================

@router.delete(
    "/{contacto_id}"
)
def eliminar_contacto(
    contacto_id: int,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(get_current_admin)
):
    contacto = db.query(Contacto).filter(Contacto.id == contacto_id).first()

    if not contacto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mensaje no encontrado"
        )

    db.delete(contacto)
    db.commit()

    return {
        "mensaje": "Mensaje eliminado correctamente"
    }
