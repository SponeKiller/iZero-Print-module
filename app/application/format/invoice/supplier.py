from app.application.dto.invoice.supplier import SupplierOut
from app.application.format.shared.address import format_address
from app.domain.invoices.entities.supplier import Supplier


def format_supplier(supplier: Supplier) -> SupplierOut:
    """
    Format a supplier for printing.

    Args:
        supplier: Validated supplier

    Returns:
        Formatted supplier
    """
    return SupplierOut(
        name=supplier.name,
        company_id=(
            supplier.company_id.value
            if supplier.company_id is not None
            else None
        ),
        vat_id=(
            supplier.vat_id.value
            if supplier.vat_id is not None
            else None
        ),
        address=format_address(supplier.address),
    )
