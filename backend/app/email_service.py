
"""
RefugiPet - Servicio de envío de correos electrónicos.

Compatible con Brevo, Gmail y otros proveedores SMTP.
Incluye:
- Correos HTML y texto plano.
- Conexión SSL o STARTTLS.
- Diagnóstico seguro de configuración.
- Manejo de errores SMTP sin mostrar credenciales.
"""

import os
import smtplib
import ssl
from html import escape
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from typing import Tuple


# ==========================================================
# CONFIGURACIÓN SMTP
# ==========================================================

def smtp_configurado() -> bool:
    """Comprueba que existan las credenciales SMTP mínimas."""

    host = (os.getenv("SMTP_HOST") or "").strip()
    user = (os.getenv("SMTP_USER") or "").strip()
    password = (os.getenv("SMTP_PASSWORD") or "").strip()

    return bool(host and user and password)


def obtener_frontend_url() -> str:
    """Devuelve la dirección del frontend."""

    return (
        os.getenv("FRONTEND_URL") or "http://localhost:5173"
    ).rstrip("/")


def diagnosticar_smtp() -> dict:
    """Diagnostica la configuración sin revelar credenciales."""

    host = (os.getenv("SMTP_HOST") or "").strip()
    port = (os.getenv("SMTP_PORT") or "587").strip()
    user = (os.getenv("SMTP_USER") or "").strip()
    password = (os.getenv("SMTP_PASSWORD") or "").strip()
    remitente = (os.getenv("SMTP_FROM") or "").strip()

    ssl_mode = (
        os.getenv("SMTP_SSL") or "false"
    ).strip().lower()

    use_tls = (
        os.getenv("SMTP_USE_TLS") or "true"
    ).strip().lower()

    return {
        "smtp_configurado": smtp_configurado(),
        "SMTP_HOST": bool(host),
        "SMTP_PORT": port,
        "SMTP_USER": bool(user),
        "SMTP_PASSWORD": bool(password),
        "SMTP_FROM": bool(remitente),
        "SMTP_SSL": ssl_mode in {"1", "true", "yes", "si"},
        "SMTP_USE_TLS": use_tls in {"1", "true", "yes", "si"},
        "FRONTEND_URL": obtener_frontend_url(),
    }


# ==========================================================
# PLANTILLA HTML DEL CORREO
# ==========================================================

_PLANTILLA_HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">
    <title>Recuperar contraseña - RefugiPet</title>
</head>

<body style="
    margin:0;
    padding:0;
    background:#f0f4f8;
    font-family:Arial,sans-serif;
">

<table width="100%" cellpadding="0" cellspacing="0"
       style="padding:32px 0;background:#f0f4f8;">
<tr>
<td align="center">

<table width="560" cellpadding="0" cellspacing="0"
       style="
         background:#ffffff;
         border-radius:12px;
         max-width:560px;
         width:100%;
       ">

<tr>
<td style="
    background:#126aaf;
    padding:30px;
    text-align:center;
">

<h1 style="color:#ffffff;margin:0;">
    🐾 RefugiPet
</h1>

<p style="color:#ffffff;">
    Plataforma de adopción de mascotas
</p>

</td>
</tr>

<tr>
<td style="padding:35px;">

<h2 style="color:#17324d;">
    Hola, {nombre_usuario}
</h2>

<p style="color:#4a5568;line-height:1.6;">
    Recibimos una solicitud para restablecer
    la contraseña de tu cuenta en RefugiPet.
</p>

<p style="color:#4a5568;line-height:1.6;">
    Haz clic en el siguiente botón para
    establecer una contraseña nueva.
</p>

<p style="color:#4a5568;">
    Este enlace es de un solo uso y tiene
    una duración de 30 minutos.
</p>

<div style="text-align:center;margin:32px 0;">

<a href="{enlace_recuperacion}"
   style="
     background:#126aaf;
     color:white;
     padding:15px 28px;
     border-radius:8px;
     text-decoration:none;
     font-weight:bold;
     display:inline-block;
   ">
   Restablecer contraseña
</a>

</div>

<p style="font-size:13px;color:#64748b;">
    Si el botón no funciona, copia este enlace:
</p>

<p style="font-size:12px;word-break:break-all;">
    <a href="{enlace_recuperacion}">
        {enlace_recuperacion}
    </a>
</p>

<div style="
    background:#eef6ff;
    padding:15px;
    border-radius:8px;
    margin-top:25px;
">

<p style="color:#31506b;font-size:13px;">
    🔒 Si no solicitaste este cambio,
    puedes ignorar este correo.
    Tu contraseña no se modificará.
</p>

</div>

</td>
</tr>

<tr>
<td style="
    background:#f8fafc;
    text-align:center;
    padding:20px;
">

<p style="color:#64748b;font-size:12px;">
    RefugiPet - Plataforma de adopción responsable
</p>

<p style="color:#64748b;font-size:12px;">
    Este es un correo automático.
    Por favor, no respondas.
</p>

</td>
</tr>

</table>
</td>
</tr>
</table>

</body>
</html>
"""


# ==========================================================
# ENVÍO DE CORREO DE RECUPERACIÓN
# ==========================================================

def enviar_correo_recuperacion(
    destinatario: str,
    nombre_usuario: str,
    enlace_recuperacion: str
) -> Tuple[bool, str]:

    if not smtp_configurado():
        return False, "SMTP no configurado correctamente"

    host = (os.getenv("SMTP_HOST") or "").strip()
    user = (os.getenv("SMTP_USER") or "").strip()
    password = (os.getenv("SMTP_PASSWORD") or "").strip()

    remitente = (
        os.getenv("SMTP_FROM") or user
    ).strip()

    try:
        port = int(os.getenv("SMTP_PORT", "587"))
    except ValueError:
        return False, "Puerto SMTP inválido"

    use_ssl = (
        os.getenv("SMTP_SSL", "false").strip().lower()
        in {"1", "true", "yes", "si"}
    )

    use_tls = (
        os.getenv("SMTP_USE_TLS", "true").strip().lower()
        in {"1", "true", "yes", "si"}
    )

    # Crear mensaje
    mensaje = MIMEMultipart("alternative")

    mensaje["Subject"] = (
        "RefugiPet - Recuperación de contraseña"
    )

    mensaje["From"] = remitente
    mensaje["To"] = destinatario

    # Versión de texto plano
    texto_plano = f"""
Hola, {nombre_usuario}.

Recibimos una solicitud para recuperar
tu contraseña de RefugiPet.

Utiliza el siguiente enlace:

{enlace_recuperacion}

El enlace es válido durante 30 minutos
y solo puede utilizarse una vez.

Si no solicitaste este cambio,
ignora este mensaje.

Equipo RefugiPet
"""

    # Escapar valores antes de insertarlos en HTML
    nombre_seguro = escape(nombre_usuario)
    enlace_seguro = escape(
        enlace_recuperacion,
        quote=True
    )

    html = _PLANTILLA_HTML.format(
        nombre_usuario=nombre_seguro,
        enlace_recuperacion=enlace_seguro
    )

    mensaje.attach(
        MIMEText(texto_plano, "plain", "utf-8")
    )

    mensaje.attach(
        MIMEText(html, "html", "utf-8")
    )

    # ======================================================
    # CONEXIÓN SMTP
    # ======================================================

    try:
        contexto = ssl.create_default_context()

        if use_ssl:
            with smtplib.SMTP_SSL(
                host,
                port,
                context=contexto,
                timeout=20
            ) as servidor:

                servidor.login(user, password)
                servidor.send_message(mensaje)

        else:
            with smtplib.SMTP(
                host,
                port,
                timeout=20
            ) as servidor:

                servidor.ehlo()

                if use_tls:
                    if not servidor.has_extn("starttls"):
                        return (
                            False,
                            "El servidor SMTP no admite STARTTLS"
                        )

                    servidor.starttls(context=contexto)
                    servidor.ehlo()

                servidor.login(user, password)
                servidor.send_message(mensaje)

        return True, "Correo enviado correctamente"

    # ======================================================
    # MANEJO DE ERRORES
    # ======================================================

    except smtplib.SMTPAuthenticationError as error:
        detalle = (
            error.smtp_error.decode(
                "utf-8",
                errors="replace"
            )
            if isinstance(error.smtp_error, bytes)
            else str(error.smtp_error)
        )

        # Solo en diagnóstico local: el mensaje del servidor
        # podría incluir datos de conexión o identificadores.
        print(f"Diagnóstico SMTP: código {error.smtp_code}")
        print(f"Motivo devuelto por el servidor: {detalle}")

        return (
            False,
            f"Autenticación SMTP rechazada. Código: {error.smtp_code}"
        )

    except smtplib.SMTPConnectError as error:
        return (
            False,
            f"No fue posible conectar al servidor SMTP. "
            f"Código: {error.smtp_code}"
        )

    except smtplib.SMTPRecipientsRefused:
        return (
            False,
            "El servidor SMTP rechazó al destinatario"
        )

    except smtplib.SMTPSenderRefused as error:
        return (
            False,
            f"El remitente fue rechazado. "
            f"Código: {error.smtp_code}"
        )

    except smtplib.SMTPResponseException as error:
        return (
            False,
            f"Error SMTP. Código: {error.smtp_code}"
        )

    except (TimeoutError, OSError):
        return (
            False,
            "Error de conexión o tiempo de espera SMTP"
        )

    except Exception as error:
        return (
            False,
            f"Error inesperado: {type(error).__name__}"
        )
