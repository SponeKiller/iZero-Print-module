from enum import StrEnum


class InvoiceLabel(StrEnum):
    """Labels of the invoice."""

    TITLE = "Faktura"
    NUMBER = "Číslo faktury"
    ISSUE_DATE = "Datum vystavení"
    SUPPLIER = "Dodavatel"
    CUSTOMER = "Odběratel"
    ITEMS = "Položky"
    PAYMENTS = "Platební údaje"
