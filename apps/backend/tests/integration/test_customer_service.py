
from uuid import uuid4

import pytest

from app.db.models.customer import Customer
from app.schemas.customer import CustomerCreate
from app.services.customer_service import (
    DuplicateCustomerReferenceError,
    create_customer,
    get_customer,
    list_customers,
)


def test_create_customer(db_session):
    customer_data = CustomerCreate(
        name="Service Test Customer",
        email="service.test@guffo.example",
        phone="+919876543210",
        external_reference=f"EXT-{uuid4()}",
    )

    customer = create_customer(db_session, customer_data)

    assert customer.id is not None
    assert customer.name == "Service Test Customer"
    assert customer.email == "service.test@guffo.example"
    assert customer.external_reference == customer_data.external_reference


def test_get_customer(db_session):
    customer = Customer(
        name="Retrieval Test Customer",
        email="retrieval.test@guffo.example",
    )

    db_session.add(customer)
    db_session.flush()

    retrieved_customer = get_customer(db_session, customer.id)

    assert retrieved_customer is not None
    assert retrieved_customer.id == customer.id
    assert retrieved_customer.name == "Retrieval Test Customer"


def test_get_customer_returns_none_when_not_found(db_session):
    retrieved_customer = get_customer(db_session, uuid4())

    assert retrieved_customer is None


def test_list_customers(db_session):
    customer_one = Customer(name="Customer One")
    customer_two = Customer(name="Customer Two")

    db_session.add_all([customer_one, customer_two])
    db_session.flush()

    customers = list_customers(db_session, skip=0, limit=20)

    customer_ids = {customer.id for customer in customers}

    assert customer_one.id in customer_ids
    assert customer_two.id in customer_ids


def test_create_customer_rejects_duplicate_external_reference(db_session):
    external_reference = f"GUFFO-DUPLICATE-{uuid4()}"

    first_customer = CustomerCreate(
        name="First Customer",
        external_reference=external_reference,
    )

    second_customer = CustomerCreate(
        name="Second Customer",
        external_reference=external_reference,
    )

    create_customer(db_session, first_customer)

    with pytest.raises(DuplicateCustomerReferenceError):
        create_customer(db_session, second_customer)
