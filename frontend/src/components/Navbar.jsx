
import React, { useState, useEffect } from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import logo from "../assets/logo.png";
import NotificacionesCampana from "./NotificacionesCampana";
import { obtenerUsuarioLocal } from "../services/api";
import "./layout.css";

const ANCHO_MENU_MOVIL = 1280;

function Navbar({ variant = "app" }) {
  const [menuAbierto, setMenuAbierto] = useState(false);
  const location = useLocation();
  const navigate = useNavigate();

  const cerrarMenu = () => setMenuAbierto(false);
  const toggleMenu = () => setMenuAbierto((anterior) => !anterior);

  useEffect(() => {
    setMenuAbierto(false);
  }, [location.pathname]);

  useEffect(() => {
    const handleResize = () => {
      if (window.innerWidth > ANCHO_MENU_MOVIL) {
        setMenuAbierto(false);
      }
    };

    window.addEventListener("resize", handleResize);

    return () => window.removeEventListener("resize", handleResize);
  }, []);

  useEffect(() => {
    if (!menuAbierto) return undefined;

    const cerrarConEscape = (evento) => {
      if (evento.key === "Escape") cerrarMenu();
    };

    window.addEventListener("keydown", cerrarConEscape);

    return () => window.removeEventListener("keydown", cerrarConEscape);
  }, [menuAbierto]);

  const cerrarSesion = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("usuario");
    cerrarMenu();
    navigate("/");
  };

  const isPublic = variant === "public";
  const usuario = obtenerUsuarioLocal();

  const estaAutenticado = Boolean(
    localStorage.getItem("token") && usuario
  );

  const esAdmin = estaAutenticado && usuario.rol === "admin";
  const esRefugio = estaAutenticado && usuario.rol === "refugio";
  const esAdoptante = estaAutenticado && usuario.rol === "usuario";

  const claseEnlace = (ruta, extra = "") =>
    `nav-link ${extra} ${
      location.pathname === ruta ? "active" : ""
    }`.trim();

  return (
    <header className="site-header">
      <div className="header-container">
        {/* LOGO */}
        <Link
          to={isPublic ? "/" : "/principal"}
          className="brand-logo"
          onClick={cerrarMenu}
        >
          <img
            src={logo}
            alt="Logo de RefugiPet"
            className="logo-img"
          />

          <div className="brand-info">
            <span className="brand-title">RefugiPet</span>
            <span className="brand-slogan">
              Juntos construimos un hogar para cada mascota
            </span>
          </div>
        </Link>

        {/* BOTÓN HAMBURGUESA */}
        <button
          type="button"
          className={`mobile-menu-btn ${
            menuAbierto ? "open" : ""
          }`}
          onClick={toggleMenu}
          aria-label={
            menuAbierto
              ? "Cerrar menú de navegación"
              : "Abrir menú de navegación"
          }
          aria-expanded={menuAbierto}
          aria-controls="refugipet-nav-menu"
        >
          <span className="hamburger-line" />
          <span className="hamburger-line" />
          <span className="hamburger-line" />
        </button>

        {/* NAVEGACIÓN */}
        <nav
          id="refugipet-nav-menu"
          className={`nav-menu ${
            menuAbierto ? "mobile-active" : ""
          }`}
          aria-label="Navegación principal"
        >
          {!isPublic ? (
            <>
              <Link
                to="/principal"
                className={claseEnlace("/principal")}
                onClick={cerrarMenu}
              >
                Inicio
              </Link>

              <Link
                to="/adopcion"
                className={claseEnlace("/adopcion")}
                onClick={cerrarMenu}
              >
                Mascotas
              </Link>

              <Link
                to="/contacto"
                className={claseEnlace("/contacto")}
                onClick={cerrarMenu}
              >
                Contacto
              </Link>

              {/* USUARIO */}
              {esAdoptante && (
                <>
                  <Link
                    to="/favoritos"
                    className={claseEnlace("/favoritos")}
                    onClick={cerrarMenu}
                  >
                    Favoritos
                  </Link>

                  <Link
                    to="/mis-solicitudes"
                    className={claseEnlace("/mis-solicitudes")}
                    onClick={cerrarMenu}
                  >
                    Mis solicitudes
                  </Link>

                  <Link
                    to="/perfil"
                    className={claseEnlace("/perfil")}
                    onClick={cerrarMenu}
                  >
                    Mi perfil
                  </Link>
                </>
              )}

              {/* ADMINISTRADOR */}
              {esAdmin && (
                <Link
                  to="/admin"
                  className={claseEnlace(
                    "/admin",
                    "nav-link-admin"
                  )}
                  onClick={cerrarMenu}
                >
                  <span className="admin-badge-dot" />
                  Panel Admin
                </Link>
              )}

              {/* REFUGIO */}
              {esRefugio && (
                <Link
                  to="/refugio"
                  className={claseEnlace(
                    "/refugio",
                    "nav-link-admin"
                  )}
                  onClick={cerrarMenu}
                >
                  <span
                    className="admin-badge-dot"
                    style={{ backgroundColor: "#10B981" }}
                  />
                  Mi Refugio
                </Link>
              )}

              {/* NOTIFICACIONES */}
              {estaAutenticado && <NotificacionesCampana />}

              {/* INICIO Y CIERRE DE SESIÓN */}
              {estaAutenticado ? (
                <button
                  type="button"
                  className="nav-btn-logout"
                  onClick={cerrarSesion}
                >
                  Cerrar Sesión
                </button>
              ) : (
                <Link
                  to="/iniciosesion"
                  className="nav-btn-primary"
                  onClick={cerrarMenu}
                >
                  Iniciar Sesión
                </Link>
              )}
            </>
          ) : (
            <>
              <Link
                to="/adopcion"
                className={claseEnlace("/adopcion")}
                onClick={cerrarMenu}
              >
                Adopción
              </Link>

              <Link
                to="/iniciosesion"
                className="nav-btn-secondary"
                onClick={cerrarMenu}
              >
                Iniciar Sesión
              </Link>

              <Link
                to="/registrar"
                className="nav-btn-primary"
                onClick={cerrarMenu}
              >
                Registrarse
              </Link>
            </>
          )}
        </nav>
      </div>

      {/* FONDO DEL MENÚ MÓVIL */}
      {menuAbierto && (
        <div
          className="nav-backdrop"
          onClick={cerrarMenu}
          aria-hidden="true"
        />
      )}
    </header>
  );
}

export default Navbar;
