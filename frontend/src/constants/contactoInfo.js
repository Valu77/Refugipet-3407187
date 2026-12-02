export const CONTACTO_INSTITUCIONAL = {
  correo: "refugipet123@gmail.com",
  mailtoHref: "mailto:refugipet123@gmail.com",
  telefono: "3236648259",
  telefonoLegible: "323 664 8259",
  telHref: "tel:+573236648259",
  whatsappHref:
    "https://wa.me/573236648259?text=Hola%20RefugiPet,%20me%20gustar%C3%ADa%20recibir%20informaci%C3%B3n.",
  ubicacion: "Bogotá D. C., Colombia",
  direccion: "Calle 72 # 10-34, Bogotá D. C.",
  horario: "Lunes a Sábado: 8:00 AM - 6:00 PM",
};

const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

export function validarMensajeContacto({ nombre, correo, asunto, mensaje }) {
  const errores = {};

  const nombreLimpio = (nombre || "").trim();
  const correoLimpio = (correo || "").trim();
  const asuntoLimpio = (asunto || "").trim();
  const mensajeLimpio = (mensaje || "").trim();

  if (nombreLimpio.length < 2) {
    errores.nombre = "Ingresa tu nombre completo (mínimo 2 caracteres).";
  } else if (nombreLimpio.length > 100) {
    errores.nombre = "El nombre no puede superar los 100 caracteres.";
  }

  if (!EMAIL_REGEX.test(correoLimpio)) {
    errores.correo = "Ingresa un correo electrónico válido.";
  }

  if (asuntoLimpio.length < 3) {
    errores.asunto = "Indica un asunto claro (mínimo 3 caracteres).";
  } else if (asuntoLimpio.length > 200) {
    errores.asunto = "El asunto no puede superar los 200 caracteres.";
  }

  if (mensajeLimpio.length < 10) {
    errores.mensaje = "Escribe un mensaje de al menos 10 caracteres.";
  } else if (mensajeLimpio.length > 3000) {
    errores.mensaje = "El mensaje no puede superar los 3000 caracteres.";
  }

  return errores;
}

export function formatearErrorConexionContacto(err) {
  if (!err) return "No se pudo completar el envío. Intenta nuevamente.";
  const msg = String(err.message || "");
  if (
    err.name === "TypeError" ||
    msg.includes("Failed to fetch") ||
    msg.includes("NetworkError")
  ) {
    return "No se pudo conectar con el servidor de RefugiPet. Verifica tu conexión o intenta en unos segundos.";
  }
  return msg || "Ocurrió un problema inesperado al enviar tu mensaje.";
}
