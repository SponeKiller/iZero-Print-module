from app.application.dto.invoice.invoice_item import InvoiceItemOut
from app.application.format.shared.values import format_money, format_number
from app.domain.invoices.entities.invoice_item import InvoiceItem


def format_invoice_item(item: InvoiceItem) -> InvoiceItemOut:
    """
    Format an invoice item for printing: quantity and VAT rate as
    numbers, unit price and total as money.

    Args:
        item: Validated invoice item

    Returns:
        Formatted invoice item
    """
    return InvoiceItemOut(
        description=item.description,
        quantity=format_number(item.quantity),
        unit=item.unit,
        unit_price=format_money(item.unit_price),
        vat_rate=(
            format_number(item.vat_rate)
            if item.vat_rate is not None
            else None
        ),
        total=format_money(item.total),
    )
