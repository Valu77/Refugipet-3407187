
import asyncio
from io import BytesIO
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from fastapi import HTTPException, UploadFile

from app.routers import mascotas as modulo


# ==========================================
# DATOS SIMULADOS
# ==========================================

@pytest.fixture
def db():
    return MagicMock()


@pytest.fixture
def mascota():
    return SimpleNamespace(
        id=1,
        nombre="Max",
        tipo="Perro",
        edad=2,
        tamaño="Mediano",
        descripcion="Mascota de prueba",
        imagen=None,
        estado="Disponible",
        refugio=None,
        refugio_id=None
    )


# ==========================================
# VALIDACIONES
# ==========================================

@pytest.mark.parametrize(
    "entrada,esperado",
    [
        ("perro", "Perro"),
        (" GATO ", "Gato"),
        ("Perro", "Perro"),
    ]
)
def test_tipo_mascota_valido(entrada, esperado):
    resultado = modulo._normalizar_tipo_mascota(entrada)
    assert resultado == esperado


@pytest.mark.parametrize(
    "tipo",
    ["Ave", "Conejo", "Hamster", ""]
)
def test_tipo_mascota_no_permitido(tipo):
    with pytest.raises(HTTPException) as error:
        modulo._normalizar_tipo_mascota(tipo)

    assert error.value.status_code == 400


def test_normalizar_tamano_pequeno():
    assert modulo._normalizar_tamano(" pequeno ") == "Pequeño"


def test_normalizar_tamano_mediano():
    assert modulo._normalizar_tamano(" Mediano ") == "Mediano"


# ==========================================
# INFORMACION DE MASCOTAS
# ==========================================

def test_enriquecer_mascota_sin_refugio(mascota):
    resultado = modulo._enriquecer_mascota(mascota)

    assert resultado.nombre_refugio is None
    assert resultado.ciudad_refugio is None
    assert resultado.en_proceso is False


def test_enriquecer_mascota_con_refugio(mascota):
    mascota.refugio = SimpleNamespace(
        nombre_refugio="Refugio Feliz",
        ciudad="Bogotá"
    )

    resultado = modulo._enriquecer_mascota(mascota)

    assert resultado.nombre_refugio == "Refugio Feliz"
    assert resultado.ciudad_refugio == "Bogotá"


def test_mascota_con_adopcion_pendiente(mascota):
    resultado = modulo._enriquecer_mascota(
        mascota,
        {1}
    )

    assert resultado.en_proceso is True


def test_mascota_sin_adopcion_pendiente(mascota):
    resultado = modulo._enriquecer_mascota(
        mascota,
        set()
    )

    assert resultado.en_proceso is False


def test_mascota_retirada_no_en_proceso(mascota):
    mascota.estado = "Retirada"

    resultado = modulo._enriquecer_mascota(
        mascota,
        {1}
    )

    assert resultado.en_proceso is False


# ==========================================
# CONSULTAR MASCOTAS
# ==========================================

def test_obtener_mascotas(db, mascota):
    consulta_mascotas = MagicMock()
    consulta_mascotas.outerjoin.return_value.filter.return_value \
        .order_by.return_value.all.return_value = [mascota]

    consulta_adopciones = MagicMock()
    consulta_adopciones.filter.return_value.distinct.return_value \
        .all.return_value = []

    db.query.side_effect = [
        consulta_mascotas,
        consulta_adopciones
    ]

    resultado = modulo.obtener_mascotas(db)

    assert len(resultado) == 1
    assert resultado[0].nombre == "Max"
    assert resultado[0].en_proceso is False


def test_obtener_mascotas_con_pendiente(db, mascota):
    consulta_mascotas = MagicMock()
    consulta_mascotas.outerjoin.return_value.filter.return_value \
        .order_by.return_value.all.return_value = [mascota]

    consulta_adopciones = MagicMock()
    consulta_adopciones.filter.return_value.distinct.return_value \
        .all.return_value = [(1,)]

    db.query.side_effect = [
        consulta_mascotas,
        consulta_adopciones
    ]

    resultado = modulo.obtener_mascotas(db)

    assert resultado[0].en_proceso is True


def test_obtener_mascota_existente(db, mascota):
    consulta_mascota = MagicMock()
    consulta_mascota.outerjoin.return_value.filter.return_value \
        .first.return_value = mascota

    consulta_adopcion = MagicMock()
    consulta_adopcion.filter.return_value.first.return_value = None

    db.query.side_effect = [
        consulta_mascota,
        consulta_adopcion
    ]

    resultado = modulo.obtener_mascota(1, db)

    assert resultado.id == 1
    assert resultado.nombre == "Max"


def test_obtener_mascota_con_solicitud(db, mascota):
    consulta_mascota = MagicMock()
    consulta_mascota.outerjoin.return_value.filter.return_value \
        .first.return_value = mascota

    consulta_adopcion = MagicMock()
    consulta_adopcion.filter.return_value.first.return_value = (9,)

    db.query.side_effect = [
        consulta_mascota,
        consulta_adopcion
    ]

    resultado = modulo.obtener_mascota(1, db)

    assert resultado.en_proceso is True


def test_obtener_mascota_inexistente(db):
    db.query.return_value.outerjoin.return_value \
        .filter.return_value.first.return_value = None

    with pytest.raises(HTTPException) as error:
        modulo.obtener_mascota(999, db)

    assert error.value.status_code == 404


# ==========================================
# CREAR MASCOTA
# ==========================================

def test_crear_mascota(db):
    datos = SimpleNamespace(
        nombre=" Luna ",
        tipo="gato",
        edad=1,
        tamaño="pequeno",
        descripcion=" Mascota cariñosa ",
        imagen=None
    )

    resultado = modulo.crear_mascota(datos, db, admin=None)

    assert resultado.nombre == "Luna"
    assert resultado.tipo == "Gato"
    assert resultado.tamaño == "Pequeño"
    assert resultado.estado == "Disponible"

    db.add.assert_called_once()
    db.commit.assert_called_once()
    db.refresh.assert_called_once()


def test_crear_mascota_tipo_invalido(db):
    datos = SimpleNamespace(
        nombre="Piolín",
        tipo="Ave",
        edad=1,
        tamaño="Pequeño",
        descripcion=None,
        imagen=None
    )

    with pytest.raises(HTTPException) as error:
        modulo.crear_mascota(datos, db, admin=None)

    assert error.value.status_code == 400
    db.add.assert_not_called()
    db.commit.assert_not_called()


# ==========================================
# ACTUALIZAR MASCOTA
# ==========================================

def test_actualizar_mascota(db, mascota):
    db.query.return_value.filter.return_value \
        .first.return_value = mascota

    datos = MagicMock()
    datos.model_dump.return_value = {
        "nombre": " Max actualizado ",
        "tipo": "gato",
        "tamaño": "pequeno"
    }

    resultado = modulo.actualizar_mascota(
        1, datos, db, admin=None
    )

    assert resultado.nombre == "Max actualizado"
    assert resultado.tipo == "Gato"
    assert resultado.tamaño == "Pequeño"

    db.commit.assert_called_once()
    db.refresh.assert_called_once()


def test_actualizar_mascota_inexistente(db):
    db.query.return_value.filter.return_value \
        .first.return_value = None

    datos = MagicMock()

    with pytest.raises(HTTPException) as error:
        modulo.actualizar_mascota(
            999, datos, db, admin=None
        )

    assert error.value.status_code == 404
    db.commit.assert_not_called()


# ==========================================
# ELIMINAR MASCOTA
# ==========================================

def test_eliminar_mascota_sin_solicitudes(db, mascota):
    consulta_mascota = MagicMock()
    consulta_mascota.filter.return_value.first.return_value = mascota

    consulta_adopcion = MagicMock()
    consulta_adopcion.filter.return_value.first.return_value = None

    db.query.side_effect = [
        consulta_mascota,
        consulta_adopcion
    ]

    resultado = modulo.eliminar_mascota(
        1, db, admin=None
    )

    assert resultado["retirada"] is False
    db.delete.assert_called_once_with(mascota)
    db.commit.assert_called_once()


def test_retirar_mascota_con_solicitudes(db, mascota):
    consulta_mascota = MagicMock()
    consulta_mascota.filter.return_value.first.return_value = mascota

    consulta_adopcion = MagicMock()
    consulta_adopcion.filter.return_value.first.return_value = object()

    db.query.side_effect = [
        consulta_mascota,
        consulta_adopcion
    ]

    resultado = modulo.eliminar_mascota(
        1, db, admin=None
    )

    assert resultado["retirada"] is True
    assert mascota.estado == "Retirada"

    db.delete.assert_not_called()
    db.commit.assert_called_once()


def test_eliminar_mascota_inexistente(db):
    db.query.return_value.filter.return_value \
        .first.return_value = None

    with pytest.raises(HTTPException) as error:
        modulo.eliminar_mascota(
            999, db, admin=None
        )

    assert error.value.status_code == 404
    db.delete.assert_not_called()


# ==========================================
# SUBIDA DE IMAGENES
# ==========================================

def _archivo(nombre, contenido):
    return UploadFile(
        file=BytesIO(contenido),
        filename=nombre
    )


def _request():
    return SimpleNamespace(
        base_url="http://127.0.0.1:8000/"
    )


def test_subir_imagen_valida(tmp_path, monkeypatch):
    monkeypatch.setattr(
        modulo,
        "STATIC_MASCOTAS_DIR",
        str(tmp_path)
    )

    archivo = _archivo("mascota.png", b"imagen de prueba")

    resultado = asyncio.run(
        modulo.subir_imagen(
            _request(),
            archivo,
            usuario=None
        )
    )

    assert "/static/mascotas/" in resultado["url"]
    assert resultado["url"].endswith(".png")
    assert len(list(tmp_path.iterdir())) == 1


def test_subir_archivo_no_permitido():
    archivo = _archivo("documento.txt", b"texto")

    with pytest.raises(HTTPException) as error:
        asyncio.run(
            modulo.subir_imagen(
                _request(),
                archivo,
                usuario=None
            )
        )

    assert error.value.status_code == 400


def test_subir_imagen_vacia():
    archivo = _archivo("vacia.jpg", b"")

    with pytest.raises(HTTPException) as error:
        asyncio.run(
            modulo.subir_imagen(
                _request(),
                archivo,
                usuario=None
            )
        )

    assert error.value.status_code == 400


def test_subir_imagen_demasiado_grande(monkeypatch):
    monkeypatch.setattr(
        modulo,
        "MAX_IMAGE_SIZE_BYTES",
        3
    )

    archivo = _archivo("grande.jpg", b"1234")

    with pytest.raises(HTTPException) as error:
        asyncio.run(
            modulo.subir_imagen(
                _request(),
                archivo,
                usuario=None
            )
        )

    assert error.value.status_code == 400
