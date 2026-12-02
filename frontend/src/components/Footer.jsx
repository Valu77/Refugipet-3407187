import React from "react";
import { Link } from "react-router-dom";
import logo from "../assets/logo.png";
import { CONTACTO_INSTITUCIONAL } from "../constants/contactoInfo";
import "./layout.css";

function Footer() {
  const currentYear = new Date().getFullYear();

  return (
    <footer className="site-footer">
      <div className="footer-container">
        <div className="footer-brand-column">
          <div className="footer-logo">
            <img src={logo} alt="RefugiPet Logo" />
            <span className="footer-title">RefugiPet</span>
          </div>
          <p className="footer-slogan">
            Juntos construimos un hogar para cada mascota. Promovemos la adopción responsable de perros y gatos y el bienestar animal.
          </p>
        </div>

        <div className="footer-links-column">
          <h4 className="footer-heading">Navegación</h4>
          <ul className="footer-links">
            <li>
              <Link to="/principal">Inicio</Link>
            </li>
            <li>
              <Link to="/adopcion">Mascotas en adopción</Link>
            </li>
            <li>
              <Link to="/contacto">Contacto</Link>
            </li>
          </ul>
        </div>

        <div className="footer-info-column">
          <h4 className="footer-heading">Contacto & Ayuda</h4>
          <p className="footer-info-item">
            📍 {CONTACTO_INSTITUCIONAL.ubicacion}
          </p>
          <p className="footer-info-item">
            🏠 {CONTACTO_INSTITUCIONAL.direccion}
          </p>
          <p className="footer-info-item">
            ✉️{" "}
            <a href={CONTACTO_INSTITUCIONAL.mailtoHref} className="footer-contact-link">
              {CONTACTO_INSTITUCIONAL.correo}
            </a>
          </p>
          <p className="footer-info-item">
            📞{" "}
            <a href={CONTACTO_INSTITUCIONAL.telHref} className="footer-contact-link">
              {CONTACTO_INSTITUCIONAL.telefono}
            </a>
            {" · "}
            <a
              href={CONTACTO_INSTITUCIONAL.whatsappHref}
              target="_blank"
              rel="noopener noreferrer"
              className="footer-whatsapp-link"
            >
              WhatsApp
            </a>
          </p>
        </div>
      </div>

      <div className="footer-bottom">
        <div className="footer-bottom-container">
          <p>© {currentYear} RefugiPet · {CONTACTO_INSTITUCIONAL.ubicacion} - Todos los derechos reservados</p>
        </div>
      </div>
    </footer>
  );
}

export default Footer;
