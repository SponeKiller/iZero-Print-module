from dataclasses import replace
from decimal import Decimal
from typing import Any

from app.domain.shared.exceptions.validation import (
    DomainValidationError,
    ProblemCode,
    ValidationProblem,
)

# The checked value is passed as a keyword argument and its name is the
# name of the field reported in the problem, so the name is never written
# twice:
#
#     validate_text(description=description, max_length=200)
#
# Only the length is checked (and that a required string is not blank),
# never whether the value is correct - except values that must not hold
# whitespace (IBAN).


def validate_text(
    *,
    max_length: int,
    required: bool = True,
    **field: str | None,
) -> None:
    """
    Checks a string.

    Args:
        max_length: Maximum number of characters.
        required: Whether the value has to be a non-blank string; an
         optional value may be None or blank.
        field: The checked value under the name of its field.

    Raises:
        DomainValidationError: If the value is blank although required or
         is too long.
    """
    ((name, value),) = field.items()

    if value is None or not value.strip():
        if required:
            _fail(ProblemCode.REQUIRED, name, "Is required.")
        return

    if len(value) > max_length:
        _fail(
            ProblemCode.TOO_LONG,
            name,
            f"Must have at most {max_length} characters.",
        )


def validate_decimal(
    *,
    max_digits: int,
    max_decimal_places: int | None = None,
    **field: Decimal | None,
) -> None:
    """
    Checks a decimal number. Only the space it takes is checked: the
    number of its digits, before and after the decimal point together,
    and optionally the number of digits after the point (trailing zeros
    after the point and the sign do not count).

    Args:
        max_digits: Maximum number of digits in total.
        max_decimal_places: Maximum number of digits after the point,
         None if not limited.
        field: The checked value under the name of its field; None (an
         optional value that was not supplied) is not checked.

    Raises:
        DomainValidationError: If the value has too many digits or too
         many digits after the point.
    """
    ((name, value),) = field.items()

    if value is None:
        return

    _, digits, exponent = Decimal(value).normalize().as_tuple()
    # 0.5 has one digit before the point (the zero)
    integer_digits = max(len(digits) + exponent, 1)
    decimal_digits = max(-exponent, 0)

    if integer_digits + decimal_digits > max_digits:
        _fail(
            ProblemCode.TOO_LONG,
            name,
            f"Must have at most {max_digits} digits.",
        )

    if max_decimal_places is not None and decimal_digits > max_decimal_places:
        _fail(
            ProblemCode.TOO_LONG,
            name,
            f"Must have at most {max_decimal_places} decimal places.",
        )


def validate_no_whitespace(**field: str) -> None:
    """
    Checks that a string holds no whitespace.

    Args:
        field: The checked value under the name of its field.

    Raises:
        DomainValidationError: If the value holds a whitespace character.
    """
    ((name, value),) = field.items()

    if any(character.isspace() for character in value):
        _fail(
            ProblemCode.INVALID_FORMAT,
            name,
            "Must not contain whitespace.",
        )


def build_part[T](
    part: type[T], name: str | None = None, /, **values: Any
) -> T:
    """
    Builds a part (an entity by its `create`, a value object by its
    class) from the supplied values.

    Args:
        part: The class of the part.
        name: Name the part is reported under, by default the lowercase
         name of its class (e.g. `items[0]` for one of a list).
        values: Values of the part.

    Returns:
        The built part.

    Raises:
        DomainValidationError: If a value breaks a rule; its field is
         nested under the name of the part (e.g. `address.street`).
    """
    try:
        return getattr(part, "create", part)(**values)
    except DomainValidationError as e:
        name = name or part.__name__.lower()
        raise DomainValidationError(
            replace(e.problem, field=f"{name}.{e.problem.field}")
        ) from e


def _fail(code: ProblemCode, field: str, message: str) -> None:
    raise DomainValidationError(
        ValidationProblem(code=code, field=field, message=message)
    )
