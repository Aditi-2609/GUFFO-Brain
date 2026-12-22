from app.db.models.conversation import Conversation
from app.db.models.customer import Customer
from app.db.models.message import Message


def test_customer_conversation_and_messages(db_session):
    # Arrange: create a customer
    customer = Customer(
        name="Integration Test Customer",
        email="integration.test@guffo.example",
        phone="+919876543210",
    )

    db_session.add(customer)
    db_session.flush()

    # Create a conversation for this customer
    conversation = Conversation(
        customer_id=customer.id,
        channel="web",
        subject="Order enquiry",
    )

    db_session.add(conversation)
    db_session.flush()

    # Add a message to the conversation
    message = Message(
        conversation_id=conversation.id,
        role="customer",
        content="Where is my order?",
        content_type="text",
    )

    db_session.add(message)
    db_session.flush()

    # Store IDs before refreshing database state
    customer_id = customer.id
    conversation_id = conversation.id
    message_id = message.id

    # Retrieve records from PostgreSQL
    db_session.expire_all()

    retrieved_customer = db_session.get(Customer, customer_id)
    retrieved_conversation = db_session.get(Conversation, conversation_id)
    retrieved_message = db_session.get(Message, message_id)

    # Verify customer
    assert retrieved_customer is not None
    assert retrieved_customer.name == "Integration Test Customer"

    # Verify conversation and its customer relationship
    assert retrieved_conversation is not None
    assert retrieved_conversation.customer_id == customer_id
    assert retrieved_conversation.customer.id == customer_id

    # Verify message and its conversation relationship
    assert retrieved_message is not None
    assert retrieved_message.conversation_id == conversation_id
    assert retrieved_message.conversation.id == conversation_id
    assert retrieved_message.content == "Where is my order?"

    # Verify conversation contains the message
    assert len(retrieved_conversation.messages) == 1
    assert retrieved_conversation.messages[0].id == message_id