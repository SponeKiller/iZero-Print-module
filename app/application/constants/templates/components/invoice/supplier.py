from dataclasses import dataclass
from typing import ClassVar

from app.application.constants.templates.components.shared.address import (
    AddressComponent,
)
from app.application.constants.templates.labels.invoice.supplier import (
    SupplierLabel,
)
from app.application.constants.templates.variants.invoice.supplier import (
    SupplierVariant,
)


@dataclass(frozen=True)
class SupplierComponent:
    """
    Component printing a supplier.

    Attributes:
        variant: Visual variant of the supplier.
        address: Component printing the address of the supplier.
    """

    name: ClassVar[str] = "invoice/supplier"
    labels: ClassVar[type[SupplierLabel]] = SupplierLabel

    variant: SupplierVariant
    address: AddressComponent
