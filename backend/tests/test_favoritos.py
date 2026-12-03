
"""Pruebas unitarias del módulo favoritos de RefugiPet."""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from fastapi import HTTPException

from app.routers import favoritos as modulo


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
        rol="usuario"
    )


@pytest.fixture
def mascota():
    return SimpleNamespace(
        id=5,
        nombre="Max",
        tipo="Perro",
        estado="Disponible",
        refugio=None,
        refugio_id=None,
        nombre_refugio=None,
        ciudad_refugio=None,
        en_proceso=False
    )


@pytest.fixture
def refugio():
    return SimpleNamespace(
        id=3,
        nombre_refugio="Huellitas",
        ciudad="Bogotá",
        estado="aprobado"
    )


# ==========================================
# ENRIQUECER MASCOTAS FAVORITAS
# ==========================================

def test_enriquecer_mascota_sin_refugio(mascota):
    resultado = modulo._enriquecer_mascota_fav(
        mascota,
        set()
    )

    assert resultado.nombre_refugio is None
    assert resultado.ciudad_refugio is None
    assert resultado.en_proceso is False


def test_enriquecer_mascota_con_refugio(
    mascota, refugio
):
    mascota.refugio = refugio

    resultado = modulo._enriquecer_mascota_fav(
        mascota,
        set()
    )

    assert resultado.nombre_refugio == "Huellitas"
    assert resultado.ciudad_refugio == "Bogotá"
    assert resultado.en_proceso is False


def test_enriquecer_mascota_con_adopcion_pendiente(
    mascota
):
    resultado = modulo._enriquecer_mascota_fav(
        mascota,
        {5}
    )

    assert resultado.en_proceso is True


def test_enriquecer_mascota_sin_adopcion_pendiente(
    mascota
):
    resultado = modulo._enriquecer_mascota_fav(
        mascota,
        {99}
    )

    assert resultado.en_proceso is False


def test_mascota_adoptada_no_esta_en_proceso(mascota):
    mascota.estado = "Adoptada"

    resultado = modulo._enriquecer_mascota_fav(
        mascota,
        {5}
    )

    assert resultado.en_proceso is False


def test_mascota_retirada_no_esta_en_proceso(mascota):
    mascota.estado = "Retirada"

    resultado = modulo._enriquecer_mascota_fav(
        mascota,
        {5}
    )

    assert resultado.en_proceso is False


# ==========================================
# LISTAR FAVORITOS
# ==========================================

def preparar_lista_favoritos(
    db,
    mascotas,
    ids_pendientes=None
):
    consulta_mascotas = MagicMock()

    consulta_mascotas.join.return_value \
        .outerjoin.return_value \
        .filter.return_value \
        .order_by.return_value \
        .all.return_value = mascotas

    consulta_adopciones = MagicMock()

    consulta_adopciones.filter.return_value \
        .distinct.return_value \
        .all.return_value = [
            (identificador,)
            for identificador in (ids_pendientes or [])
        ]

    db.query.side_effect = [
        consulta_mascotas,
        consulta_adopciones
    ]


def test_listar_favoritos(
    db, usuario, mascota
):
    preparar_lista_favoritos(
        db,
        [mascota]
    )

    resultado = modulo.listar_favoritos(
        db,
        usuario
    )

    assert len(resultado) == 1
    assert resultado[0].nombre == "Max"
    assert resultado[0].id == 5
    assert resultado[0].en_proceso is False

    assert db.query.call_count == 2


def test_listar_favoritos_vacios(db, usuario):
    preparar_lista_favoritos(
        db,
        []
    )

    resultado = modulo.listar_favoritos(
        db,
        usuario
    )

    assert resultado == []


def test_listar_favoritos_con_adopcion_pendiente(
    db, usuario, mascota
):
    preparar_lista_favoritos(
        db,
        [mascota],
        ids_pendientes=[5]
    )

    resultado = modulo.listar_favoritos(
        db,
        usuario
    )

    assert len(resultado) == 1
    assert resultado[0].en_proceso is True


def test_listar_favoritos_con_refugio(
    db, usuario, mascota, refugio
):
    mascota.refugio = refugio

    preparar_lista_favoritos(
        db,
        [mascota]
    )

    resultado = modulo.listar_favoritos(
        db,
        usuario
    )

    assert resultado[0].nombre_refugio == "Huellitas"
    assert resultado[0].ciudad_refugio == "Bogotá"


def test_listar_varios_favoritos(
    db, usuario, mascota
):
    otra_mascota = SimpleNamespace(
        id=6,
        nombre="Luna",
        tipo="Gato",
        estado="Disponible",
        refugio=None,
        refugio_id=None
    )

    preparar_lista_favoritos(
        db,
        [mascota, otra_mascota],
        ids_pendientes=[6]
    )

    resultado = modulo.listar_favoritos(
        db,
        usuario
    )

    assert len(resultado) == 2
    assert resultado[0].en_proceso is False
    assert resultado[1].en_proceso is True
    assert resultado[1].nombre == "Luna"


# ==========================================
# LISTAR IDS FAVORITOS
# ==========================================

def test_listar_ids_favoritos(db, usuario):
    db.query.return_value.filter.return_value \
        .all.return_value = [
            (5,),
            (8,),
            (12,)
        ]

    resultado = modulo.listar_ids_favoritos(
        db,
        usuario
    )

    assert resultado == [5, 8, 12]


def test_listar_ids_favoritos_vacios(db, usuario):
    db.query.return_value.filter.return_value \
        .all.return_value = []

    resultado = modulo.listar_ids_favoritos(
        db,
        usuario
    )

    assert resultado == []


# ==========================================
# AGREGAR FAVORITOS
# ==========================================

def preparar_agregar_favorito(
    db,
    mascota_encontrada,
    favorito_existente=None
):
    consulta_mascota = MagicMock()

    consulta_mascota.outerjoin.return_value \
        .filter.return_value \
        .first.return_value = mascota_encontrada

    consulta_favorito = MagicMock()

    consulta_favorito.filter.return_value \
        .first.return_value = favorito_existente

    db.query.side_effect = [
        consulta_mascota,
        consulta_favorito
    ]


def test_agregar_favorito_nuevo(
    db, usuario, mascota
):
    preparar_agregar_favorito(
        db,
        mascota_encontrada=mascota,
        favorito_existente=None
    )

    resultado = modulo.agregar_favorito(
        5,
        db,
        usuario
    )

    assert resultado["mascota_id"] == 5
    assert "agregada" in resultado["mensaje"]

    db.add.assert_called_once()
    db.commit.assert_called_once()

    favorito_guardado = db.add.call_args.args[0]

    assert favorito_guardado.usuario_id == 10
    assert favorito_guardado.mascota_id == 5


def test_agregar_favorito_ya_existente(
    db, usuario, mascota
):
    favorito_existente = SimpleNamespace(
        id=1,
        usuario_id=10,
        mascota_id=5
    )

    preparar_agregar_favorito(
        db,
        mascota_encontrada=mascota,
        favorito_existente=favorito_existente
    )

    resultado = modulo.agregar_favorito(
        5,
        db,
        usuario
    )

    assert resultado["mascota_id"] == 5

    # No debe duplicar favoritos existentes.
    db.add.assert_not_called()
    db.commit.assert_not_called()


def test_agregar_favorito_mascota_inexistente(
    db, usuario
):
    db.query.return_value.outerjoin.return_value \
        .filter.return_value \
        .first.return_value = None

    with pytest.raises(HTTPException) as error:
        modulo.agregar_favorito(
            999,
            db,
            usuario
        )

    assert error.value.status_code == 404
    assert error.value.detail == "Mascota no encontrada"

    db.add.assert_not_called()
    db.commit.assert_not_called()


# ==========================================
# ELIMINAR FAVORITOS
# ==========================================

def test_eliminar_favorito_existente(
    db, usuario
):
    favorito = SimpleNamespace(
        id=1,
        usuario_id=10,
        mascota_id=5
    )

    db.query.return_value.filter.return_value \
        .first.return_value = favorito

    resultado = modulo.eliminar_favorito(
        5,
        db,
        usuario
    )

    assert resultado["mascota_id"] == 5
    assert "eliminada" in resultado["mensaje"]

    db.delete.assert_called_once_with(favorito)
    db.commit.assert_called_once()


def test_eliminar_favorito_inexistente(
    db, usuario
):
    db.query.return_value.filter.return_value \
        .first.return_value = None

    resultado = modulo.eliminar_favorito(
        999,
        db,
        usuario
    )

    assert resultado["mascota_id"] == 999
    assert "eliminada" in resultado["mensaje"]

    # Si no existe, no elimina ni guarda cambios.
    db.delete.assert_not_called()
    db.commit.assert_not_called()
