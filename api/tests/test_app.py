
from pathlib import Path
import sys

API_SRC = str(Path(__file__).resolve().parents[1] / "src")

if API_SRC not in sys.path:
    sys.path.insert(0, API_SRC)

from app import app


def test_health_endpoint():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {
        "status": "healthy",
        "service": "api"
    }


def test_documentos_endpoint():
    client = app.test_client()

    response = client.get("/api/documentos")

    assert response.status_code == 200

    data = response.get_json()

    assert data["total"] == 3
    assert len(data["documentos"]) == 3

    nombres = [
        documento["nombre"]
        for documento in data["documentos"]
    ]

    assert "Manual de usuario" in nombres
    assert "Guía de instalación" in nombres
    assert "Política de seguridad" in nombres
