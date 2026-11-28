from decimal import Decimal

from app.infrastructure.api.schemas.base import LabeledSchemaIn


class InvoiceItemSchemaIn(LabeledSchemaIn):
    """Schema carrying an invoice item."""

    description: str
    quantity: Decimal
    unit: str | None = None
    unit_price: Decimal
    vat_rate: Decimal | None = None
    total: Decimal
