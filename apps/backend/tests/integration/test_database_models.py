from app.db.models import Conversation, Customer, Message, Order
from app.db.session import Base


def test_all_database_models_are_registered():
    expected_tables = {
        "customers",
        "conversations",
        "messages",
        "orders",
        "workflows",
    }

    actual_tables = set(Base.metadata.tables.keys())

    assert actual_tables == expected_tables


def test_customer_relationships_are_configured():
    assert hasattr(Customer, "conversations")
    assert hasattr(Customer, "orders")


def test_conversation_relationships_are_configured():
    assert hasattr(Conversation, "customer")
    assert hasattr(Conversation, "messages")


def test_message_relationship_is_configured():
    assert hasattr(Message, "conversation")


def test_order_relationship_is_configured():
    assert hasattr(Order, "customer")