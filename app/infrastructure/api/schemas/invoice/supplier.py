from app.infrastructure.api.schemas.base import DomainSchemaIn
from app.infrastructure.api.schemas.shared.address import AddressSchemaIn


class SupplierSchemaIn(DomainSchemaIn):
    """Schema carrying a supplier."""

    name: str
    company_id: str | None = None
    vat_id: str | None = None
    address: AddressSchemaIn
