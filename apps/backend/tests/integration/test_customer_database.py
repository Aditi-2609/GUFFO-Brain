from app.db.models.customer import Customer


def test_create_and_retrieve_customer(db_session):
    # Arrange: create a customer
    customer = Customer(
        name="Test Customer",
        email="test.customer@guffo.example",
        phone="+919876543210",
    )

    # Act: insert the customer into PostgreSQL
    db_session.add(customer)
    db_session.flush()

    customer_id = customer.id

    # Force SQLAlchemy to retrieve the record from the database
    db_session.expire_all()
    retrieved_customer = db_session.get(Customer, customer_id)

    # Assert: verify the retrieved record
    assert retrieved_customer is not None
    assert retrieved_customer.id == customer_id
    assert retrieved_customer.name == "Test Customer"
    assert retrieved_customer.email == "test.customer@guffo.example"
    assert retrieved_customer.phone == "+919876543210"