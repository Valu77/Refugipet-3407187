
"""Pruebas del módulo admin_refugios de RefugiPet."""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from fastapi import HTTPException

from app.routers import admin_refugios as modulo


# ==========================================
# DATOS SIMULADOS
# ==========================================

@pytest.fixture
def db():
    return MagicMock()


@pytest.fixture
def admin():
    return SimpleNamespace(
        id=1,
        nombre="Administrador",
        rol="admin"
    )


@pytest.fixture
def refugio():
    usuario = SimpleNamespace(
        id=10,
        correo="refugio@example.com"
    )

    return SimpleNamespace(
        id=5,
        usuario_id=10,
        nombre_refugio="Huellitas",
        ciudad="Bogotá",
        estado="pendiente",
        motivo_rechazo=None,
        motivo_suspension=None,
        usuario=usuario,
        correo=None,
        total_mascotas=0
    )


@pytest.fixture
def mascota():
    return SimpleNamespace(
        id=3,
        nombre="Max",
        tipo="Perro",
        estado="Disponible",
        refugio_id=5,
        refugio=None,
        nombre_refugio=None,
        ciudad_refugio=None
    )


def configurar_busqueda(db, refugio, total_mascotas=2):
    """Simula buscar un refugio y contar sus mascotas."""

    consulta_refugio = MagicMock()
    consulta_refugio.filter.return_value \
        .first.return_value = refugio

    consulta_mascotas = MagicMock()
    consulta_mascotas.filter.return_value \
        .count.return_value = total_mascotas

    db.query.side_effect = [
        consulta_refugio,
        consulta_mascotas
    ]


# ==========================================
# LISTAR REFUGIOS
# ==========================================

def test_listar_refugios(db, admin, refugio):
    consulta = db.query.return_value
    consulta.join.return_value.order_by.return_value \
        .all.return_value = [refugio]

    consulta_mascotas = MagicMock()
    consulta_mascotas.filter.return_value \
        .count.return_value = 3

    db.query.side_effect = [
        consulta,
        consulta_mascotas
    ]

    resultado = modulo.listar_refugios(
        estado=None,
        db=db,
        admin=admin
    )

    assert len(resultado) == 1
    assert resultado[0].nombre_refugio == "Huellitas"
    assert resultado[0].correo == "refugio@example.com"
    assert resultado[0].total_mascotas == 3


def test_listar_refugios_filtrados(
    db, admin, refugio
):
    consulta = db.query.return_value

    consulta.join.return_value.filter.return_value \
        .order_by.return_value.all.return_value = [refugio]

    consulta_mascotas = MagicMock()
    consulta_mascotas.filter.return_value \
        .count.return_value = 1

    db.query.side_effect = [
        consulta,
        consulta_mascotas
    ]

    resultado = modulo.listar_refugios(
        estado="PENDIENTE",
        db=db,
        admin=admin
    )

    assert len(resultado) == 1
    assert resultado[0].total_mascotas == 1
    consulta.join.return_value.filter.assert_called_once()


def test_listar_refugios_vacio(db, admin):
    db.query.return_value.join.return_value \
        .order_by.return_value.all.return_value = []

    resultado = modulo.listar_refugios(
        estado=None,
        db=db,
        admin=admin
    )

    assert resultado == []


def test_listar_refugio_sin_usuario(
    db, admin, refugio
):
    refugio.usuario = None

    consulta = MagicMock()
    consulta.join.return_value.order_by.return_value \
        .all.return_value = [refugio]

    consulta_mascotas = MagicMock()
    consulta_mascotas.filter.return_value \
        .count.return_value = 0

    db.query.side_effect = [
        consulta,
        consulta_mascotas
    ]

    resultado = modulo.listar_refugios(
        estado=None,
        db=db,
        admin=admin
    )

    assert resultado[0].correo is None


# ==========================================
# APROBAR REFUGIO
# ==========================================

def test_aprobar_refugio(
    db, admin, refugio, monkeypatch
):
    configurar_busqueda(db, refugio)

    notificar = MagicMock()

    monkeypatch.setattr(
        modulo,
        "crear_notificacion",
        notificar
    )

    resultado = modulo.aprobar_refugio(
        5, db, admin
    )

    assert resultado.estado == "aprobado"
    assert resultado.motivo_rechazo is None
    assert resultado.motivo_suspension is None
    assert resultado.total_mascotas == 2
    assert resultado.correo == "refugio@example.com"

    assert (
        notificar.call_args.kwargs["tipo"]
        == "refugio_aprobado"
    )

    db.commit.assert_called_once()
    db.refresh.assert_called_once_with(refugio)


def test_aprobar_refugio_inexistente(db, admin):
    db.query.return_value.filter.return_value \
        .first.return_value = None

    with pytest.raises(HTTPException) as error:
        modulo.aprobar_refugio(
            999, db, admin
        )

    assert error.value.status_code == 404
    db.commit.assert_not_called()


@pytest.mark.parametrize(
    "estado",
    ["aprobado", "rechazado", "suspendido"]
)
def test_no_aprobar_refugio_no_pendiente(
    db, admin, refugio, estado
):
    refugio.estado = estado

    db.query.return_value.filter.return_value \
        .first.return_value = refugio

    with pytest.raises(HTTPException) as error:
        modulo.aprobar_refugio(
            5, db, admin
        )

    assert error.value.status_code == 400
    db.commit.assert_not_called()


# ==========================================
# RECHAZAR REFUGIO
# ==========================================

def test_rechazar_refugio(
    db, admin, refugio, monkeypatch
):
    configurar_busqueda(db, refugio)

    notificar = MagicMock()

    monkeypatch.setattr(
        modulo,
        "crear_notificacion",
        notificar
    )

    datos = SimpleNamespace(
        motivo_rechazo="  Documentos incompletos  ",
        motivo_suspension=None
    )

    resultado = modulo.rechazar_refugio(
        5, datos, db, admin
    )

    assert resultado.estado == "rechazado"
    assert (
        resultado.motivo_rechazo
        == "Documentos incompletos"
    )
    assert resultado.motivo_suspension is None

    assert (
        notificar.call_args.kwargs["tipo"]
        == "refugio_rechazado"
    )

    db.commit.assert_called_once()


@pytest.mark.parametrize(
    "motivo",
    [None, "", "No", "    "]
)
def test_rechazar_refugio_sin_motivo_valido(
    db, admin, refugio, motivo
):
    db.query.return_value.filter.return_value \
        .first.return_value = refugio

    datos = SimpleNamespace(
        motivo_rechazo=motivo
    )

    with pytest.raises(HTTPException) as error:
        modulo.rechazar_refugio(
            5, datos, db, admin
        )

    assert error.value.status_code == 400
    db.commit.assert_not_called()


def test_rechazar_refugio_inexistente(db, admin):
    db.query.return_value.filter.return_value \
        .first.return_value = None

    datos = SimpleNamespace(
        motivo_rechazo="Documentos incorrectos"
    )

    with pytest.raises(HTTPException) as error:
        modulo.rechazar_refugio(
            999, datos, db, admin
        )

    assert error.value.status_code == 404


def test_no_rechazar_refugio_aprobado(
    db, admin, refugio
):
    refugio.estado = "aprobado"

    db.query.return_value.filter.return_value \
        .first.return_value = refugio

    datos = SimpleNamespace(
        motivo_rechazo="Documentos incorrectos"
    )

    with pytest.raises(HTTPException) as error:
        modulo.rechazar_refugio(
            5, datos, db, admin
        )

    assert error.value.status_code == 400


# ==========================================
# SUSPENDER REFUGIO
# ==========================================

def test_suspender_refugio(
    db, admin, refugio, monkeypatch
):
    refugio.estado = "aprobado"

    configurar_busqueda(db, refugio)

    notificar = MagicMock()

    monkeypatch.setattr(
        modulo,
        "crear_notificacion",
        notificar
    )

    datos = SimpleNamespace(
        motivo_suspension="  Incumplimiento de normas  ",
        motivo_rechazo=None
    )

    resultado = modulo.suspender_refugio(
        5, datos, db, admin
    )

    assert resultado.estado == "suspendido"
    assert (
        resultado.motivo_suspension
        == "Incumplimiento de normas"
    )

    assert (
        notificar.call_args.kwargs["tipo"]
        == "refugio_suspendido"
    )

    db.commit.assert_called_once()


def test_suspender_usando_motivo_alternativo(
    db, admin, refugio, monkeypatch
):
    refugio.estado = "aprobado"

    configurar_busqueda(db, refugio)

    monkeypatch.setattr(
        modulo,
        "crear_notificacion",
        MagicMock()
    )

    datos = SimpleNamespace(
        motivo_suspension=None,
        motivo_rechazo="Faltan documentos"
    )

    resultado = modulo.suspender_refugio(
        5, datos, db, admin
    )

    assert resultado.estado == "suspendido"
    assert (
        resultado.motivo_suspension
        == "Faltan documentos"
    )


@pytest.mark.parametrize(
    "motivo",
    ["", "No", "    "]
)
def test_suspender_refugio_motivo_invalido(
    db, admin, refugio, motivo
):
    refugio.estado = "aprobado"

    db.query.return_value.filter.return_value \
        .first.return_value = refugio

    datos = SimpleNamespace(
        motivo_suspension=motivo,
        motivo_rechazo=None
    )

    with pytest.raises(HTTPException) as error:
        modulo.suspender_refugio(
            5, datos, db, admin
        )

    assert error.value.status_code == 400
    db.commit.assert_not_called()


def test_suspender_refugio_sin_datos(
    db, admin, refugio
):
    refugio.estado = "aprobado"

    db.query.return_value.filter.return_value \
        .first.return_value = refugio

    with pytest.raises(HTTPException) as error:
        modulo.suspender_refugio(
            5, None, db, admin
        )

    assert error.value.status_code == 400


def test_suspender_refugio_inexistente(db, admin):
    db.query.return_value.filter.return_value \
        .first.return_value = None

    with pytest.raises(HTTPException) as error:
        modulo.suspender_refugio(
            999, None, db, admin
        )

    assert error.value.status_code == 404


def test_no_suspender_refugio_pendiente(
    db, admin, refugio
):
    db.query.return_value.filter.return_value \
        .first.return_value = refugio

    datos = SimpleNamespace(
        motivo_suspension="Incumplimiento",
        motivo_rechazo=None
    )

    with pytest.raises(HTTPException) as error:
        modulo.suspender_refugio(
            5, datos, db, admin
        )

    assert error.value.status_code == 400


# ==========================================
# REACTIVAR REFUGIO
# ==========================================

def test_reactivar_refugio(
    db, admin, refugio, monkeypatch
):
    refugio.estado = "suspendido"
    refugio.motivo_suspension = "Incumplimiento"

    configurar_busqueda(db, refugio)

    notificar = MagicMock()

    monkeypatch.setattr(
        modulo,
        "crear_notificacion",
        notificar
    )

    resultado = modulo.reactivar_refugio(
        5, db, admin
    )

    assert resultado.estado == "aprobado"
    assert resultado.motivo_suspension is None
    assert resultado.motivo_rechazo is None

    assert (
        notificar.call_args.kwargs["tipo"]
        == "refugio_reactivado"
    )

    db.commit.assert_called_once()


def test_reactivar_refugio_inexistente(
    db, admin
):
    db.query.return_value.filter.return_value \
        .first.return_value = None

    with pytest.raises(HTTPException) as error:
        modulo.reactivar_refugio(
            999, db, admin
        )

    assert error.value.status_code == 404


def test_no_reactivar_refugio_aprobado(
    db, admin, refugio
):
    refugio.estado = "aprobado"

    db.query.return_value.filter.return_value \
        .first.return_value = refugio

    with pytest.raises(HTTPException) as error:
        modulo.reactivar_refugio(
            5, db, admin
        )

    assert error.value.status_code == 400


# ==========================================
# MASCOTAS DE UN REFUGIO
# ==========================================

def test_obtener_mascotas_de_refugio(
    db, admin, refugio, mascota
):
    refugio.estado = "aprobado"

    consulta_refugio = MagicMock()
    consulta_refugio.filter.return_value \
        .first.return_value = refugio

    consulta_mascotas = MagicMock()
    consulta_mascotas.filter.return_value \
        .order_by.return_value.all.return_value = [
            mascota
        ]

    db.query.side_effect = [
        consulta_refugio,
        consulta_mascotas
    ]

    resultado = modulo.obtener_mascotas_de_refugio(
        5, db, admin
    )

    assert len(resultado) == 1
    assert resultado[0].nombre == "Max"
    assert resultado[0].nombre_refugio == "Huellitas"
    assert resultado[0].ciudad_refugio == "Bogotá"


def test_mascotas_refugio_inexistente(db, admin):
    db.query.return_value.filter.return_value \
        .first.return_value = None

    with pytest.raises(HTTPException) as error:
        modulo.obtener_mascotas_de_refugio(
            999, db, admin
        )

    assert error.value.status_code == 404


def test_mascotas_refugio_no_aprobado(
    db, admin, refugio
):
    db.query.return_value.filter.return_value \
        .first.return_value = refugio

    with pytest.raises(HTTPException) as error:
        modulo.obtener_mascotas_de_refugio(
            5, db, admin
        )

    assert error.value.status_code == 403


# ==========================================
# LISTAR TODAS LAS MASCOTAS
# ==========================================

def test_listar_todas_mascotas_admin(
    db, admin, mascota, refugio
):
    mascota.refugio = refugio

    mascota_sin_refugio = SimpleNamespace(
        id=4,
        nombre="Luna",
        refugio=None,
        nombre_refugio=None,
        ciudad_refugio=None
    )

    db.query.return_value.order_by.return_value \
        .all.return_value = [
            mascota,
            mascota_sin_refugio
        ]

    resultado = modulo.listar_todas_mascotas_admin(
        db, admin
    )

    assert len(resultado) == 2

    assert resultado[0].nombre_refugio == "Huellitas"
    assert resultado[0].ciudad_refugio == "Bogotá"

    assert resultado[1].nombre_refugio is None
    assert resultado[1].ciudad_refugio is None


def test_listar_todas_mascotas_vacio(db, admin):
    db.query.return_value.order_by.return_value \
        .all.return_value = []

    resultado = modulo.listar_todas_mascotas_admin(
        db, admin
    )

    assert resultado == []


# ==========================================
# ESTADISTICAS GENERALES
# ==========================================

def test_estadisticas_generales(db, admin):
    cantidades = [
        20,  # Usuarios
        8,   # Refugios
        3,   # Refugios pendientes
        5,   # Refugios aprobados
        40,  # Mascotas
        25,  # Mascotas disponibles
        15,  # Mascotas adoptadas
        20,  # Perros
        20,  # Gatos
        18,  # Adopciones totales
        6,   # Adopciones pendientes
        4    # Contactos no leídos
    ]

    consultas = []

    for cantidad in cantidades:
        consulta = MagicMock()

        consulta.count.return_value = cantidad
        consulta.filter.return_value \
            .count.return_value = cantidad

        consultas.append(consulta)

    db.query.side_effect = consultas

    resultado = modulo.obtener_estadisticas_generales(
        db, admin
    )

    assert resultado == {
        "total_usuarios": 20,
        "total_refugios": 8,
        "refugios_pendientes": 3,
        "refugios_aprobados": 5,
        "total_mascotas": 40,
        "mascotas_disponibles": 25,
        "mascotas_adoptadas": 15,
        "total_perros": 20,
        "total_gatos": 20,
        "total_adopciones": 18,
        "adopciones_pendientes": 6,
        "contactos_no_leidos": 4
    }

    assert db.query.call_count == 12
