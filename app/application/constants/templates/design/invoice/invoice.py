from enum import Enum

from app.application.constants.templates.components.invoice.customer import (
    CustomerComponent,
)
from app.application.constants.templates.components.invoice.invoice import (
    InvoiceComponent,
)
from app.application.constants.templates.components.invoice.invoice_item import (
    InvoiceItemComponent,
)
from app.application.constants.templates.components.invoice.payments import (
    PaymentsComponent,
)
from app.application.constants.templates.components.invoice.supplier import (
    SupplierComponent,
)
from app.application.constants.templates.components.shared.address import (
    AddressComponent,
)
from app.application.constants.templates.components.shared.document import (
    DocumentComponent,
)
from app.application.constants.templates.variants.invoice.customer import (
    CustomerVariant,
)
from app.application.constants.templates.variants.invoice.invoice import (
    InvoiceVariant,
)
from app.application.constants.templates.variants.invoice.invoice_item import (
    InvoiceItemVariant,
)
from app.application.constants.templates.variants.invoice.payments import (
    PaymentsVariant,
)
from app.application.constants.templates.variants.invoice.supplier import (
    SupplierVariant,
)
from app.application.constants.templates.variants.shared.address import (
    AddressVariant,
)
from app.application.constants.templates.variants.shared.document import (
    DocumentVariant,
)


class InvoiceDesign(Enum):
    """
    Designs of the invoice. A design chooses the type of the document
    (which brings its header and footer), the layout of the invoice and
    the visual variant of each of its children.
    """

    CLASSIC = DocumentComponent(
        variant=DocumentVariant.STANDARD,
        content=InvoiceComponent(
            variant=InvoiceVariant.CLASSIC,
            supplier=SupplierComponent(
                variant=SupplierVariant.PLAIN,
                address=AddressComponent(variant=AddressVariant.LINES),
            ),
            customer=CustomerComponent(
                variant=CustomerVariant.PLAIN,
                address=AddressComponent(variant=AddressVariant.LINES),
            ),
            items=InvoiceItemComponent(variant=InvoiceItemVariant.TABLE),
            payments=PaymentsComponent(variant=PaymentsVariant.TABLE),
        ),
    )
