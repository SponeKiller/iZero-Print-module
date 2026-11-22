from app.application.dto.invoice.payments import PaymentsOut
from app.application.format.shared.values import format_date, format_money
from app.domain.invoices.entities.payments import Payments


def format_payments(payments: Payments) -> PaymentsOut:
    """
    Format payments for printing: IBAN in groups of four, amount as
    money, due date as a date.

    Args:
        payments: Validated payments

    Returns:
        Formatted payments
    """
    iban = payments.iban.value

    return PaymentsOut(
        iban=" ".join(iban[i:i + 4] for i in range(0, len(iban), 4)),
        amount_to_pay=format_money(payments.amount_to_pay),
        currency=payments.currency,
        variable_symbol=payments.variable_symbol,
        due_date=format_date(payments.due_date),
    )
