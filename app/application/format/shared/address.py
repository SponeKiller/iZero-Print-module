from app.application.dto.shared.address import AddressOut
from app.domain.shared.value_objects.address import Address


def format_address(address: Address) -> AddressOut:
    """
    Format an address for printing.

    Args:
        address: Validated address

    Returns:
        Formatted address
    """
    return AddressOut(
        street=address.street,
        city=address.city,
        postal_code=address.postal_code,
        country=address.country,
    )
