
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from app.db.session import get_db
from app.main import app


@pytest.fixture
def client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


def test_create_customer_api(client):
    response = client.post(
        "/api/v1/customers",
        json={
            "name": "API Test Customer",
            "email": "api.test@guffo.example",
            "phone": "+919876543210",
            "external_reference": f"API-{uuid4()}",
        },
    )

    assert response.status_code == 201
    assert response.json()["name"] == "API Test Customer"
    assert response.json()["email"] == "api.test@guffo.example"
    assert "id" in response.json()


def test_list_customers_api(client):
    response = client.get(
        "/api/v1/customers",
        params={"skip": 0, "limit": 20},
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_customer_api(client):
    create_response = client.post(
        "/api/v1/customers",
        json={
            "name": "Retrieval API Customer",
            "external_reference": f"API-{uuid4()}",
        },
    )

    customer_id = create_response.json()["id"]

    response = client.get(f"/api/v1/customers/{customer_id}")

    assert response.status_code == 200
    assert response.json()["id"] == customer_id
    assert response.json()["name"] == "Retrieval API Customer"


def test_get_nonexistent_customer_api(client):
    customer_id = str(uuid4())

    response = client.get(f"/api/v1/customers/{customer_id}")

    assert response.status_code == 404
    assert response.json()["detail"] == "Customer not found."


def test_duplicate_customer_reference_api(client):
    external_reference = f"API-DUPLICATE-{uuid4()}"

    customer_data = {
        "name": "First API Customer",
        "external_reference": external_reference,
    }

    first_response = client.post(
        "/api/v1/customers",
        json=customer_data,
    )

    second_response = client.post(
        "/api/v1/customers",
        json={
            "name": "Second API Customer",
            "external_reference": external_reference,
        },
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409
