from app.infrastructure.api.schemas.base import LabeledSchemaIn


class AddressSchemaIn(LabeledSchemaIn):
    """Schema carrying an address."""

    street: str
    city: str
    postal_code: str
    country: str
