from enum import StrEnum


class CustomerLabel(StrEnum):
    """Labels of the customer."""

    TITLE = "Odběratel"
    COMPANY_ID = "IČO"
    VAT_ID = "DIČ"
    NAME = "Název"
    ADDRESS = "Adresa"
