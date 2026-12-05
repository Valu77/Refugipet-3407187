
import React, { useRef, useState } from "react";
import { Link } from "react-router-dom";

import Navbar from "../components/Navbar";
import Footer from "../components/Footer";
import { apiFetch } from "../services/api";

import {
  CONTACTO_INSTITUCIONAL,
  formatearErrorConexionContacto,
  validarMensajeContacto,
} from "../constants/contactoInfo";

import "../ini.css";

import carru1 from "../assets/carrusel/carru1.png";
import carru2 from "../assets/carrusel/carru2 (2).png";
import carru3 from "../assets/carrusel/carru3 (2).png";

function Inicio() {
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

  // ==========================================
  // MANEJO DEL FORMULARIO
  // ==========================================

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

  // ==========================================
  // ENVIAR MENSAJE DE CONTACTO
  // ==========================================

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (enviandoRef.current) return;

    const errores = validarMensajeContacto(formulario);

    if (Object.keys(errores).length > 0) {
      setErroresCampo(errores);
      setErrorContacto(
        "Por favor revisa los campos señalados antes de enviar."
      );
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
      });

      setFormulario({
        nombre: "",
        correo: "",
        asunto: "",
        mensaje: "",
      });
    } catch (err) {
      setErrorContacto(formatearErrorConexionContacto(err));
    } finally {
      setEnviando(false);
      enviandoRef.current = false;
    }
  };

  // ==========================================
  // PASOS DEL PROCESO DE ADOPCIÓN
  // ==========================================

  const pasosAdopcion = [
    {
      numero: "01",
      icono: "🐾",
      titulo: "Explora las mascotas",
      descripcion:
        "Conoce las mascotas disponibles en RefugiPet y encuentra la que más se adapte a tu hogar.",
    },
    {
      numero: "02",
      icono: "👤",
      titulo: "Regístrate o inicia sesión",
      descripcion:
        "Crea una cuenta o ingresa con tus datos para acceder al proceso de adopción.",
    },
    {
      numero: "03",
      icono: "📝",
      titulo: "Envía tu solicitud",
      descripcion:
        "Selecciona la mascota que deseas adoptar y completa el formulario con la información solicitada.",
    },
    {
      numero: "04",
      icono: "🔎",
      titulo: "Espera la revisión",
      descripcion:
        "El administrador revisará la información de tu solicitud para determinar si puede ser aprobada.",
    },
    {
      numero: "05",
      icono: "✅",
      titulo: "Consulta el resultado",
      descripcion:
        "Revisa el estado de tu solicitud y conoce si fue aprobada o rechazada.",
    },
  ];

  // ==========================================
  // INTERFAZ PRINCIPAL
  // ==========================================

  return (
    <div className="landing-page-container">
      <Navbar variant="public" />

      <main className="landing-main">

        {/* =====================================
            SECCIÓN PRINCIPAL
        ===================================== */}

        <section className="hero-landing">
          <div className="container hero-landing-grid">

            <div className="hero-landing-text">
              <span className="hero-badge">
                🐾 ADOPCIÓN RESPONSABLE
              </span>

              <h1 className="hero-landing-title">
                Encuentra a tu nuevo{" "}
                <span>mejor amigo</span>
              </h1>

              <p className="hero-landing-desc">
                Miles de animales abandonados o rescatados
                están esperando una oportunidad para llenar
                tu vida de alegría, compañía y amor
                incondicional.
              </p>

              <div className="hero-landing-cta">
                <Link
                  to="/iniciosesion"
                  className="btn-hero-primary"
                >
                  Encontrar mi mascota
                </Link>

                <a
                  href="#proceso-adopcion"
                  className="btn-hero-secondary"
                >
                  Conoce el proceso
                </a>
              </div>
            </div>

            <div className="hero-landing-gallery">
              <div className="hero-image-card card-main">
                <img
                  src={carru1}
                  alt="Mascota buscando hogar"
                />
              </div>

              <div className="hero-image-card card-sub1">
                <img
                  src={carru2}
                  alt="Gatito en adopción"
                />
              </div>

              <div className="hero-image-card card-sub2">
                <img
                  src={carru3}
                  alt="Perrito feliz"
                />
              </div>
            </div>

          </div>
        </section>

        {/* =====================================
            QUIÉNES SOMOS
        ===================================== */}

        <section className="nosotros-section">
          <div className="container">

            <div className="section-header center">
              <h2>¿Quiénes Somos?</h2>

              <p>
                RefugiPet es una plataforma dedicada
                a conectar mascotas que necesitan un hogar
                con familias amorosas y responsables.
              </p>
            </div>

            <div className="about-cards-grid">

              <div className="about-card">
                <div className="about-icon">❤️</div>

                <h3>Rescate y Cuidado</h3>

                <p>
                  Promovemos el rescate, vacunación
                  y protección integral de perros
                  y gatos en situación de vulnerabilidad.
                </p>
              </div>

              <div className="about-card">
                <div className="about-icon">🏠</div>

                <h3>Hogares Seguros</h3>

                <p>
                  Buscamos que las mascotas lleguen
                  a hogares responsables mediante
                  la revisión de las solicitudes
                  de adopción.
                </p>
              </div>

              <div className="about-card">
                <div className="about-icon">🤝</div>

                <h3>Comunidad Responsable</h3>

                <p>
                  Fomentamos la tenencia responsable
                  y concientizamos sobre la esterilización
                  y el cuidado animal.
                </p>
              </div>

            </div>
          </div>
        </section>

        {/* =====================================
            NUEVA SECCIÓN: CÓMO ADOPTAR
        ===================================== */}

        <section
          id="proceso-adopcion"
          className="beneficios-section"
          style={{
            scrollMarginTop: "100px",
            paddingTop: "65px",
            paddingBottom: "70px",
          }}
        >
          <div className="container">

            <div className="section-header center">
              <h2>🐾 ¿Cómo adoptar en RefugiPet?</h2>

              <p>
                Adoptar es muy sencillo. Conoce los pasos
                para encontrar a tu nuevo compañero.
              </p>
            </div>

            <div
              style={{
                display: "grid",
                gridTemplateColumns:
                  "repeat(auto-fit, minmax(min(100%, 240px), 1fr))",
                gap: "22px",
                marginTop: "35px",
              }}
            >
              {pasosAdopcion.map((paso) => (
                <div
                  key={paso.numero}
                  className="beneficio-card"
                  style={{
                    background: "#ffffff",
                    border: "1px solid #e2e8f0",
                    borderRadius: "18px",
                    padding: "28px",
                    boxShadow:
                      "0 5px 18px rgba(0,0,0,0.05)",
                    height: "100%",
                    boxSizing: "border-box",
                  }}
                >
                  <div
                    style={{
                      display: "flex",
                      alignItems: "center",
                      justifyContent: "space-between",
                      marginBottom: "18px",
                    }}
                  >
                    <span
                      style={{
                        fontSize: "30px",
                      }}
                    >
                      {paso.icono}
                    </span>

                    <span
                      style={{
                        fontSize: "25px",
                        fontWeight: "bold",
                        color: "#0875b9",
                      }}
                    >
                      {paso.numero}
                    </span>
                  </div>

                  <h3
                    style={{
                      marginBottom: "12px",
                      color: "#17324d",
                    }}
                  >
                    {paso.titulo}
                  </h3>

                  <p
                    style={{
                      color: "#64748b",
                      lineHeight: "1.6",
                    }}
                  >
                    {paso.descripcion}
                  </p>
                </div>
              ))}
            </div>

            <div
              style={{
                textAlign: "center",
                marginTop: "40px",
              }}
            >
              <Link
                to="/iniciosesion"
                className="btn-hero-primary"
                style={{
                  display: "inline-block",
                  textDecoration: "none",
                }}
              >
                Comenzar mi adopción
              </Link>
            </div>

          </div>
        </section>

        {/* =====================================
            POR QUÉ ADOPTAR
        ===================================== */}

        <section
          className="beneficios-section"
          id="beneficios"
        >
          <div className="container">

            <div className="section-header center">
              <h2>¿Por qué adoptar?</h2>

              <p>
                Descubre el impacto de transformar
                una vida a través de la adopción
              </p>
            </div>

            <div className="beneficios-grid">

              <div className="beneficio-card">
                <div className="beneficio-icon">
                  🐶
                </div>

                <h3>Salvas una vida</h3>

                <p>
                  Le das una segunda oportunidad
                  a una mascota que ha sufrido
                  abandono o desprotección.
                </p>
              </div>

              <div className="beneficio-card highlight">
                <div className="beneficio-icon">
                  💖
                </div>

                <h3>Amor Incondicional</h3>

                <p>
                  Una mascota adoptada puede convertirse
                  en un miembro leal de tu familia
                  y brindarte compañía y cariño.
                </p>
              </div>

              <div className="beneficio-card">
                <div className="beneficio-icon">
                  🌱
                </div>

                <h3>Combates la sobrepoblación</h3>

                <p>
                  Contribuyes a reducir el abandono
                  animal y promueves la adopción
                  responsable de mascotas.
                </p>
              </div>

            </div>
          </div>
        </section>

        {/* =====================================
            CONTACTO
        ===================================== */}

        <section className="contacto-landing-section">
          <div className="container">

            <div className="contacto-card-wrapper">

              {/* INFORMACIÓN DE CONTACTO */}

              <div className="contacto-info-side">

                <h2>
                  ¿Tienes dudas o comentarios?
                </h2>

                <p>
                  Escríbenos y nuestro equipo
                  te asesorará en todo lo referente
                  al proceso de adopción, voluntariado
                  o vinculación de refugios.
                </p>

                <div className="landing-contact-list">

                  <div className="landing-contact-item">
                    <span>📍</span>

                    <div>
                      <strong>
                        {CONTACTO_INSTITUCIONAL.ubicacion}
                      </strong>

                      <span>
                        {CONTACTO_INSTITUCIONAL.direccion}
                      </span>
                    </div>
                  </div>

                  <div className="landing-contact-item">
                    <span>✉️</span>

                    <div>
                      <strong>
                        Correo electrónico
                      </strong>

                      <a
                        href={
                          CONTACTO_INSTITUCIONAL.mailtoHref
                        }
                      >
                        {CONTACTO_INSTITUCIONAL.correo}
                      </a>
                    </div>
                  </div>

                  <div className="landing-contact-item">
                    <span>📞</span>

                    <div>
                      <strong>
                        Teléfono y WhatsApp
                      </strong>

                      <div className="landing-contact-links">
                        <a
                          href={
                            CONTACTO_INSTITUCIONAL.telHref
                          }
                        >
                          {CONTACTO_INSTITUCIONAL.telefono}
                        </a>

                        <span>·</span>

                        <a
                          href={
                            CONTACTO_INSTITUCIONAL.whatsappHref
                          }
                          target="_blank"
                          rel="noopener noreferrer"
                          className="landing-wa-pill"
                        >
                          💬 WhatsApp
                        </a>
                      </div>
                    </div>
                  </div>

                </div>

                <div className="contacto-badge">
                  <span>
                    ✨ Respuestas en menos de 24 horas
                  </span>
                </div>
              </div>

              {/* FORMULARIO DE CONTACTO */}

              <div className="contacto-form-side">

                <form
                  onSubmit={handleSubmit}
                  className="landing-form"
                  noValidate
                >

                  {/* NOMBRE */}

                  <div className="form-group">
                    <label htmlFor="nombre">
                      Nombre completo
                    </label>

                    <input
                      type="text"
                      id="nombre"
                      name="nombre"
                      placeholder="Tu nombre completo"
                      value={formulario.nombre}
                      onChange={handleChange}
                      maxLength={100}
                      disabled={enviando}
                      required
                    />

                    {erroresCampo.nombre && (
                      <span className="landing-field-error">
                        {erroresCampo.nombre}
                      </span>
                    )}
                  </div>

                  {/* CORREO */}

                  <div className="form-group">
                    <label htmlFor="correo">
                      Correo electrónico
                    </label>

                    <input
                      type="email"
                      id="correo"
                      name="correo"
                      placeholder="ejemplo@correo.com"
                      value={formulario.correo}
                      onChange={handleChange}
                      maxLength={150}
                      disabled={enviando}
                      required
                    />

                    {erroresCampo.correo && (
                      <span className="landing-field-error">
                        {erroresCampo.correo}
                      </span>
                    )}
                  </div>

                  {/* ASUNTO */}

                  <div className="form-group">
                    <label htmlFor="asunto">
                      Asunto
                    </label>

                    <input
                      type="text"
                      id="asunto"
                      name="asunto"
                      placeholder="¿Sobre qué tema nos escribes?"
                      value={formulario.asunto}
                      onChange={handleChange}
                      maxLength={200}
                      disabled={enviando}
                      required
                    />

                    {erroresCampo.asunto && (
                      <span className="landing-field-error">
                        {erroresCampo.asunto}
                      </span>
                    )}
                  </div>

                  {/* MENSAJE */}

                  <div className="form-group">
                    <label htmlFor="mensaje">
                      Mensaje
                    </label>

                    <textarea
                      id="mensaje"
                      name="mensaje"
                      placeholder="Escribe tu mensaje aquí (mínimo 10 caracteres)..."
                      rows={4}
                      value={formulario.mensaje}
                      onChange={handleChange}
                      maxLength={3000}
                      disabled={enviando}
                      required
                    />

                    {erroresCampo.mensaje && (
                      <span className="landing-field-error">
                        {erroresCampo.mensaje}
                      </span>
                    )}
                  </div>

                  {/* BOTÓN */}

                  <button
                    type="submit"
                    className="btn-submit-landing"
                    disabled={enviando}
                  >
                    {enviando
                      ? "Enviando..."
                      : "Enviar Mensaje"}
                  </button>

                  {/* ERROR DE CONTACTO */}

                  {errorContacto && (
                    <div
                      className="landing-error-banner"
                      role="alert"
                    >
                      ⚠️ {errorContacto}
                    </div>
                  )}

                  {/* MENSAJE EXITOSO */}

                  {mensajeEnviado && (
                    <div
                      className="form-success-banner"
                      role="status"
                    >
                      ✅ ¡Gracias! Tu mensaje{" "}
                      {mensajeEnviado.id
                        ? `(#${mensajeEnviado.id})`
                        : ""}{" "}
                      sobre{" "}
                      <strong>
                        &ldquo;{mensajeEnviado.asunto}&rdquo;
                      </strong>{" "}
                      fue enviado correctamente.
                    </div>
                  )}

                </form>
              </div>

            </div>
          </div>
        </section>

      </main>

      <Footer />
    </div>
  );
}

export default Inicio;
