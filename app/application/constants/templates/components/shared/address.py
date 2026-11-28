from dataclasses import dataclass
from typing import ClassVar

from app.application.constants.templates.labels.shared.address import (
    AddressLabel,
)
from app.application.constants.templates.variants.shared.address import (
    AddressVariant,
)


@dataclass(frozen=True)
class AddressComponent:
    """
    Component printing an address.

    Attributes:
        variant: Visual variant of the address.
    """

    name: ClassVar[str] = "shared/address"
    labels: ClassVar[type[AddressLabel]] = AddressLabel

    variant: AddressVariant
