
"""Pruebas unitarias del módulo de contactos de RefugiPet."""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from fastapi import HTTPException

from app.routers import contactos as modulo


# ==========================================
# DATOS DE PRUEBA
# ==========================================

@pytest.fixture
def db():
    return MagicMock()


@pytest.fixture
def admin():
    return SimpleNamespace(id=7, rol="admin")


@pytest.fixture
def contacto():
    return SimpleNamespace(
        id=10,
        nombre="Ana",
        correo="ana@example.com",
        asunto="Adopción",
        mensaje="Quiero información",
        estado="No leído",
        archivado=False,
        leido_en=None,
        respuesta_admin=None,
        respondido_en=None,
        respondido_por=None,
    )


@pytest.fixture
def buscar_contacto(db, contacto):
    db.query.return_value.filter.return_value.first.return_value = contacto
    return contacto


# ==========================================
# CREAR CONTACTOS
# ==========================================

def test_crear_contacto_normaliza_guarda_y_notifica(
    db, monkeypatch
):
    enviar_aviso = MagicMock()

    monkeypatch.setattr(
        modulo,
        "notificar_admins",
        enviar_aviso
    )

    monkeypatch.setattr(
        modulo.contacto_rate_limiter,
        "check_rate_limit",
        MagicMock()
    )

    monkeypatch.setattr(
        modulo.contacto_rate_limiter,
        "record_failed_attempt",
        MagicMock()
    )

    consulta = db.query.return_value
    consulta.filter.return_value.order_by.return_value \
        .first.return_value = None

    datos = SimpleNamespace(
        nombre="  Ana  ",
        correo="  ANA@EXAMPLE.COM ",
        asunto=" ",
        mensaje="  Hola  "
    )

    request = SimpleNamespace(
        client=SimpleNamespace(host="127.0.0.1")
    )

    resultado = modulo.crear_contacto(
        datos,
        request,
        db
    )

    assert resultado.nombre == "Ana"
    assert resultado.correo == "ana@example.com"
    assert resultado.asunto == "Consulta general"
    assert resultado.mensaje == "Hola"
    assert resultado.estado == "No leído"
    assert resultado.archivado is False

    db.add.assert_called_once_with(resultado)
    db.flush.assert_called_once()
    db.commit.assert_called_once()
    db.refresh.assert_called_once_with(resultado)

    enviar_aviso.assert_called_once()


def test_crear_contacto_duplicado_no_vuelve_a_guardar(
    db, contacto
):
    consulta = db.query.return_value

    consulta.filter.return_value.order_by.return_value \
        .first.return_value = contacto

    datos = SimpleNamespace(
        nombre="Ana",
        correo="ana@example.com",
        asunto="Hola",
        mensaje="Hola"
    )

    request = SimpleNamespace(client=None)

    resultado = modulo.crear_contacto(
        datos,
        request,
        db
    )

    assert resultado is contacto

    db.add.assert_not_called()
    db.commit.assert_not_called()


# ==========================================
# RESUMEN DE CONTACTOS
# ==========================================

def test_resumen_contactos(db, monkeypatch, admin):
    monkeypatch.setattr(
        modulo,
        "smtp_configurado",
        lambda: True
    )

    total = MagicMock()
    total.count.return_value = 12

    consultas = [
        MagicMock()
        for _ in range(4)
    ]

    cantidades = [2, 3, 4, 3]

    for consulta, cantidad in zip(
        consultas,
        cantidades
    ):
        consulta.filter.return_value \
            .count.return_value = cantidad

    db.query.side_effect = [
        total,
        *consultas
    ]

    resultado = modulo.obtener_resumen_contactos(
        db,
        admin
    )

    assert resultado == {
        "total": 12,
        "activos": 10,
        "sin_leer": 3,
        "leidos": 4,
        "respondidos": 3,
        "archivados": 2,
        "smtp_habilitado": True,
    }


# ==========================================
# LISTAR CONTACTOS
# ==========================================

def test_listar_contactos_sin_filtros(
    db, admin, contacto
):
    consulta = db.query.return_value

    consulta.order_by.return_value \
        .all.return_value = [contacto]

    resultado = modulo.obtener_contactos(
        estado=None,
        archivado=None,
        q=None,
        db=db,
        admin=admin
    )

    assert resultado == [contacto]


@pytest.mark.parametrize(
    "estado",
    [
        "pendiente",
        "leido",
        "respondido"
    ]
)
def test_listar_contactos_con_estados_validos(
    db, admin, estado
):
    consulta = db.query.return_value

    consulta.filter.return_value \
        .order_by.return_value \
        .all.return_value = []

    resultado = modulo.obtener_contactos(
        estado=estado,
        archivado=None,
        q=None,
        db=db,
        admin=admin
    )

    assert resultado == []

    consulta.filter.assert_called()


def test_listar_contactos_filtros_archivado_y_busqueda(
    db, admin
):
    # CORRECCIÓN DEL ERROR:
    # Cada filtro devuelve la misma consulta simulada.

    consulta = db.query.return_value

    consulta.filter.return_value = consulta
    consulta.order_by.return_value = consulta
    consulta.all.return_value = []

    resultado = modulo.obtener_contactos(
        estado="leído",
        archivado=False,
        q="  Max  ",
        db=db,
        admin=admin
    )

    assert resultado == []

    # Comprueba los tres filtros:
    # archivado, estado y búsqueda.
    assert consulta.filter.call_count == 3

    consulta.order_by.assert_called_once()
    consulta.all.assert_called_once()


def test_listar_contactos_estado_invalido(
    db, admin
):
    with pytest.raises(HTTPException) as error:
        modulo.obtener_contactos(
            estado="desconocido",
            archivado=None,
            q=None,
            db=db,
            admin=admin
        )

    assert error.value.status_code == 400


# ==========================================
# DETALLE DE CONTACTO
# ==========================================

def test_detalle_existente(
    db, admin, buscar_contacto
):
    resultado = modulo.obtener_contacto_detalle(
        10,
        db,
        admin
    )

    assert resultado is buscar_contacto


def test_detalle_inexistente(db, admin):
    db.query.return_value.filter.return_value \
        .first.return_value = None

    with pytest.raises(HTTPException) as error:
        modulo.obtener_contacto_detalle(
            99,
            db,
            admin
        )

    assert error.value.status_code == 404


# ==========================================
# ACTUALIZAR CONTACTOS
# ==========================================

def test_actualizar_estado_y_archivar(
    db, admin, buscar_contacto
):
    datos = SimpleNamespace(
        estado="leido",
        archivado=True
    )

    resultado = modulo.actualizar_contacto(
        10,
        datos,
        db,
        admin
    )

    assert resultado.estado == "Leído"
    assert resultado.archivado is True
    assert resultado.leido_en is not None

    db.commit.assert_called_once()

    db.refresh.assert_called_once_with(
        resultado
    )


def test_actualizar_retorna_a_no_leido(
    db, admin, buscar_contacto
):
    buscar_contacto.leido_en = object()

    datos = SimpleNamespace(
        estado="pendiente",
        archivado=None
    )

    resultado = modulo.actualizar_contacto(
        10,
        datos,
        db,
        admin
    )

    assert resultado.estado == "No leído"
    assert resultado.leido_en is None


def test_actualizar_sin_cambios(
    db, admin, buscar_contacto
):
    datos = SimpleNamespace(
        estado=None,
        archivado=None
    )

    with pytest.raises(HTTPException) as error:
        modulo.actualizar_contacto(
            10,
            datos,
            db,
            admin
        )

    assert error.value.status_code == 400

    db.commit.assert_not_called()


def test_actualizar_estado_invalido(
    db, admin, buscar_contacto
):
    datos = SimpleNamespace(
        estado="x",
        archivado=None
    )

    with pytest.raises(HTTPException) as error:
        modulo.actualizar_contacto(
            10,
            datos,
            db,
            admin
        )

    assert error.value.status_code == 400

    db.commit.assert_not_called()


def test_actualizar_inexistente(db, admin):
    db.query.return_value.filter.return_value \
        .first.return_value = None

    datos = SimpleNamespace(
        estado="leido",
        archivado=None
    )

    with pytest.raises(HTTPException) as error:
        modulo.actualizar_contacto(
            99,
            datos,
            db,
            admin
        )

    assert error.value.status_code == 404


# ==========================================
# RESPONDER MENSAJES
# ==========================================

def test_responder_contacto_exitoso(
    db, admin, buscar_contacto, monkeypatch
):
    monkeypatch.setattr(
        modulo,
        "smtp_configurado",
        lambda: True
    )

    envio = MagicMock(
        return_value=(True, "Enviado")
    )

    monkeypatch.setattr(
        modulo,
        "enviar_correo_respuesta_contacto",
        envio
    )

    datos = SimpleNamespace(
        asunto_respuesta=None,
        respuesta="  Gracias por escribir  "
    )

    resultado = modulo.responder_contacto_correo(
        10,
        datos,
        db,
        admin
    )

    assert resultado.estado == "Respondido"

    assert (
        resultado.respuesta_admin
        == "Gracias por escribir"
    )

    assert resultado.respondido_por == 7
    assert resultado.respondido_en is not None
    assert resultado.leido_en is not None

    assert (
        envio.call_args.kwargs["destinatario"]
        == "ana@example.com"
    )

    assert (
        envio.call_args.kwargs["asunto_respuesta"]
        == "Re: Adopción"
    )

    db.commit.assert_called_once()


def test_responder_contacto_sin_smtp(
    db, admin, buscar_contacto, monkeypatch
):
    monkeypatch.setattr(
        modulo,
        "smtp_configurado",
        lambda: False
    )

    datos = SimpleNamespace(
        asunto_respuesta="Hola",
        respuesta="Gracias"
    )

    with pytest.raises(HTTPException) as error:
        modulo.responder_contacto_correo(
            10,
            datos,
            db,
            admin
        )

    assert error.value.status_code == 503

    db.commit.assert_not_called()


def test_responder_contacto_envio_fallido(
    db, admin, buscar_contacto, monkeypatch
):
    monkeypatch.setattr(
        modulo,
        "smtp_configurado",
        lambda: True
    )

    monkeypatch.setattr(
        modulo,
        "enviar_correo_respuesta_contacto",
        lambda **kwargs: (
            False,
            "No disponible"
        )
    )

    datos = SimpleNamespace(
        asunto_respuesta="",
        respuesta="Respuesta"
    )

    with pytest.raises(HTTPException) as error:
        modulo.responder_contacto_correo(
            10,
            datos,
            db,
            admin
        )

    assert error.value.status_code == 502

    db.commit.assert_not_called()


def test_responder_contacto_inexistente(
    db, admin
):
    db.query.return_value.filter.return_value \
        .first.return_value = None

    datos = SimpleNamespace(
        asunto_respuesta=None,
        respuesta="Hola"
    )

    with pytest.raises(HTTPException) as error:
        modulo.responder_contacto_correo(
            99,
            datos,
            db,
            admin
        )

    assert error.value.status_code == 404


# ==========================================
# ELIMINAR CONTACTOS
# ==========================================

def test_eliminar_contacto(
    db, admin, buscar_contacto
):
    resultado = modulo.eliminar_contacto(
        10,
        db,
        admin
    )

    assert "eliminado" in resultado["mensaje"]

    db.delete.assert_called_once_with(
        buscar_contacto
    )

    db.commit.assert_called_once()


def test_eliminar_contacto_inexistente(
    db, admin
):
    db.query.return_value.filter.return_value \
        .first.return_value = None

    with pytest.raises(HTTPException) as error:
        modulo.eliminar_contacto(
            99,
            db,
            admin
        )

    assert error.value.status_code == 404

    db.delete.assert_not_called()
