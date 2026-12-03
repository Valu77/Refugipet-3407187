
"""Pruebas unitarias aisladas para el panel de refugios de RefugiPet."""

from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from fastapi import HTTPException

from app.routers import refugio as modulo


# ==========================================
# DATOS SIMULADOS
# ==========================================

@pytest.fixture
def db():
    return MagicMock()


@pytest.fixture
def auth_data():
    usuario = SimpleNamespace(
        id=20,
        nombre="Responsable",
        correo="refugio@example.com",
        password="hash-original"
    )

    refugio = SimpleNamespace(
        id=5,
        nombre_refugio="Huellitas",
        ciudad="Bogotá",
        nombre_responsable="Responsable"
    )

    return usuario, refugio


@pytest.fixture
def mascota():
    return SimpleNamespace(
        id=3,
        nombre="Max",
        tipo="Perro",
        edad=2,
        tamaño="Mediano",
        descripcion="Amigable",
        imagen=None,
        estado="Disponible",
        refugio_id=5
    )


@pytest.fixture
def adopcion():
    return SimpleNamespace(
        id=8,
        mascota_id=3,
        usuario_id=31,
        estado="Pendiente",
        motivo_rechazo=None,
        telefono="3000000000",
        ciudad="Bogotá",
        vivienda="Casa",
        otras_mascotas=False,
        motivo="Adoptar",
        experiencia_mascotas="Sí",
        convivencia="Familia",
        referencias="Referencia",
        fecha=datetime(
            2026, 1, 1, tzinfo=timezone.utc
        )
    )


def buscar_primero(db, objeto):
    db.query.return_value.filter.return_value \
        .first.return_value = objeto


# ==========================================
# DASHBOARD
# ==========================================

def test_dashboard_refugio(db, auth_data):
    consultas = [
        MagicMock() for _ in range(6)
    ]

    for consulta, cantidad in zip(
        consultas[:5], [7, 4, 2, 5, 2]
    ):
        consulta.filter.return_value \
            .count.return_value = cantidad

    consultas[5].join.return_value \
        .filter.return_value.count.return_value = 9

    consultas[5].join.return_value \
        .filter.return_value.filter.return_value \
        .count.return_value = 3

    db.query.side_effect = consultas

    resultado = modulo.obtener_dashboard_refugio(
        db, auth_data
    )

    assert resultado == {
        "total_mascotas": 7,
        "mascotas_disponibles": 4,
        "mascotas_adoptadas": 2,
        "total_perros": 5,
        "total_gatos": 2,
        "solicitudes_pendientes": 3,
        "solicitudes_totales": 9
    }


# ==========================================
# LISTAR MASCOTAS
# ==========================================

def test_listar_mis_mascotas(
    db, auth_data, mascota
):
    db.query.return_value.filter.return_value \
        .order_by.return_value.all.return_value = [
            mascota
        ]

    resultado = modulo.listar_mis_mascotas(
        db, auth_data
    )

    assert resultado == [mascota]


# ==========================================
# VALIDAR TIPOS DE MASCOTAS
# ==========================================

@pytest.mark.parametrize(
    "entrada, esperado",
    [
        (" perro ", "Perro"),
        ("GATO", "Gato"),
        ("gato", "Gato")
    ]
)
def test_normalizar_tipo_valido(entrada, esperado):
    assert modulo._normalizar_tipo_mascota(
        entrada
    ) == esperado


@pytest.mark.parametrize(
    "tipo",
    ["Ave", "Conejo", "", "Hamster"]
)
def test_normalizar_tipo_invalido(tipo):
    with pytest.raises(HTTPException) as error:
        modulo._normalizar_tipo_mascota(tipo)

    assert error.value.status_code == 400


# ==========================================
# REGISTRAR MASCOTAS
# ==========================================

def test_registrar_mascota_refugio(
    db, auth_data
):
    datos = SimpleNamespace(
        nombre=" Luna ",
        tipo="gato",
        edad=1,
        tamaño="pequeno",
        descripcion=" Cariñosa ",
        imagen=None
    )

    resultado = modulo.registrar_mascota_refugio(
        datos, db, auth_data
    )

    assert resultado.nombre == "Luna"
    assert resultado.tipo == "Gato"
    assert resultado.tamaño == "Pequeño"
    assert resultado.refugio_id == auth_data[1].id
    assert resultado.nombre_refugio == "Huellitas"
    assert resultado.ciudad_refugio == "Bogotá"

    db.add.assert_called_once_with(resultado)
    db.commit.assert_called_once()
    db.refresh.assert_called_once_with(resultado)


def test_registrar_mascota_tipo_invalido(
    db, auth_data
):
    datos = SimpleNamespace(
        nombre="Loro",
        tipo="Ave",
        edad=1,
        tamaño="Pequeño",
        descripcion=None,
        imagen=None
    )

    with pytest.raises(HTTPException) as error:
        modulo.registrar_mascota_refugio(
            datos, db, auth_data
        )

    assert error.value.status_code == 400
    db.add.assert_not_called()


# ==========================================
# NORMALIZAR CAMPOS
# ==========================================

@pytest.mark.parametrize(
    "campo, valor, esperado",
    [
        ("nombre", " Max ", "Max"),
        ("tamaño", " pequeno ", "Pequeño"),
        ("tamaño", " Grande ", "Grande"),
        ("tipo", " perro ", "Perro"),
        ("tipo", "gato", "Gato"),
        ("edad", 6, 6)
    ]
)
def test_normalizar_campo_mascota(
    mascota, campo, valor, esperado
):
    resultado = modulo._normalizar_campo_mascota(
        campo, valor, mascota
    )

    assert resultado == esperado


def test_normalizar_campo_tipo_invalido(mascota):
    with pytest.raises(HTTPException) as error:
        modulo._normalizar_campo_mascota(
            "tipo", "Ave", mascota
        )

    assert error.value.status_code == 400


def test_aplicar_datos_mascota(mascota):
    datos = MagicMock()

    datos.model_dump.return_value = {
        "nombre": " Max nuevo ",
        "tamaño": "pequeno",
        "edad": 4
    }

    modulo._aplicar_datos_mascota(
        mascota, datos
    )

    assert mascota.nombre == "Max nuevo"
    assert mascota.tamaño == "Pequeño"
    assert mascota.edad == 4

    datos.model_dump.assert_called_once_with(
        exclude_unset=True
    )


# ==========================================
# ACTUALIZAR MASCOTAS
# ==========================================

def test_actualizar_mascota_refugio(
    db, auth_data, mascota
):
    buscar_primero(db, mascota)

    datos = MagicMock()
    datos.model_dump.return_value = {
        "nombre": " Maxito ",
        "tipo": "gato"
    }

    resultado = modulo.actualizar_mascota_refugio(
        3, datos, db, auth_data
    )

    assert resultado.nombre == "Maxito"
    assert resultado.tipo == "Gato"
    assert resultado.nombre_refugio == "Huellitas"

    db.commit.assert_called_once()
    db.refresh.assert_called_once_with(mascota)


def test_actualizar_mascota_ajena_o_inexistente(
    db, auth_data
):
    buscar_primero(db, None)

    with pytest.raises(HTTPException) as error:
        modulo.actualizar_mascota_refugio(
            999, MagicMock(), db, auth_data
        )

    assert error.value.status_code == 404
    db.commit.assert_not_called()


# ==========================================
# RETIRAR MASCOTAS
# ==========================================

def test_retirar_mascota_sin_solicitudes(
    db, auth_data, mascota
):
    consulta_mascota = MagicMock()
    consulta_mascota.filter.return_value \
        .first.return_value = mascota

    consulta_adopcion = MagicMock()
    consulta_adopcion.filter.return_value \
        .first.return_value = None

    db.query.side_effect = [
        consulta_mascota,
        consulta_adopcion
    ]

    resultado = modulo.retirar_mascota_refugio(
        3, db, auth_data
    )

    assert "eliminada" in resultado["mensaje"]
    db.delete.assert_called_once_with(mascota)
    db.commit.assert_called_once()


def test_retirar_mascota_con_solicitudes(
    db, auth_data, mascota
):
    consulta_mascota = MagicMock()
    consulta_mascota.filter.return_value \
        .first.return_value = mascota

    consulta_adopcion = MagicMock()
    consulta_adopcion.filter.return_value \
        .first.return_value = object()

    db.query.side_effect = [
        consulta_mascota,
        consulta_adopcion
    ]

    resultado = modulo.retirar_mascota_refugio(
        3, db, auth_data
    )

    assert "retirada" in resultado["mensaje"]
    assert mascota.estado == "Retirada"

    db.delete.assert_not_called()
    db.commit.assert_called_once()


def test_retirar_mascota_ajena_o_inexistente(
    db, auth_data
):
    buscar_primero(db, None)

    with pytest.raises(HTTPException) as error:
        modulo.retirar_mascota_refugio(
            999, db, auth_data
        )

    assert error.value.status_code == 404


# ==========================================
# ADOPCIONES DEL REFUGIO
# ==========================================

def test_listar_solicitudes_refugio(
    db, auth_data, adopcion, mascota
):
    solicitante = SimpleNamespace(
        id=31,
        nombre="Ana",
        correo="ana@example.com"
    )

    db.query.return_value.join.return_value \
        .join.return_value.filter.return_value \
        .order_by.return_value.all.return_value = [
            (adopcion, mascota, solicitante)
        ]

    resultado = modulo.listar_solicitudes_refugio(
        db, auth_data
    )

    assert len(resultado) == 1
    assert resultado[0]["nombre_mascota"] == "Max"
    assert (
        resultado[0]["solicitante"]["correo"]
        == "ana@example.com"
    )
    assert resultado[0]["estado"] == "Pendiente"


# ==========================================
# VALIDAR SOLICITUDES
# ==========================================

@pytest.mark.parametrize(
    "estado",
    ["Pendiente", "Aprobada", "Rechazada"]
)
def test_validar_estado_solicitud_permitido(
    adopcion, estado
):
    modulo._validar_estado_solicitud(
        adopcion,
        SimpleNamespace(estado=estado)
    )


def test_validar_estado_solicitud_invalido(adopcion):
    with pytest.raises(HTTPException) as error:
        modulo._validar_estado_solicitud(
            adopcion,
            SimpleNamespace(estado="Anulada")
        )

    assert error.value.status_code == 400


def test_no_cambiar_solicitud_ya_gestionada(adopcion):
    adopcion.estado = "Aprobada"

    with pytest.raises(HTTPException) as error:
        modulo._validar_estado_solicitud(
            adopcion,
            SimpleNamespace(estado="Rechazada")
        )

    assert error.value.status_code == 400


# ==========================================
# APROBAR Y RECHAZAR SOLICITUDES
# ==========================================

def test_aprobar_solicitud(adopcion, mascota):
    adopcion.motivo_rechazo = "anterior"

    modulo._aprobar_solicitud_adopcion(
        adopcion, mascota
    )

    assert mascota.estado == "Adoptada"
    assert adopcion.motivo_rechazo is None


def test_no_aprobar_mascota_ya_adoptada(
    adopcion, mascota
):
    mascota.estado = "Adoptada"

    with pytest.raises(HTTPException) as error:
        modulo._aprobar_solicitud_adopcion(
            adopcion, mascota
        )

    assert error.value.status_code == 400


def test_rechazar_solicitud(adopcion):
    datos = SimpleNamespace(
        motivo_rechazo="  Sin cupo  "
    )

    modulo._rechazar_solicitud_adopcion(
        adopcion, datos
    )

    assert adopcion.motivo_rechazo == "Sin cupo"


def test_rechazar_solicitud_sin_motivo_valido(adopcion):
    datos = SimpleNamespace(
        motivo_rechazo="No"
    )

    with pytest.raises(HTTPException) as error:
        modulo._rechazar_solicitud_adopcion(
            adopcion, datos
        )

    assert error.value.status_code == 400


# ==========================================
# CONSULTAS SIMULADAS DE ADOPCIONES
# ==========================================

def consultas_responder(db, adopcion, mascota):
    consulta_adopcion = MagicMock()
    consulta_adopcion.join.return_value \
        .filter.return_value.first.return_value = adopcion

    consulta_mascota = MagicMock()
    consulta_mascota.filter.return_value \
        .first.return_value = mascota

    db.query.side_effect = [
        consulta_adopcion,
        consulta_mascota
    ]


# ==========================================
# RESPONDER SOLICITUDES
# ==========================================

def test_responder_solicitud_aprobada(
    db, auth_data, adopcion, mascota, monkeypatch
):
    consultas_responder(db, adopcion, mascota)

    notificar = MagicMock()

    monkeypatch.setattr(
        modulo, "crear_notificacion", notificar
    )

    datos = SimpleNamespace(
        estado="Aprobada",
        motivo_rechazo=None
    )

    resultado = modulo.responder_solicitud_adopcion(
        8, datos, db, auth_data
    )

    assert resultado["estado"] == "Aprobada"
    assert mascota.estado == "Adoptada"
    assert (
        notificar.call_args.kwargs["tipo"]
        == "adopcion_aprobada"
    )

    db.commit.assert_called_once()


def test_responder_solicitud_rechazada(
    db, auth_data, adopcion, mascota, monkeypatch
):
    consultas_responder(db, adopcion, mascota)

    notificar = MagicMock()

    monkeypatch.setattr(
        modulo, "crear_notificacion", notificar
    )

    datos = SimpleNamespace(
        estado="Rechazada",
        motivo_rechazo="  No cumple requisitos  "
    )

    resultado = modulo.responder_solicitud_adopcion(
        8, datos, db, auth_data
    )

    assert resultado["estado"] == "Rechazada"
    assert (
        resultado["motivo_rechazo"]
        == "No cumple requisitos"
    )
    assert (
        notificar.call_args.kwargs["tipo"]
        == "adopcion_rechazada"
    )

    db.commit.assert_called_once()


def test_responder_solicitud_pendiente(
    db, auth_data, adopcion, mascota, monkeypatch
):
    consultas_responder(db, adopcion, mascota)

    notificar = MagicMock()

    monkeypatch.setattr(
        modulo, "crear_notificacion", notificar
    )

    datos = SimpleNamespace(
        estado="Pendiente",
        motivo_rechazo=None
    )

    resultado = modulo.responder_solicitud_adopcion(
        8, datos, db, auth_data
    )

    assert resultado["estado"] == "Pendiente"
    notificar.assert_not_called()


def test_responder_solicitud_no_encontrada(
    db, auth_data
):
    db.query.return_value.join.return_value \
        .filter.return_value.first.return_value = None

    datos = SimpleNamespace(
        estado="Aprobada"
    )

    with pytest.raises(HTTPException) as error:
        modulo.responder_solicitud_adopcion(
            999, datos, db, auth_data
        )

    assert error.value.status_code == 404
    db.commit.assert_not_called()


# ==========================================
# HISTORIAL DE ADOPCIONES
# ==========================================

def test_historial_adopciones(
    db, auth_data, adopcion, mascota
):
    solicitante = SimpleNamespace(
        id=31,
        nombre="Ana",
        correo="ana@example.com"
    )

    db.query.return_value.join.return_value \
        .join.return_value.filter.return_value \
        .order_by.return_value.all.return_value = [
            (adopcion, mascota, solicitante)
        ]

    resultado = modulo.obtener_historial_adopciones(
        db, auth_data
    )

    assert len(resultado) == 1
    assert resultado[0]["adopcion_id"] == 8
    assert resultado[0]["adoptante_nombre"] == "Ana"


# ==========================================
# PERFIL DEL REFUGIO
# ==========================================

def test_obtener_perfil_refugio(auth_data):
    resultado = modulo.obtener_perfil_refugio(
        auth_data
    )

    assert resultado is auth_data[1]
    assert resultado.correo == "refugio@example.com"


def test_actualizar_perfil_refugio(db, auth_data):
    datos = MagicMock()

    datos.model_dump.return_value = {
        "ciudad": "Medellín",
        "nombre_responsable": " Ana "
    }

    datos.nombre_responsable = " Ana "

    resultado = modulo.actualizar_perfil_refugio(
        datos, db, auth_data
    )

    assert resultado.ciudad == "Medellín"
    assert auth_data[0].nombre == "Ana"
    assert resultado.correo == "refugio@example.com"

    db.commit.assert_called_once()
    db.refresh.assert_called_once_with(resultado)


# ==========================================
# CAMBIAR CONTRASEÑA
# ==========================================

def test_cambiar_password_refugio(
    db, auth_data, monkeypatch
):
    verificar = MagicMock(return_value=True)
    generar_hash = MagicMock(
        return_value="nuevo-hash"
    )

    monkeypatch.setattr(
        modulo, "verify_password", verificar
    )

    monkeypatch.setattr(
        modulo, "hash_password", generar_hash
    )

    datos = SimpleNamespace(
        password_actual="anterior",
        nueva_password="nueva-clave"
    )

    resultado = modulo.cambiar_password_refugio(
        datos, db, auth_data
    )

    assert (
        resultado["mensaje"]
        == "Contraseña actualizada exitosamente."
    )
    assert auth_data[0].password == "nuevo-hash"

    verificar.assert_called_once_with(
        "anterior", "hash-original"
    )

    generar_hash.assert_called_once_with(
        "nueva-clave"
    )

    db.commit.assert_called_once()


def test_cambiar_password_actual_incorrecta(
    db, auth_data, monkeypatch
):
    monkeypatch.setattr(
        modulo,
        "verify_password",
        lambda *args: False
    )

    generar_hash = MagicMock()

    monkeypatch.setattr(
        modulo, "hash_password", generar_hash
    )

    datos = SimpleNamespace(
        password_actual="incorrecta",
        nueva_password="nueva"
    )

    with pytest.raises(HTTPException) as error:
        modulo.cambiar_password_refugio(
            datos, db, auth_data
        )

    assert error.value.status_code == 400
    assert auth_data[0].password == "hash-original"

    generar_hash.assert_not_called()
    db.commit.assert_not_called()
