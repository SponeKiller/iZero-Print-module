# Naming conventions

- A use case is a class with a single `execute()` method, named after a verb
  (`PrintInvoice`).
- DTOs mirror the domain objects: one file per entity (`dto/invoice/supplier.py`
  for `entities/supplier.py`) holding `<Entity>In` / `<Entity>Out`. A DTO that
  belongs to a use case only is named `<UseCase>In` / `<UseCase>Out`.
- Formatting mirrors the DTOs: one file per entity
  (`format/invoice/supplier.py` for `dto/invoice/supplier.py`) holding a
  function `format_<entity>(entity) -> <Entity>Out`. The function of the
  whole document (`format_invoice`) only puts the functions of its parts
  together. Money, numbers and dates are formatted only through
  `format/shared/values.py` (`format_money`, `format_number`,
  `format_date`), never by hand.
- Entities never get their mutable fields set directly from outside -
  changes go through `create` (construction) and `update` (mutation), which
  enforce the entity's invariants. Shared validation lives in a private
  static/class `_validate` method called by both.
- Value objects are frozen dataclasses validated in `__post_init__`.
- `_validate` checks the values supplied by the caller of the service with
  the functions of `app/domain/shared/validation.py`
  (`validate_text(name=name, max_length=100)` - the keyword is the reported
  field); the first rejected value raises `DomainValidationError`.
- An entity never builds another entity and does not check it. `create`
  gets it already built; putting entities together is the job of the use
  case. Value objects are the exception: the entity builds them itself
  from the supplied values (`build_part` for one of more values, so its
  broken rule is reported under its name, e.g. `address.street`).
- Lines are wrapped at 80 characters.
