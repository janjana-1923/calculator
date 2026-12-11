"""Tests for the addition service and API endpoints."""

from fastapi.testclient import TestClient

from app.main import app
from app.services.addition import add

client = TestClient(app)


def test_add_service_returns_sum() -> None:
    assert add(2, 3) == 5


def test_get_add_endpoint() -> None:
    response = client.get("/api/v1/add", params={"a": 2, "b": 3})

    assert response.status_code == 200
    assert response.json() == {"result": 5.0}


def test_post_add_endpoint() -> None:
    response = client.post("/api/v1/add", json={"a": 2, "b": 3})

    assert response.status_code == 200
    assert response.json() == {"result": 5.0}


def test_post_add_rejects_missing_value() -> None:
    response = client.post("/api/v1/add", json={"a": 2})

    assert response.status_code == 422
