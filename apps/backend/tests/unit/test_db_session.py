
import pytest

from app.db import session as db_session_module


class FakeSession:
    def __init__(self):
        self.closed = False

    def close(self):
        self.closed = True


def test_get_db_closes_session_after_request(monkeypatch):
    fake_session = FakeSession()

    monkeypatch.setattr(
        db_session_module,
        "SessionLocal",
        lambda: fake_session,
    )

    dependency = db_session_module.get_db()

    # Start the generator and receive the database session.
    yielded_session = next(dependency)

    assert yielded_session is fake_session
    assert fake_session.closed is False

    # Finish the generator, triggering its finally block.
    with pytest.raises(StopIteration):
        next(dependency)

    assert fake_session.closed is True


def test_get_db_closes_session_when_request_fails(monkeypatch):
    fake_session = FakeSession()

    monkeypatch.setattr(
        db_session_module,
        "SessionLocal",
        lambda: fake_session,
    )

    dependency = db_session_module.get_db()
    next(dependency)

    # Simulate an exception occurring inside the request.
    with pytest.raises(RuntimeError):
        dependency.throw(RuntimeError("Simulated request failure"))

    assert fake_session.closed is True
