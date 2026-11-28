from enum import StrEnum


class SupplierLabel(StrEnum):
    """Labels of the supplier."""

    TITLE = "Dodavatel"
    COMPANY_ID = "IČO"
    VAT_ID = "DIČ"
    NAME = "Název"
    ADDRESS = "Adresa"
