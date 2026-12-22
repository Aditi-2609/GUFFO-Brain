
from datetime import UTC, datetime
from uuid import uuid4

import pytest
from pydantic import ValidationError

from app.schemas.customer import CustomerCreate, CustomerResponse


def test_customer_create_with_valid_data():
    customer = CustomerCreate(
        name="Test Customer",
        email="test@example.com",
        phone="+919876543210",
        external_reference="EXT-001",
    )

    assert customer.name == "Test Customer"
    assert customer.email == "test@example.com"
    assert customer.external_reference == "EXT-001"


def test_customer_create_without_optional_fields():
    customer = CustomerCreate()

    assert customer.name is None
    assert customer.email is None
    assert customer.phone is None
    assert customer.external_reference is None


def test_customer_create_rejects_invalid_email():
    with pytest.raises(ValidationError):
        CustomerCreate(
            name="Test Customer",
            email="invalid-email",
        )


def test_customer_response_from_attributes():
    customer_id = uuid4()
    now = datetime.now(UTC)

    database_customer = type(
        "DatabaseCustomer",
        (),
        {
            "id": customer_id,
            "name": "Test Customer",
            "email": "test@example.com",
            "phone": "+919876543210",
            "external_reference": "EXT-001",
            "created_at": now,
            "updated_at": now,
        },
    )()

    response = CustomerResponse.model_validate(database_customer)

    assert response.id == customer_id
    assert response.name == "Test Customer"
    assert response.email == "test@example.com"
    assert response.external_reference == "EXT-001"
