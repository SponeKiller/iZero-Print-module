from app.infrastructure.api.schemas.base import DomainSchemaIn
from app.infrastructure.api.schemas.shared.address import AddressSchemaIn


class CustomerSchemaIn(DomainSchemaIn):
    """Schema carrying a customer."""

    name: str
    company_id: str | None = None
    vat_id: str | None = None
    address: AddressSchemaIn
