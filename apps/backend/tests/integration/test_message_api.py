
from uuid import uuid4

from fastapi.testclient import TestClient

from app.db.session import get_db
from app.main import app


def test_create_message_api(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as client:
            conversation_response = client.post(
                "/api/v1/conversations",
                json={"channel": "web"},
            )
            conversation_id = conversation_response.json()["id"]

            response = client.post(
                f"/api/v1/conversations/{conversation_id}/messages",
                json={
                    "role": "customer",
                    "content": "Where is my order?",
                    "content_type": "text",
                },
            )

        assert response.status_code == 201
        assert response.json()["conversation_id"] == conversation_id
        assert response.json()["role"] == "customer"
        assert response.json()["content"] == "Where is my order?"
    finally:
        app.dependency_overrides.clear()


def test_create_message_for_nonexistent_conversation_api(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as client:
            response = client.post(
                f"/api/v1/conversations/{uuid4()}/messages",
                json={
                    "role": "customer",
                    "content": "Hello",
                },
            )

        assert response.status_code == 404
    finally:
        app.dependency_overrides.clear()


def test_list_messages_api(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as client:
            conversation_response = client.post(
                "/api/v1/conversations",
                json={"channel": "web"},
            )
            conversation_id = conversation_response.json()["id"]

            for content in ["First message", "Second message"]:
                client.post(
                    f"/api/v1/conversations/{conversation_id}/messages",
                    json={
                        "role": "customer",
                        "content": content,
                    },
                )

            response = client.get(
                f"/api/v1/conversations/{conversation_id}/messages"
            )

        assert response.status_code == 200
        assert len(response.json()) == 2
    finally:
        app.dependency_overrides.clear()


def test_list_messages_with_pagination_api(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as client:
            conversation_response = client.post(
                "/api/v1/conversations",
                json={"channel": "web"},
            )
            conversation_id = conversation_response.json()["id"]

            for number in range(3):
                client.post(
                    f"/api/v1/conversations/{conversation_id}/messages",
                    json={
                        "role": "customer",
                        "content": f"Message {number + 1}",
                    },
                )

            response = client.get(
                f"/api/v1/conversations/{conversation_id}/messages?skip=1&limit=1"
            )

        assert response.status_code == 200
        assert len(response.json()) == 1
    finally:
        app.dependency_overrides.clear()


def test_get_message_api(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as client:
            conversation_response = client.post(
                "/api/v1/conversations",
                json={"channel": "web"},
            )
            conversation_id = conversation_response.json()["id"]

            create_response = client.post(
                f"/api/v1/conversations/{conversation_id}/messages",
                json={
                    "role": "customer",
                    "content": "Hello GUFFO",
                },
            )
            message_id = create_response.json()["id"]

            response = client.get(
                f"/api/v1/messages/{message_id}"
            )

        assert response.status_code == 200
        assert response.json()["id"] == message_id
        assert response.json()["content"] == "Hello GUFFO"
    finally:
        app.dependency_overrides.clear()


def test_get_nonexistent_message_api(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as client:
            response = client.get(
                f"/api/v1/messages/{uuid4()}"
            )

        assert response.status_code == 404
    finally:
        app.dependency_overrides.clear()
