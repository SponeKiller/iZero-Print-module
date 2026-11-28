from app.infrastructure.api.schemas.base import DomainSchemaIn


class AddressSchemaIn(DomainSchemaIn):
    """Schema carrying an address."""

    street: str
    city: str
    postal_code: str
    country: str
