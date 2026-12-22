from decimal import Decimal

from app.db.models.customer import Customer
from app.db.models.order import Order


def test_create_and_retrieve_order(db_session):
    # Create customer
    customer = Customer(
        name="Order Test Customer",
        email="order.test@guffo.example",
    )

    db_session.add(customer)
    db_session.flush()

    # Create order
    order = Order(
        order_number="GUFFO-TEST-001",
        customer_id=customer.id,
        status="pending",
        currency="INR",
        total_amount=Decimal("2499.50"),
    )

    db_session.add(order)
    db_session.flush()

    order_id = order.id
    customer_id = customer.id

    # Retrieve persisted order
    db_session.expire_all()
    retrieved_order = db_session.get(Order, order_id)

    # Verify order
    assert retrieved_order is not None
    assert retrieved_order.order_number == "GUFFO-TEST-001"
    assert retrieved_order.status == "pending"
    assert retrieved_order.currency == "INR"
    assert retrieved_order.total_amount == Decimal("2499.50")

    # Verify customer relationship
    assert retrieved_order.customer.id == customer_id
    assert retrieved_order.customer.name == "Order Test Customer"