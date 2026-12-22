
from uuid import uuid4

from fastapi.testclient import TestClient

from app.db.session import get_db
from app.main import app


def test_create_conversation_api(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/conversations",
                json={
                    "channel": "web",
                    "subject": "Order enquiry",
                },
            )

        assert response.status_code == 201
        assert response.json()["channel"] == "web"
        assert response.json()["status"] == "active"
    finally:
        app.dependency_overrides.clear()


def test_create_conversation_with_invalid_customer_api(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/conversations",
                json={
                    "customer_id": str(uuid4()),
                    "channel": "web",
                },
            )

        assert response.status_code == 404
    finally:
        app.dependency_overrides.clear()


def test_list_conversations_api(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as client:
            client.post(
                "/api/v1/conversations",
                json={"channel": "web"},
            )
            response = client.get("/api/v1/conversations")

        assert response.status_code == 200
        assert len(response.json()) == 1
    finally:
        app.dependency_overrides.clear()


def test_get_conversation_api(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as client:
            create_response = client.post(
                "/api/v1/conversations",
                json={"channel": "web"},
            )
            conversation_id = create_response.json()["id"]

            response = client.get(
                f"/api/v1/conversations/{conversation_id}"
            )

        assert response.status_code == 200
        assert response.json()["id"] == conversation_id
    finally:
        app.dependency_overrides.clear()


def test_get_nonexistent_conversation_api(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as client:
            response = client.get(
                f"/api/v1/conversations/{uuid4()}"
            )

        assert response.status_code == 404
    finally:
        app.dependency_overrides.clear()


def test_update_conversation_status_api(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as client:
            create_response = client.post(
                "/api/v1/conversations",
                json={"channel": "web"},
            )
            conversation_id = create_response.json()["id"]

            response = client.patch(
                f"/api/v1/conversations/{conversation_id}/status",
                json={"status": "waiting"},
            )

        assert response.status_code == 200
        assert response.json()["status"] == "waiting"
    finally:
        app.dependency_overrides.clear()
