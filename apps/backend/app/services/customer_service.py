
from uuid import UUID

from sqlalchemy.orm import Session

from app.db.models.customer import Customer
from app.schemas.customer import CustomerCreate


class DuplicateCustomerReferenceError(Exception):
    """Raised when a customer external reference already exists."""


def create_customer(
    db: Session,
    customer_data: CustomerCreate,
) -> Customer:
    if customer_data.external_reference:
        existing_customer = (
            db.query(Customer)
            .filter(
                Customer.external_reference
                == customer_data.external_reference
            )
            .first()
        )

        if existing_customer:
            raise DuplicateCustomerReferenceError(
                "A customer with this external reference already exists."
            )

    customer = Customer(
        name=customer_data.name,
        email=customer_data.email,
        phone=customer_data.phone,
        external_reference=customer_data.external_reference,
    )

    try:
        db.add(customer)
        db.commit()
        db.refresh(customer)
    except Exception:
        db.rollback()
        raise

    return customer


def get_customer(
    db: Session,
    customer_id: UUID,
) -> Customer | None:
    return db.get(Customer, customer_id)


def list_customers(
    db: Session,
    skip: int = 0,
    limit: int = 20,
) -> list[Customer]:
    return (
        db.query(Customer)
        .order_by(Customer.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )
