
import io
import os
import uuid
from pathlib import Path

import cloudinary
import cloudinary.uploader

from dotenv import load_dotenv
from PIL import Image, UnidentifiedImageError


# Cargar el .env ubicado dentro de backend
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

MAX_IMAGE_SIZE_BYTES = 5 * 1024 * 1024
MAX_IMAGE_PIXELS = 20_000_000

FORMATOS_PERMITIDOS = {
    ".jpg": "JPEG",
    ".jpeg": "JPEG",
    ".png": "PNG",
    ".webp": "WEBP",
    ".gif": "GIF",
}


def configurar_cloudinary():
    cloud_name = os.getenv("CLOUDINARY_CLOUD_NAME")
    api_key = os.getenv("CLOUDINARY_API_KEY")
    api_secret = os.getenv("CLOUDINARY_API_SECRET")

    if not all([cloud_name, api_key, api_secret]):
        raise ValueError(
            "Faltan credenciales de Cloudinary en backend/.env"
        )

    cloudinary.config(
        cloud_name=cloud_name,
        api_key=api_key,
        api_secret=api_secret,
        secure=True
    )


def subir_imagen_cloudinary(
    contenido: bytes,
    extension: str
) -> str:

    extension = extension.lower()

    if extension not in FORMATOS_PERMITIDOS:
        raise ValueError("Formato de imagen no permitido.")

    if not contenido:
        raise ValueError("La imagen está vacía.")

    if len(contenido) > MAX_IMAGE_SIZE_BYTES:
        raise ValueError(
            "La imagen supera el tamaño máximo de 5 MB."
        )

    try:
        with Image.open(io.BytesIO(contenido)) as imagen:
            if imagen.format != FORMATOS_PERMITIDOS[extension]:
                raise ValueError(
                    "El contenido no coincide con el formato."
                )

            if imagen.width * imagen.height > MAX_IMAGE_PIXELS:
                raise ValueError(
                    "La imagen tiene dimensiones demasiado grandes."
                )

            imagen.verify()

    except (UnidentifiedImageError, OSError):
        raise ValueError("El archivo no es una imagen válida.")

    configurar_cloudinary()

    archivo = io.BytesIO(contenido)
    archivo.name = f"{uuid.uuid4()}{extension}"

    resultado = cloudinary.uploader.upload(
        archivo,
        folder="refugipet/mascotas",
        resource_type="image",
        use_filename=False,
        unique_filename=True,
        overwrite=False
    )

    url = resultado.get("secure_url")

    if not url:
        raise RuntimeError(
            "Cloudinary no devolvió la URL de la imagen."
        )

    return url
