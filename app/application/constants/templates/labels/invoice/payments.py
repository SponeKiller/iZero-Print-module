from enum import StrEnum


class PaymentsLabel(StrEnum):
    """Labels of the payments."""

    DUE_DATE = "Datum splatnosti"
    IBAN = "IBAN"
    VARIABLE_SYMBOL = "Variabilní symbol"
    AMOUNT_TO_PAY = "Celkem k úhradě"
    CURRENCY = "Měna"
