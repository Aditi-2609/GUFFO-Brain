
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.customer import CustomerCreate, CustomerResponse
from app.services.customer_service import (
    DuplicateCustomerReferenceError,
    create_customer,
    get_customer,
    list_customers,
)

router = APIRouter()


@router.post(
    "/customers",
    response_model=CustomerResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_customer_endpoint(
    customer_data: CustomerCreate,
    db: Session = Depends(get_db),
) -> CustomerResponse:
    try:
        customer = create_customer(db, customer_data)
    except DuplicateCustomerReferenceError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc

    return customer


@router.get(
    "/customers",
    response_model=list[CustomerResponse],
)
def list_customers_endpoint(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
) -> list[CustomerResponse]:
    return list_customers(db, skip=skip, limit=limit)


@router.get(
    "/customers/{customer_id}",
    response_model=CustomerResponse,
)
def get_customer_endpoint(
    customer_id: UUID,
    db: Session = Depends(get_db),
) -> CustomerResponse:
    customer = get_customer(db, customer_id)

    if customer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found.",
        )

    return customer
