
import logging
import os

from pathlib import Path
from typing import List

from fastapi import (
    APIRouter,
    Depends,
    File,
    HTTPException,
    UploadFile,
    status
)

from sqlalchemy import or_
from sqlalchemy.orm import Session
from starlette.concurrency import run_in_threadpool

from ..database import get_db
from ..models import Mascota, Refugio, Adopcion

from ..schemas import (
    MascotaCrear,
    MascotaActualizar,
    MascotaRespuesta
)

from ..dependencies import (
    get_current_admin,
    get_current_admin_or_refugio
)

from ..services_cloudinary import subir_imagen_cloudinary


# ==========================================
# CONFIGURACIÓN
# ==========================================

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/mascotas",
    tags=["Mascotas"]
)

STATIC_MASCOTAS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "static",
    "mascotas"
)

MAX_IMAGE_SIZE_BYTES = 5 * 1024 * 1024

TIPOS_MASCOTA_PERMITIDOS = {
    "Perro",
    "Gato"
}

EXTENSIONES_PERMITIDAS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
    ".gif"
}


# ==========================================
# VALIDACIONES
# ==========================================

def _normalizar_tamano(valor: str) -> str:

    limpio = valor.strip()

    if limpio.lower() == "pequeno":
        return "Pequeño"

    return limpio


def _normalizar_tipo_mascota(tipo: str) -> str:

    limpio = tipo.strip().capitalize()

    if limpio not in TIPOS_MASCOTA_PERMITIDOS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                "Solo se permiten mascotas "
                "de tipo Perro o Gato."
            )
        )

    return limpio


# ==========================================
# ENRIQUECER DATOS DE MASCOTA
# ==========================================

def _enriquecer_mascota(
    mascota: Mascota,
    mascotas_en_proceso: set = None
) -> Mascota:

    if mascota.refugio:

        mascota.nombre_refugio = (
            mascota.refugio.nombre_refugio
        )

        mascota.ciudad_refugio = (
            mascota.refugio.ciudad
        )

    else:

        mascota.nombre_refugio = None
        mascota.ciudad_refugio = None

    if mascotas_en_proceso is not None:

        mascota.en_proceso = (
            mascota.estado == "Disponible"
            and mascota.id in mascotas_en_proceso
        )

    else:

        mascota.en_proceso = False

    return mascota


# ==========================================
# SUBIR IMAGEN A CLOUDINARY
# SOLO ADMIN O REFUGIO APROBADO
# ==========================================

@router.post(
    "/subir-imagen",
    status_code=status.HTTP_201_CREATED
)
async def subir_imagen(
    archivo: UploadFile = File(...),
    usuario=Depends(get_current_admin_or_refugio)
):

    nombre_original = archivo.filename or ""

    extension = Path(nombre_original).suffix.lower()

    # Validar extensión
    if extension not in EXTENSIONES_PERMITIDAS:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                "Solo se permiten imágenes "
                "JPG, JPEG, PNG, WEBP y GIF."
            )
        )

    # Leer máximo 5 MB + 1 byte
    contenido = await archivo.read(
        MAX_IMAGE_SIZE_BYTES + 1
    )

    if not contenido:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El archivo de imagen está vacío."
        )

    if len(contenido) > MAX_IMAGE_SIZE_BYTES:

        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=(
                "La imagen supera el tamaño "
                "máximo permitido de 5 MB."
            )
        )

    try:

        # Enviar fotografía a Cloudinary.
        # La validación real de imagen se
        # realiza en services_cloudinary.py.

        url_imagen = await run_in_threadpool(
            subir_imagen_cloudinary,
            contenido,
            extension
        )

        if not url_imagen:
            raise RuntimeError(
                "Cloudinary no devolvió una URL."
            )

        logger.info(
            "Imagen de mascota subida correctamente."
        )

        return {
            "url": url_imagen
        }

    except ValueError as error:

        # Errores de validación:
        # tipo, tamaño o contenido del archivo.

        logger.warning(
            "Imagen rechazada por validación: %s",
            type(error).__name__
        )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        ) from error

    except Exception as error:

        # Diagnóstico seguro.
        # Solo registra el tipo de error,
        # sin imprimir API Keys ni secretos.

        logger.error(
            "ERROR CLOUDINARY - Tipo: %s",
            type(error).__name__
        )

        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=(
                "No fue posible subir la imagen a Cloudinary. "
                "Revisa la terminal del backend."
            )
        ) from error


# ==========================================
# VER TODAS LAS MASCOTAS
# CATÁLOGO PÚBLICO
# ==========================================

@router.get(
    "/",
    response_model=List[MascotaRespuesta]
)
def obtener_mascotas(
    db: Session = Depends(get_db)
):

    mascotas = db.query(Mascota).outerjoin(
        Refugio,
        Mascota.refugio_id == Refugio.id
    ).filter(
        Mascota.estado != "Retirada",
        or_(
            Mascota.refugio_id.is_(None),
            Refugio.estado == "aprobado"
        )
    ).order_by(
        Mascota.id.desc()
    ).all()

    ids_en_proceso = {
        row[0]
        for row in db.query(
            Adopcion.mascota_id
        ).filter(
            Adopcion.estado == "Pendiente"
        ).distinct().all()
    }

    return [
        _enriquecer_mascota(
            mascota,
            ids_en_proceso
        )
        for mascota in mascotas
    ]


# ==========================================
# VER UNA MASCOTA
# ==========================================

@router.get(
    "/{mascota_id}",
    response_model=MascotaRespuesta
)
def obtener_mascota(
    mascota_id: int,
    db: Session = Depends(get_db)
):

    mascota = db.query(Mascota).outerjoin(
        Refugio,
        Mascota.refugio_id == Refugio.id
    ).filter(
        Mascota.id == mascota_id,
        Mascota.estado != "Retirada",
        or_(
            Mascota.refugio_id.is_(None),
            Refugio.estado == "aprobado"
        )
    ).first()

    if not mascota:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mascota no encontrada"
        )

    tiene_pendiente = db.query(
        Adopcion.id
    ).filter(
        Adopcion.mascota_id == mascota.id,
        Adopcion.estado == "Pendiente"
    ).first() is not None

    return _enriquecer_mascota(
        mascota,
        {mascota.id} if tiene_pendiente else set()
    )


# ==========================================
# CREAR MASCOTA
# SOLO ADMINISTRADOR
# ==========================================

@router.post(
    "/",
    response_model=MascotaRespuesta,
    status_code=status.HTTP_201_CREATED
)
def crear_mascota(
    datos: MascotaCrear,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):

    tipo_normalizado = _normalizar_tipo_mascota(
        datos.tipo
    )

    mascota = Mascota(
        nombre=datos.nombre.strip(),
        tipo=tipo_normalizado,
        edad=datos.edad,
        tamaño=_normalizar_tamano(datos.tamaño),
        descripcion=(
            datos.descripcion.strip()
            if datos.descripcion
            else None
        ),
        imagen=datos.imagen,
        estado="Disponible"
    )

    db.add(mascota)
    db.commit()
    db.refresh(mascota)

    return _enriquecer_mascota(mascota)


# ==========================================
# ACTUALIZAR MASCOTA
# SOLO ADMINISTRADOR
# ==========================================

@router.put(
    "/{mascota_id}",
    response_model=MascotaRespuesta
)
def actualizar_mascota(
    mascota_id: int,
    datos: MascotaActualizar,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):

    mascota = db.query(Mascota).filter(
        Mascota.id == mascota_id
    ).first()

    if not mascota:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mascota no encontrada"
        )

    datos_actualizados = datos.model_dump(
        exclude_unset=True
    )

    for campo, valor in datos_actualizados.items():

        if campo == "tipo" and isinstance(valor, str):

            if (
                valor.strip().lower()
                != (mascota.tipo or "").lower()
            ):

                valor = _normalizar_tipo_mascota(
                    valor
                )

            else:

                valor = mascota.tipo

        elif campo == "tamaño" and isinstance(valor, str):

            valor = _normalizar_tamano(valor)

        elif isinstance(valor, str):

            valor = valor.strip()

        setattr(
            mascota,
            campo,
            valor
        )

    db.commit()
    db.refresh(mascota)

    return _enriquecer_mascota(mascota)


# ==========================================
# ELIMINAR O RETIRAR MASCOTA
# SOLO ADMINISTRADOR
# ==========================================

@router.delete(
    "/{mascota_id}"
)
def eliminar_mascota(
    mascota_id: int,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):

    mascota = db.query(Mascota).filter(
        Mascota.id == mascota_id
    ).first()

    if not mascota:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mascota no encontrada"
        )

    tiene_solicitudes = db.query(
        Adopcion
    ).filter(
        Adopcion.mascota_id == mascota.id
    ).first()

    if tiene_solicitudes:

        mascota.estado = "Retirada"

        db.commit()

        return {
            "mensaje": (
                "Mascota retirada del catálogo público "
                "conservando su historial de adopción."
            ),
            "retirada": True
        }

    db.delete(mascota)
    db.commit()

    return {
        "mensaje": "Mascota eliminada correctamente",
        "retirada": False
    }
