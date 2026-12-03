
"""Pruebas unitarias del módulo de adopciones de RefugiPet."""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from fastapi import HTTPException

from app.routers import adopciones as modulo


# ==========================================
# DATOS SIMULADOS
# ==========================================

@pytest.fixture
def db():
    return MagicMock()


@pytest.fixture
def usuario():
    return SimpleNamespace(
        id=10,
        nombre="Alejandro",
        correo="alejandro@example.com",
        rol="usuario"
    )


@pytest.fixture
def mascota():
    return SimpleNamespace(
        id=5,
        nombre="Max",
        tipo="Perro",
        edad=2,
        tamaño="Mediano",
        imagen=None,
        estado="Disponible",
        refugio_id=None,
        refugio=None
    )


@pytest.fixture
def adopcion(usuario):
    return SimpleNamespace(
        id=20,
        usuario_id=usuario.id,
        mascota_id=5,
        estado="Pendiente",
        motivo_rechazo=None,
        usuario=usuario
    )


@pytest.fixture
def datos_crear():
    return SimpleNamespace(
        mascota_id=5,
        telefono=" 3001234567 ",
        ciudad=" Bogotá ",
        vivienda=" Casa ",
        otras_mascotas=" No ",
        motivo=" Quiero adoptar ",
        experiencia_mascotas=" Sí ",
        convivencia=" Familia ",
        referencias=" Referencia personal "
    )


@pytest.fixture
def notificaciones(monkeypatch):
    crear = MagicMock()
    admins = MagicMock()

    monkeypatch.setattr(
        modulo,
        "crear_notificacion",
        crear
    )

    monkeypatch.setattr(
        modulo,
        "notificar_admins",
        admins
    )

    return crear, admins


# ==========================================
# VALIDAR DISPONIBILIDAD
# ==========================================

def test_mascota_disponible(db, mascota):
    modulo._validar_mascota_disponible(
        mascota, db
    )

    db.query.assert_not_called()


def test_mascota_inexistente(db):
    with pytest.raises(HTTPException) as error:
        modulo._validar_mascota_disponible(
            None, db
        )

    assert error.value.status_code == 404


def test_mascota_retirada(db, mascota):
    mascota.estado = "Retirada"

    with pytest.raises(HTTPException) as error:
        modulo._validar_mascota_disponible(
            mascota, db
        )

    assert error.value.status_code == 404


@pytest.mark.parametrize(
    "estado",
    ["Adoptada", "En proceso"]
)
def test_mascota_no_disponible(
    db, mascota, estado
):
    mascota.estado = estado

    with pytest.raises(HTTPException) as error:
        modulo._validar_mascota_disponible(
            mascota, db
        )

    assert error.value.status_code == 400


def test_mascota_refugio_aprobado(db, mascota):
    mascota.refugio_id = 3

    refugio = SimpleNamespace(
        id=3,
        estado="aprobado"
    )

    db.query.return_value.filter.return_value \
        .first.return_value = refugio

    modulo._validar_mascota_disponible(
        mascota, db
    )

    db.query.assert_called_once()


@pytest.mark.parametrize(
    "estado_refugio",
    ["pendiente", "rechazado", "suspendido"]
)
def test_mascota_refugio_no_aprobado(
    db, mascota, estado_refugio
):
    mascota.refugio_id = 3

    refugio = SimpleNamespace(
        id=3,
        estado=estado_refugio
    )

    db.query.return_value.filter.return_value \
        .first.return_value = refugio

    with pytest.raises(HTTPException) as error:
        modulo._validar_mascota_disponible(
            mascota, db
        )

    assert error.value.status_code == 400


def test_mascota_refugio_inexistente(
    db, mascota
):
    mascota.refugio_id = 3

    db.query.return_value.filter.return_value \
        .first.return_value = None

    with pytest.raises(HTTPException) as error:
        modulo._validar_mascota_disponible(
            mascota, db
        )

    assert error.value.status_code == 400


# ==========================================
# SOLICITUDES DUPLICADAS
# ==========================================

def test_solicitud_no_duplicada(
    db, usuario
):
    datos = SimpleNamespace(mascota_id=5)

    db.query.return_value.filter.return_value \
        .first.return_value = None

    modulo._validar_solicitud_existente(
        datos, usuario, db
    )


def test_solicitud_duplicada(
    db, usuario, adopcion
):
    datos = SimpleNamespace(mascota_id=5)

    db.query.return_value.filter.return_value \
        .first.return_value = adopcion

    with pytest.raises(HTTPException) as error:
        modulo._validar_solicitud_existente(
            datos, usuario, db
        )

    assert error.value.status_code == 400
    assert "solicitud pendiente" in error.value.detail


# ==========================================
# LIMPIAR CAMPOS
# ==========================================

@pytest.mark.parametrize(
    "valor, esperado",
    [
        (" Bogotá ", "Bogotá"),
        (" Familia ", "Familia"),
        ("", None),
        (None, None)
    ]
)
def test_limpiar_campo_opcional(valor, esperado):
    assert modulo._limpiar_campo_opcional(
        valor
    ) == esperado


# ==========================================
# CREAR ADOPCIONES
# ==========================================

def preparar_creacion(db, mascota):
    consulta_mascota = MagicMock()
    consulta_mascota.filter.return_value \
        .first.return_value = mascota

    consulta_solicitud = MagicMock()
    consulta_solicitud.filter.return_value \
        .first.return_value = None

    db.query.side_effect = [
        consulta_mascota,
        consulta_solicitud
    ]


def test_crear_adopcion_general(
    db, usuario, mascota, datos_crear,
    notificaciones
):
    preparar_creacion(db, mascota)

    crear, admins = notificaciones

    resultado = modulo.crear_adopcion(
        datos_crear, db, usuario
    )

    assert resultado.usuario_id == 10
    assert resultado.mascota_id == 5
    assert resultado.telefono == "3001234567"
    assert resultado.ciudad == "Bogotá"
    assert resultado.vivienda == "Casa"
    assert resultado.otras_mascotas == "No"
    assert resultado.estado == "Pendiente"

    db.add.assert_called_once_with(resultado)
    db.flush.assert_called_once()
    db.commit.assert_called_once()
    db.refresh.assert_called_once_with(resultado)

    admins.assert_called_once()
    crear.assert_not_called()


def test_crear_adopcion_refugio(
    db, usuario, mascota, datos_crear,
    notificaciones
):
    mascota.refugio_id = 3
    mascota.refugio = SimpleNamespace(
        id=3,
        usuario_id=50,
        estado="aprobado"
    )

    # Primera consulta: buscar mascota.
    consulta_mascota = MagicMock()
    consulta_mascota.filter.return_value \
        .first.return_value = mascota

    # Segunda consulta: comprobar refugio aprobado.
    consulta_refugio = MagicMock()
    consulta_refugio.filter.return_value \
        .first.return_value = mascota.refugio

    # Tercera consulta: comprobar solicitud duplicada.
    consulta_solicitud = MagicMock()
    consulta_solicitud.filter.return_value \
        .first.return_value = None

    # CORRECCIÓN:
    # Definimos las consultas antes del side_effect.
    db.query.side_effect = [
        consulta_mascota,
        consulta_refugio,
        consulta_solicitud
    ]

    crear, admins = notificaciones

    resultado = modulo.crear_adopcion(
        datos_crear,
        db,
        usuario
    )

    assert resultado.estado == "Pendiente"

    crear.assert_called_once()
    admins.assert_not_called()

    assert crear.call_args.kwargs["usuario_id"] == 50
    assert (
        crear.call_args.kwargs["tipo"]
        == "solicitud_adopcion"
    )

    db.add.assert_called_once_with(resultado)
    db.flush.assert_called_once()
    db.commit.assert_called_once()
    db.refresh.assert_called_once_with(resultado)


def test_crear_adopcion_mascota_inexistente(
    db, usuario, datos_crear, notificaciones
):
    db.query.return_value.filter.return_value \
        .first.return_value = None

    with pytest.raises(HTTPException) as error:
        modulo.crear_adopcion(
            datos_crear, db, usuario
        )

    assert error.value.status_code == 404
    db.add.assert_not_called()
    db.commit.assert_not_called()


def test_crear_adopcion_duplicada(
    db, usuario, mascota, adopcion,
    datos_crear, notificaciones
):
    consulta_mascota = MagicMock()
    consulta_mascota.filter.return_value \
        .first.return_value = mascota

    consulta_solicitud = MagicMock()
    consulta_solicitud.filter.return_value \
        .first.return_value = adopcion

    db.query.side_effect = [
        consulta_mascota,
        consulta_solicitud
    ]

    with pytest.raises(HTTPException) as error:
        modulo.crear_adopcion(
            datos_crear, db, usuario
        )

    assert error.value.status_code == 400
    db.add.assert_not_called()
    db.commit.assert_not_called()


# ==========================================
# ENRIQUECER ADOPCIONES
# ==========================================

def test_enriquecer_adopcion_general(
    adopcion, usuario, mascota
):
    resultado = modulo._enriquecer_adopcion(
        adopcion, usuario, mascota
    )

    assert resultado.usuario_nombre == "Alejandro"
    assert resultado.usuario_correo == "alejandro@example.com"
    assert resultado.mascota_nombre == "Max"
    assert resultado.mascota_tipo == "Perro"
    assert resultado.mascota_edad == 2
    assert resultado.mascota_tamano == "Mediano"
    assert resultado.refugio_nombre == "RefugiPet (General)"


def test_enriquecer_adopcion_con_refugio(
    adopcion, usuario, mascota
):
    mascota.refugio = SimpleNamespace(
        nombre_refugio="Huellitas"
    )

    resultado = modulo._enriquecer_adopcion(
        adopcion, usuario, mascota
    )

    assert resultado.refugio_nombre == "Huellitas"


# ==========================================
# MIS SOLICITUDES
# ==========================================

def test_obtener_mis_solicitudes(
    db, usuario, mascota, adopcion
):
    consulta = db.query.return_value

    consulta.join.return_value.filter.return_value \
        .order_by.return_value.all.return_value = [
            (adopcion, mascota)
        ]

    resultado = modulo.obtener_mis_solicitudes(
        db, usuario
    )

    assert len(resultado) == 1
    assert resultado[0].mascota_nombre == "Max"
    assert resultado[0].usuario_nombre == "Alejandro"


def test_obtener_mis_solicitudes_vacias(
    db, usuario
):
    consulta = db.query.return_value

    consulta.join.return_value.filter.return_value \
        .order_by.return_value.all.return_value = []

    resultado = modulo.obtener_mis_solicitudes(
        db, usuario
    )

    assert resultado == []


# ==========================================
# TODAS LAS ADOPCIONES (ADMIN)
# ==========================================

def test_obtener_adopciones_admin(
    db, usuario, mascota, adopcion
):
    consulta = db.query.return_value

    consulta.join.return_value.join.return_value \
        .order_by.return_value.all.return_value = [
            (adopcion, usuario, mascota)
        ]

    resultado = modulo.obtener_adopciones(
        db, admin=usuario
    )

    assert len(resultado) == 1
    assert resultado[0].mascota_nombre == "Max"


def test_obtener_adopciones_admin_vacias(
    db, usuario
):
    consulta = db.query.return_value

    consulta.join.return_value.join.return_value \
        .order_by.return_value.all.return_value = []

    resultado = modulo.obtener_adopciones(
        db, admin=usuario
    )

    assert resultado == []


# ==========================================
# ACTUALIZAR ADOPCIONES
# ==========================================

def preparar_actualizacion(db, adopcion, mascota):
    consulta_adopcion = MagicMock()
    consulta_adopcion.filter.return_value \
        .first.return_value = adopcion

    consulta_mascota = MagicMock()
    consulta_mascota.filter.return_value \
        .first.return_value = mascota

    db.query.side_effect = [
        consulta_adopcion,
        consulta_mascota
    ]


def test_aprobar_adopcion(
    db, usuario, mascota, adopcion,
    notificaciones
):
    preparar_actualizacion(db, adopcion, mascota)

    crear, admins = notificaciones

    datos = SimpleNamespace(
        estado="Aprobada",
        motivo_rechazo=None
    )

    resultado = modulo.actualizar_adopcion(
        20, datos, db, admin=usuario
    )

    assert resultado.estado == "Aprobada"
    assert mascota.estado == "Adoptada"
    assert resultado.motivo_rechazo is None

    crear.assert_called_once()
    admins.assert_not_called()

    assert (
        crear.call_args.kwargs["tipo"]
        == "adopcion_aprobada"
    )

    db.commit.assert_called_once()
    db.refresh.assert_called_once_with(adopcion)


def test_rechazar_adopcion(
    db, usuario, mascota, adopcion,
    notificaciones
):
    preparar_actualizacion(db, adopcion, mascota)

    crear, admins = notificaciones

    datos = SimpleNamespace(
        estado="Rechazada",
        motivo_rechazo="  No cumple requisitos  "
    )

    resultado = modulo.actualizar_adopcion(
        20, datos, db, admin=usuario
    )

    assert resultado.estado == "Rechazada"
    assert (
        resultado.motivo_rechazo
        == "No cumple requisitos"
    )

    crear.assert_called_once()
    admins.assert_not_called()

    assert (
        crear.call_args.kwargs["tipo"]
        == "adopcion_rechazada"
    )

    db.commit.assert_called_once()


def test_rechazar_adopcion_sin_motivo(
    db, usuario, mascota, adopcion,
    notificaciones
):
    preparar_actualizacion(db, adopcion, mascota)

    crear, _ = notificaciones

    datos = SimpleNamespace(
        estado="Rechazada",
        motivo_rechazo=None
    )

    resultado = modulo.actualizar_adopcion(
        20, datos, db, admin=usuario
    )

    assert resultado.estado == "Rechazada"
    assert resultado.motivo_rechazo is None

    crear.assert_called_once()


def test_actualizar_adopcion_pendiente(
    db, usuario, mascota, adopcion,
    notificaciones
):
    preparar_actualizacion(db, adopcion, mascota)

    crear, admins = notificaciones

    datos = SimpleNamespace(
        estado="Pendiente",
        motivo_rechazo=None
    )

    resultado = modulo.actualizar_adopcion(
        20, datos, db, admin=usuario
    )

    assert resultado.estado == "Pendiente"

    crear.assert_not_called()
    admins.assert_not_called()
    db.commit.assert_called_once()


def test_actualizar_adopcion_inexistente(
    db, usuario
):
    db.query.return_value.filter.return_value \
        .first.return_value = None

    datos = SimpleNamespace(
        estado="Aprobada",
        motivo_rechazo=None
    )

    with pytest.raises(HTTPException) as error:
        modulo.actualizar_adopcion(
            999, datos, db, admin=usuario
        )

    assert error.value.status_code == 404
    db.commit.assert_not_called()


def test_actualizar_adopcion_estado_invalido(
    db, usuario, adopcion
):
    db.query.return_value.filter.return_value \
        .first.return_value = adopcion

    datos = SimpleNamespace(
        estado="Cancelada",
        motivo_rechazo=None
    )

    with pytest.raises(HTTPException) as error:
        modulo.actualizar_adopcion(
            20, datos, db, admin=usuario
        )

    assert error.value.status_code == 400
    db.commit.assert_not_called()


def test_no_aprobar_mascota_ya_adoptada(
    db, usuario, mascota, adopcion
):
    mascota.estado = "Adoptada"

    preparar_actualizacion(
        db, adopcion, mascota
    )

    datos = SimpleNamespace(
        estado="Aprobada",
        motivo_rechazo=None
    )

    with pytest.raises(HTTPException) as error:
        modulo.actualizar_adopcion(
            20, datos, db, admin=usuario
        )

    assert error.value.status_code == 400
    db.commit.assert_not_called()


def test_actualizar_adopcion_sin_mascota(
    db, usuario, adopcion
):
    preparar_actualizacion(
        db, adopcion, None
    )

    datos = SimpleNamespace(
        estado="Aprobada",
        motivo_rechazo=None
    )

    resultado = modulo.actualizar_adopcion(
        20, datos, db, admin=usuario
    )

    assert resultado.estado == "Aprobada"
    assert resultado.mascota_nombre is None
    assert resultado.refugio_nombre == "RefugiPet (General)"

    db.commit.assert_called_once()
