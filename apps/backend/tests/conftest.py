
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import settings


@pytest.fixture
def db_session():
    engine = create_engine(
        settings.DATABASE_URL,
        pool_pre_ping=True,
    )

    testing_session = sessionmaker(
        bind=engine,
        autoflush=False,
        autocommit=False,
        join_transaction_mode="create_savepoint",
    )

    connection = engine.connect()
    transaction = connection.begin()
    session = testing_session(bind=connection)

    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()
        engine.dispose()


@pytest.fixture
def concurrent_sessions():
    engine = create_engine(
        settings.DATABASE_URL,
        pool_pre_ping=True,
    )

    session_factory = sessionmaker(
        bind=engine,
        class_=Session,
        autoflush=False,
        autocommit=False,
    )

    session_one = session_factory()
    session_two = session_factory()

    try:
        yield session_one, session_two

    finally:
        session_one.close()
        session_two.close()
        engine.dispose()
