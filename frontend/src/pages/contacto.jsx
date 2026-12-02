import { useEffect, useRef, useState } from "react";
import Navbar from "../components/Navbar";
import Footer from "../components/Footer";
import { apiFetch, obtenerUsuarioLocal } from "../services/api";
import {
  CONTACTO_INSTITUCIONAL,
  formatearErrorConexionContacto,
  validarMensajeContacto,
} from "../constants/contactoInfo";
import "../contacto.css";

function Contacto() {
  const [formulario, setFormulario] = useState({
    nombre: "",
    correo: "",
    asunto: "",
    mensaje: "",
  });

  const [erroresCampo, setErroresCampo] = useState({});
  const [mensajeEnviado, setMensajeEnviado] = useState(null);
  const [enviando, setEnviando] = useState(false);
  const [errorContacto, setErrorContacto] = useState("");
  const enviandoRef = useRef(false);

  useEffect(() => {
    const usuario = obtenerUsuarioLocal();
    if (usuario) {
      setFormulario((prev) => ({
        ...prev,
        nombre: prev.nombre || usuario.nombre || "",
        correo: prev.correo || usuario.correo || "",
      }));
    }
  }, []);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormulario((prev) => ({
      ...prev,
      [name]: value,
    }));
    if (erroresCampo[name]) {
      setErroresCampo((prev) => {
        const copia = { ...prev };
        delete copia[name];
        return copia;
      });
    }
    setMensajeEnviado(null);
    setErrorContacto("");
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (enviandoRef.current) return;

    const errores = validarMensajeContacto(formulario);
    if (Object.keys(errores).length > 0) {
      setErroresCampo(errores);
      setErrorContacto("Por favor corrige los campos señalados antes de enviar.");
      return;
    }

    enviandoRef.current = true;
    setEnviando(true);
    setErroresCampo({});
    setErrorContacto("");
    setMensajeEnviado(null);

    try {
      const creado = await apiFetch("/contactos/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          nombre: formulario.nombre.trim(),
          correo: formulario.correo.trim().toLowerCase(),
          asunto: formulario.asunto.trim(),
          mensaje: formulario.mensaje.trim(),
        }),
      });

      setMensajeEnviado({
        id: creado?.id,
        asunto: creado?.asunto || formulario.asunto.trim(),
        correo: creado?.correo || formulario.correo.trim().toLowerCase(),
      });
      setFormulario((prev) => ({
        ...prev,
        asunto: "",
        mensaje: "",
      }));
    } catch (err) {
      setErrorContacto(formatearErrorConexionContacto(err));
    } finally {
      setEnviando(false);
      enviandoRef.current = false;
    }
  };

  return (
    <div className="contacto-page-container">
      <Navbar variant="app" />

      <main className="contacto-main-content">
        <section className="contacto-hero-banner">
          <div className="container">
            <span className="contacto-badge">📩 CONTÁCTANOS</span>
            <h1>
              Estamos para <span>ayudarte</span>
            </h1>
            <p>
              ¿Tienes preguntas sobre perros o gatos en adopción, deseas colaborar con nuestros refugios o conocer más del proceso? Escríbenos.
            </p>
          </div>
        </section>

        <section className="container contacto-content-grid">
          {/* INFO SIDEBAR */}
          <div className="contacto-info-card">
            <h2>Información de contacto</h2>
            <p className="contacto-info-desc">
              Comunícate directamente con el equipo de RefugiPet en {CONTACTO_INSTITUCIONAL.ubicacion}.
            </p>

            <div className="contacto-details-list">
              <div className="detail-item">
                <span className="detail-icon">📍</span>
                <div>
                  <strong>Ubicación</strong>
                  <p>{CONTACTO_INSTITUCIONAL.ubicacion}</p>
                </div>
              </div>

              <div className="detail-item">
                <span className="detail-icon">🏠</span>
                <div>
                  <strong>Dirección de referencia</strong>
                  <p>{CONTACTO_INSTITUCIONAL.direccion}</p>
                </div>
              </div>

              <div className="detail-item">
                <span className="detail-icon">✉️</span>
                <div>
                  <strong>Correo electrónico</strong>
                  <p>
                    <a
                      href={CONTACTO_INSTITUCIONAL.mailtoHref}
                      className="contacto-link"
                    >
                      {CONTACTO_INSTITUCIONAL.correo}
                    </a>
                  </p>
                </div>
              </div>

              <div className="detail-item">
                <span className="detail-icon">📞</span>
                <div>
                  <strong>Teléfono / WhatsApp</strong>
                  <p>
                    <a
                      href={CONTACTO_INSTITUCIONAL.telHref}
                      className="contacto-link"
                    >
                      {CONTACTO_INSTITUCIONAL.telefono}
                    </a>
                  </p>
                  <a
                    href={CONTACTO_INSTITUCIONAL.whatsappHref}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="btn-whatsapp-contacto"
                  >
                    💬 Chatear por WhatsApp
                  </a>
                </div>
              </div>

              <div className="detail-item">
                <span className="detail-icon">🕒</span>
                <div>
                  <strong>Horario de atención</strong>
                  <p>{CONTACTO_INSTITUCIONAL.horario}</p>
                </div>
              </div>
            </div>
          </div>

          {/* FORM CONTAINER */}
          <div className="contacto-form-card">
            <h2>Envíanos un mensaje</h2>
            <p className="form-subtitle">
              Los campos con <span className="required-star">*</span> son obligatorios. Tu mensaje quedará registrado para nuestro equipo administrativo.
            </p>

            <form onSubmit={handleSubmit} className="contacto-form-modern" noValidate>
              <div className="form-row-2">
                <div className="form-group">
                  <label htmlFor="nombre">
                    Nombre completo <span className="required-star">*</span>
                  </label>
                  <input
                    type="text"
                    id="nombre"
                    name="nombre"
                    placeholder="Escribe tu nombre completo"
                    value={formulario.nombre}
                    onChange={handleChange}
                    maxLength={100}
                    className={erroresCampo.nombre ? "input-error" : ""}
                    disabled={enviando}
                    required
                  />
                  {erroresCampo.nombre && (
                    <span className="field-error-text">{erroresCampo.nombre}</span>
                  )}
                </div>

                <div className="form-group">
                  <label htmlFor="correo">
                    Correo electrónico <span className="required-star">*</span>
                  </label>
                  <input
                    type="email"
                    id="correo"
                    name="correo"
                    placeholder="ejemplo@correo.com"
                    value={formulario.correo}
                    onChange={handleChange}
                    maxLength={150}
                    className={erroresCampo.correo ? "input-error" : ""}
                    disabled={enviando}
                    required
                  />
                  {erroresCampo.correo && (
                    <span className="field-error-text">{erroresCampo.correo}</span>
                  )}
                </div>
              </div>

              <div className="form-group">
                <label htmlFor="asunto">
                  Asunto <span className="required-star">*</span>
                </label>
                <input
                  type="text"
                  id="asunto"
                  name="asunto"
                  placeholder="Ej: Consulta sobre adopción, voluntariado o refugios"
                  value={formulario.asunto}
                  onChange={handleChange}
                  maxLength={200}
                  className={erroresCampo.asunto ? "input-error" : ""}
                  disabled={enviando}
                  required
                />
                {erroresCampo.asunto && (
                  <span className="field-error-text">{erroresCampo.asunto}</span>
                )}
              </div>

              <div className="form-group">
                <div className="label-with-counter">
                  <label htmlFor="mensaje">
                    Mensaje <span className="required-star">*</span>
                  </label>
                  <span className="char-counter">
                    {formulario.mensaje.length}/3000
                  </span>
                </div>
                <textarea
                  id="mensaje"
                  name="mensaje"
                  placeholder="Escribe tu mensaje o consulta detallada (mínimo 10 caracteres)..."
                  rows="5"
                  value={formulario.mensaje}
                  onChange={handleChange}
                  maxLength={3000}
                  className={erroresCampo.mensaje ? "input-error" : ""}
                  disabled={enviando}
                  required
                ></textarea>
                {erroresCampo.mensaje && (
                  <span className="field-error-text">{erroresCampo.mensaje}</span>
                )}
              </div>

              <button
                type="submit"
                className="btn-enviar-contacto"
                disabled={enviando}
              >
                {enviando ? "Enviando mensaje..." : "Enviar mensaje"}
              </button>

              {errorContacto && (
                <div className="contacto-error-alert" role="alert">
                  ⚠️ {errorContacto}
                </div>
              )}

              {mensajeEnviado && (
                <div className="contacto-success-alert" role="status">
                  <strong>
                    ✅ ¡Mensaje enviado correctamente
                    {mensajeEnviado.id ? ` (Radicado #${mensajeEnviado.id})` : ""}!
                  </strong>
                  <p>
                    Recibimos tu consulta sobre <em>&ldquo;{mensajeEnviado.asunto}&rdquo;</em>. Te responderemos pronto al correo{" "}
                    <strong>{mensajeEnviado.correo}</strong>.
                  </p>
                </div>
              )}
            </form>
          </div>
        </section>
      </main>

      <Footer />
    </div>
  );
}

export default Contacto;
