from app.application.dto.invoice.customer import CustomerOut
from app.application.format.shared.address import format_address
from app.domain.invoices.entities.customer import Customer


def format_customer(customer: Customer) -> CustomerOut:
    """
    Format a customer for printing.

    Args:
        customer: Validated customer

    Returns:
        Formatted customer
    """
    return CustomerOut(
        name=customer.name,
        company_id=(
            customer.company_id.value
            if customer.company_id is not None
            else None
        ),
        vat_id=(
            customer.vat_id.value
            if customer.vat_id is not None
            else None
        ),
        address=format_address(customer.address),
    )
