from dataclasses import asdict

from app.application.constants.document_formats import DocumentFormat
from app.application.constants.templates.design.invoice.invoice import (
    InvoiceDesign,
)
from app.application.dto.invoice.invoice import InvoiceIn
from app.application.dto.invoice.print_invoice import PrintInvoiceOut
from app.application.exceptions.printing import InvalidDocumentDataError
from app.application.format.invoice.invoice import format_invoice
from app.application.ports.document_renderer import DocumentRenderer
from app.application.ports.template_engine import TemplateEngine
from app.domain.invoices.entities.customer import Customer
from app.domain.invoices.entities.invoice import Invoice
from app.domain.invoices.entities.invoice_item import InvoiceItem
from app.domain.invoices.entities.payments import Payments
from app.domain.invoices.entities.supplier import Supplier
from app.domain.shared.exceptions.validation import DomainValidationError
from app.domain.shared.validation import build_part


class PrintInvoice:

    def __init__(
        self,
        template_engine: TemplateEngine,
        document_renderer: DocumentRenderer,
    ) -> None:
        """
        Initialize use-case

        Args:
            template_engine: Engine filling the document templates
            document_renderer: Renderer of the filled template
        """
        self.template_engine = template_engine
        self.document_renderer = document_renderer

    def execute(self, dto: InvoiceIn) -> PrintInvoiceOut:
        """
        Print an invoice (UC-1): validate the supplied data, format it
        (`format_invoice`), fill the template and render the document.
        Nothing is stored.

        Args:
            dto: Supplied invoice data

        Returns:
            Printed invoice

        Raises:
            InvalidDocumentDataError: If the data is invalid; nothing is
             filled or rendered (BR-2)
        """
        
        try:
            supplier = build_part(Supplier, **asdict(dto.supplier))
            customer = build_part(Customer, **asdict(dto.customer))
            items = [
                build_part(InvoiceItem, f"items[{index}]", **asdict(item))
                for index, item in enumerate(dto.items)
            ]
            payments = build_part(Payments, **asdict(dto.payments))

            invoice = Invoice.create(
                number=dto.number,
                issue_date=dto.issue_date,
                supplier=supplier,
                customer=customer,
                items=items,
                payments=payments,
            )
        except DomainValidationError as e:
            raise InvalidDocumentDataError(e.problem) from e

        formatted_invoice = format_invoice(invoice)

        document = self.template_engine.fill(
            InvoiceDesign.CLASSIC.value, formatted_invoice
        )

        content = self.document_renderer.render(document, DocumentFormat.PDF)

        return PrintInvoiceOut(
            filename=f"invoice-{invoice.number}.{DocumentFormat.PDF}",
            content=content,
            document_format=DocumentFormat.PDF,
        )
