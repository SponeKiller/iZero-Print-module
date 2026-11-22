from app.application.dto.invoice.invoice import InvoiceOut
from app.application.format.invoice.customer import format_customer
from app.application.format.invoice.invoice_item import format_invoice_item
from app.application.format.invoice.payments import format_payments
from app.application.format.invoice.supplier import format_supplier
from app.application.format.shared.values import format_date
from app.domain.invoices.entities.invoice import Invoice


def format_invoice(invoice: Invoice) -> InvoiceOut:
    """
    Format an invoice for printing: turn every value into the text that
    is printed. Nothing is validated - the invoice is expected to be
    valid.

    Args:
        invoice: Validated invoice

    Returns:
        Formatted invoice
    """
    return InvoiceOut(
        number=invoice.number,
        issue_date=format_date(invoice.issue_date),
        supplier=format_supplier(invoice.supplier),
        customer=format_customer(invoice.customer),
        items=[format_invoice_item(item) for item in invoice.items],
        payments=format_payments(invoice.payments),
    )
