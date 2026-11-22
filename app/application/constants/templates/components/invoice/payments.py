from dataclasses import dataclass
from typing import ClassVar

from app.application.constants.templates.labels.invoice.payments import (
    PaymentsLabel,
)
from app.application.constants.templates.variants.invoice.payments import (
    PaymentsVariant,
)


@dataclass(frozen=True)
class PaymentsComponent:
    """
    Component printing the payments.

    Attributes:
        variant: Visual variant of the payments.
    """

    name: ClassVar[str] = "invoice/payments"
    labels: ClassVar[type[PaymentsLabel]] = PaymentsLabel

    variant: PaymentsVariant
