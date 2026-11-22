from datetime import date
from decimal import Decimal

from app.application.constants.characters import NBSP


def format_money(amount: Decimal) -> str:
    """
    Format an amount of money: two decimals, `1 234 567,50`.

    Args:
        amount: Amount of money

    Returns:
        Printed amount
    """
    return f"{amount:,.2f}".replace(",", NBSP).replace(".", ",")


def format_number(number: Decimal) -> str:
    """
    Format a number that is not money: no trailing zeros, `2,5`.

    Args:
        number: Number

    Returns:
        Printed number
    """
    return f"{number.normalize():,f}".replace(",", NBSP).replace(".", ",")


def format_date(value: date) -> str:
    """
    Format a date: `2.11.2026`.

    Args:
        value: Date

    Returns:
        Printed date
    """
    return f"{value.day}.{value.month}.{value.year}"
