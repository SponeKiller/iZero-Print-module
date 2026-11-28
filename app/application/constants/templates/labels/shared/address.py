from enum import StrEnum


class AddressLabel(StrEnum):
    """Labels of the address."""

    STREET = "Ulice"
    CITY = "Město"
    POSTAL_CODE = "PSČ"
    COUNTRY = "Země"
