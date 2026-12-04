
"""
RefugiPet - Servicio de correos electrónicos.

En producción utiliza la API HTTPS de Brevo.
En desarrollo puede utilizar SMTP.

Incluye:
- Recuperación de contraseñas.
- Respuestas a mensajes de contacto.
- Verificación de cambio de correo.
- Diagnóstico de configuración.
"""

import json
import logging
import os
import smtplib
import ssl
import urllib.error
import urllib.request

from email.message import EmailMessage
from html import escape
from typing import Tuple


logger = logging.getLogger(__name__)


# ==========================================
# CONFIGURACIÓN
# ==========================================

def _obtener_variable(nombre: str) -> str:
    return (os.getenv(nombre) or "").strip()


def smtp_configurado() -> bool:
    """
    Indica si existe configuración de correo
    por Brevo API o por SMTP.
    """

    api_key = _obtener_variable("BREVO_API_KEY")
    remitente = _obtener_variable("SMTP_FROM")

    if api_key:
        return bool(remitente)

    return all([
        _obtener_variable("SMTP_HOST"),
        _obtener_variable("SMTP_USER"),
        _obtener_variable("SMTP_PASSWORD"),
    ])


def obtener_frontend_url() -> str:
    return (
        _obtener_variable("FRONTEND_URL")
        or "http://localhost:5173"
    ).rstrip("/")


def diagnosticar_smtp() -> dict:
    """
    Devuelve la configuración general,
    sin exponer contraseñas ni claves.
    """

    api_key = _obtener_variable("BREVO_API_KEY")

    return {
        "smtp_configurado": smtp_configurado(),
        "transporte": (
            "brevo_api" if api_key else "smtp"
        ),
        "BREVO_API_KEY": bool(api_key),
        "SMTP_HOST": bool(_obtener_variable("SMTP_HOST")),
        "SMTP_PORT": (
            _obtener_variable("SMTP_PORT") or "587"
        ),
        "SMTP_USER": bool(_obtener_variable("SMTP_USER")),
        "SMTP_PASSWORD": bool(
            _obtener_variable("SMTP_PASSWORD")
        ),
        "SMTP_FROM": bool(_obtener_variable("SMTP_FROM")),
        "SMTP_SSL": (
            _obtener_variable("SMTP_SSL").lower()
            in {"1", "true", "yes", "si"}
        ),
        "SMTP_USE_TLS": (
            (_obtener_variable("SMTP_USE_TLS") or "true").lower()
            in {"1", "true", "yes", "si"}
        ),
        "FRONTEND_URL": obtener_frontend_url(),
    }


# ==========================================
# ENVIAR POR BREVO API HTTPS
# ==========================================

def _enviar_por_brevo(
    destinatario: str,
    asunto: str,
    texto_plano: str,
    html: str,
    reply_to: str = "",
) -> Tuple[bool, str]:

    api_key = _obtener_variable("BREVO_API_KEY")
    remitente = _obtener_variable("SMTP_FROM")

    if not api_key or not remitente:
        return (
            False,
            "Falta BREVO_API_KEY o SMTP_FROM",
        )

    datos = {
        "sender": {
            "name": "RefugiPet",
            "email": remitente,
        },
        "to": [
            {
                "email": destinatario,
            }
        ],
        "subject": asunto,
        "htmlContent": html,
        "textContent": texto_plano,
    }

    if reply_to:
        datos["replyTo"] = {
            "email": reply_to,
        }

    solicitud = urllib.request.Request(
        url="https://api.brevo.com/v3/smtp/email",
        data=json.dumps(datos).encode("utf-8"),
        headers={
            "api-key": api_key,
            "accept": "application/json",
            "content-type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(
            solicitud,
            timeout=10,
        ) as respuesta:

            if 200 <= respuesta.status < 300:
                return (
                    True,
                    "Correo aceptado por Brevo",
                )

            return (
                False,
                f"Brevo respondió HTTP {respuesta.status}",
            )

    except urllib.error.HTTPError as error:
        logger.warning(
            "Brevo rechazó un envío. HTTP %s",
            error.code,
        )

        return (
            False,
            f"Brevo rechazó el envío. HTTP {error.code}",
        )

    except (
        urllib.error.URLError,
        TimeoutError,
        OSError,
    ):
        logger.warning(
            "No fue posible conectar con la API de Brevo"
        )

        return (
            False,
            "No se pudo conectar con la API de Brevo",
        )


# ==========================================
# ENVIAR POR SMTP
# ==========================================

def _enviar_por_smtp(
    destinatario: str,
    asunto: str,
    texto_plano: str,
    html: str,
    reply_to: str = "",
) -> Tuple[bool, str]:

    host = _obtener_variable("SMTP_HOST")
    user = _obtener_variable("SMTP_USER")
    password = _obtener_variable("SMTP_PASSWORD")

    remitente = (
        _obtener_variable("SMTP_FROM") or user
    )

    if not host or not user or not password:
        return (
            False,
            "SMTP no configurado correctamente",
        )

    try:
        puerto = int(
            _obtener_variable("SMTP_PORT") or "587"
        )
    except ValueError:
        return (
            False,
            "Puerto SMTP inválido",
        )

    usar_ssl = (
        _obtener_variable("SMTP_SSL").lower()
        in {"1", "true", "yes", "si"}
    )

    usar_tls = (
        (_obtener_variable("SMTP_USE_TLS") or "true").lower()
        in {"1", "true", "yes", "si"}
    )

    mensaje = EmailMessage()
    mensaje["Subject"] = asunto
    mensaje["From"] = remitente
    mensaje["To"] = destinatario

    if reply_to:
        mensaje["Reply-To"] = reply_to

    mensaje.set_content(texto_plano)

    mensaje.add_alternative(
        html,
        subtype="html",
    )

    contexto = ssl.create_default_context()

    try:
        if usar_ssl:
            with smtplib.SMTP_SSL(
                host,
                puerto,
                context=contexto,
                timeout=10,
            ) as servidor:

                servidor.login(user, password)
                servidor.send_message(mensaje)

        else:
            with smtplib.SMTP(
                host,
                puerto,
                timeout=10,
            ) as servidor:

                servidor.ehlo()

                if usar_tls:
                    servidor.starttls(context=contexto)
                    servidor.ehlo()

                servidor.login(user, password)
                servidor.send_message(mensaje)

        return (
            True,
            "Correo enviado correctamente",
        )

    except smtplib.SMTPAuthenticationError as error:
        return (
            False,
            f"Autenticación SMTP rechazada: {error.smtp_code}",
        )

    except smtplib.SMTPException:
        return (
            False,
            "Error durante el envío SMTP",
        )

    except (TimeoutError, OSError):
        return (
            False,
            "Error de conexión o tiempo de espera SMTP",
        )


# ==========================================
# TRANSPORTE COMPARTIDO
# ==========================================

def _construir_y_enviar_smtp(
    destinatario: str,
    asunto: str,
    texto_plano: str,
    html: str,
    reply_to: str = "",
) -> Tuple[bool, str]:

    if _obtener_variable("BREVO_API_KEY"):
        return _enviar_por_brevo(
            destinatario=destinatario,
            asunto=asunto,
            texto_plano=texto_plano,
            html=html,
            reply_to=reply_to,
        )

    return _enviar_por_smtp(
        destinatario=destinatario,
        asunto=asunto,
        texto_plano=texto_plano,
        html=html,
        reply_to=reply_to,
    )


# ==========================================
# PLANTILLA GENERAL
# ==========================================

def _plantilla_correo(
    titulo: str,
    saludo: str,
    contenido_html: str,
) -> str:

    return f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport"
              content="width=device-width, initial-scale=1">
        <title>{escape(titulo)}</title>
    </head>

    <body style="
        margin:0;
        padding:30px 15px;
        background:#f0f4f8;
        font-family:Arial,sans-serif;
    ">

        <div style="
            max-width:560px;
            margin:auto;
            background:white;
            border-radius:12px;
            overflow:hidden;
        ">

            <div style="
                background:#126aaf;
                padding:28px;
                text-align:center;
            ">

                <h1 style="
                    color:white;
                    margin:0;
                ">
                    🐾 RefugiPet
                </h1>

                <p style="color:#e0f2fe;">
                    Plataforma de adopción de mascotas
                </p>

            </div>

            <div style="padding:30px;">

                <h2 style="color:#17324d;">
                    {escape(saludo)}
                </h2>

                {contenido_html}

            </div>

            <div style="
                background:#f8fafc;
                padding:18px;
                text-align:center;
            ">

                <p style="
                    color:#64748b;
                    font-size:12px;
                ">
                    RefugiPet - Adopción responsable
                </p>

                <p style="
                    color:#94a3b8;
                    font-size:12px;
                ">
                    Este es un correo automático.
                </p>

            </div>

        </div>

    </body>
    </html>
    """


def _boton_enlace(
    texto: str,
    enlace: str,
) -> str:

    enlace_seguro = escape(enlace, quote=True)

    return f"""
    <div style="
        text-align:center;
        margin:30px 0;
    ">

        <a href="{enlace_seguro}" style="
            display:inline-block;
            background:#126aaf;
            color:white;
            padding:15px 25px;
            border-radius:8px;
            text-decoration:none;
            font-weight:bold;
        ">
            {escape(texto)}
        </a>

    </div>

    <p style="
        color:#64748b;
        font-size:13px;
    ">
        Si el botón no funciona, abre este enlace:
    </p>

    <p style="
        overflow-wrap:anywhere;
        font-size:12px;
    ">
        <a href="{enlace_seguro}">
            {enlace_seguro}
        </a>
    </p>
    """


# ==========================================
# RECUPERACIÓN DE CONTRASEÑA
# ==========================================

def enviar_correo_recuperacion(
    destinatario: str,
    nombre_usuario: str,
    enlace_recuperacion: str,
) -> Tuple[bool, str]:

    texto_plano = (
        f"Hola, {nombre_usuario}.\n\n"
        "Recibimos una solicitud para recuperar "
        "tu contraseña de RefugiPet.\n\n"
        "Utiliza el siguiente enlace:\n"
        f"{enlace_recuperacion}\n\n"
        "El enlace es válido durante 30 minutos "
        "y solo puede utilizarse una vez.\n\n"
        "Si no solicitaste este cambio, "
        "puedes ignorar el mensaje.\n\n"
        "Equipo RefugiPet"
    )

    contenido_html = f"""
    <p style="color:#4a5568;line-height:1.6;">
        Recibimos una solicitud para restablecer
        la contraseña de tu cuenta.
    </p>

    <p style="color:#4a5568;">
        Presiona el botón para crear una
        contraseña nueva.
    </p>

    {_boton_enlace(
        "Restablecer contraseña",
        enlace_recuperacion
    )}

    <p style="
        color:#64748b;
        font-size:13px;
    ">
        El enlace es válido durante 30 minutos
        y solo puede utilizarse una vez.
    </p>

    <p style="font-size:13px;color:#64748b;">
        Si no solicitaste este cambio,
        ignora el mensaje.
    </p>
    """

    html = _plantilla_correo(
        titulo="Recuperar contraseña - RefugiPet",
        saludo=f"Hola, {nombre_usuario}",
        contenido_html=contenido_html,
    )

    return _construir_y_enviar_smtp(
        destinatario=destinatario,
        asunto="RefugiPet - Recuperación de contraseña",
        texto_plano=texto_plano,
        html=html,
    )


# ==========================================
# RESPUESTA A MENSAJES DE CONTACTO
# ==========================================

def enviar_correo_respuesta_contacto(
    destinatario: str,
    nombre_destinatario: str,
    asunto_original: str,
    asunto_respuesta: str,
    mensaje_respuesta: str,
) -> Tuple[bool, str]:

    asunto_origen = (
        asunto_original or ""
    ).strip() or "Consulta general"

    asunto_limpio = (
        (asunto_respuesta or "").strip()
        or f"Re: {asunto_origen}"
    )

    texto_plano = (
        f"Hola, {nombre_destinatario}.\n\n"
        "Gracias por comunicarte con RefugiPet.\n\n"
        f"Sobre tu consulta: {asunto_origen}\n\n"
        f"{mensaje_respuesta}\n\n"
        "Equipo RefugiPet"
    )

    respuesta_segura = escape(
        mensaje_respuesta or ""
    ).replace("\n", "<br>")

    contenido_html = f"""
    <p style="
        color:#4a5568;
        line-height:1.6;
    ">
        Gracias por comunicarte con RefugiPet.
        Nuestro equipo ha revisado tu consulta.
    </p>

    <div style="
        background:#f8fafc;
        padding:15px;
        border-left:4px solid #126aaf;
        border-radius:6px;
    ">

        <strong>Asunto:</strong>

        <p>{escape(asunto_origen)}</p>

    </div>

    <div style="
        background:#fffaf0;
        padding:18px;
        border:1px solid #fde68a;
        border-radius:8px;
        margin-top:20px;
    ">

        <strong>Respuesta de RefugiPet:</strong>

        <p style="line-height:1.6;">
            {respuesta_segura}
        </p>

    </div>
    """

    html = _plantilla_correo(
        titulo="Respuesta de RefugiPet",
        saludo=f"Hola, {nombre_destinatario}",
        contenido_html=contenido_html,
    )

    return _construir_y_enviar_smtp(
        destinatario=destinatario,
        asunto=asunto_limpio,
        texto_plano=texto_plano,
        html=html,
        reply_to=_obtener_variable("SMTP_FROM"),
    )


# ==========================================
# VERIFICACIÓN DE CAMBIO DE CORREO
# ==========================================

def enviar_verificacion_cambio_correo(
    destinatario: str,
    nombre_usuario: str,
    enlace_verificacion: str,
) -> Tuple[bool, str]:

    texto_plano = (
        f"Hola, {nombre_usuario}.\n\n"
        "Recibimos una solicitud para cambiar "
        "el correo electrónico de RefugiPet.\n\n"
        "Confirma tu nueva dirección aquí:\n"
        f"{enlace_verificacion}\n\n"
        "El enlace caduca en 30 minutos.\n\n"
        "Si no solicitaste este cambio, "
        "ignora el mensaje."
    )

    contenido_html = f"""
    <p style="color:#4a5568;line-height:1.6;">
        Recibimos una solicitud para cambiar
        el correo electrónico de tu cuenta.
    </p>

    <p>
        Confirma tu nueva dirección con
        el siguiente botón.
    </p>

    {_boton_enlace(
        "Verificar correo",
        enlace_verificacion
    )}

    <p style="font-size:13px;color:#64748b;">
        El enlace caduca en 30 minutos.
        Si no solicitaste este cambio,
        ignora el mensaje.
    </p>
    """

    html = _plantilla_correo(
        titulo="Verificar correo - RefugiPet",
        saludo=f"Hola, {nombre_usuario}",
        contenido_html=contenido_html,
    )

    return _construir_y_enviar_smtp(
        destinatario=destinatario,
        asunto="RefugiPet - Verifica tu nuevo correo",
        texto_plano=texto_plano,
        html=html,
    )
