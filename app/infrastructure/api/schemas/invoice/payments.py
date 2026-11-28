from datetime import date
from decimal import Decimal

from app.infrastructure.api.schemas.base import DomainSchemaIn


class PaymentsSchemaIn(DomainSchemaIn):
    """Schema carrying banking details and the amount to pay."""

    iban: str
    amount_to_pay: Decimal
    currency: str
    variable_symbol: str | None = None
    due_date: date
