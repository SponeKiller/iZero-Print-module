import importlib
from typing import Any

from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse as _JSONResponse
from pydantic import BaseModel

from app.application.constants.templates import labels
from app.infrastructure.api.schemas.message_id import MessageId


class ResponseContainer[T](BaseModel):
    message_id: MessageId | None = None
    message: str | None = None
    data: T | None = None


class JSONResponse(_JSONResponse):
    """JSONResponse that encodes its content (e.g. ResponseContainer)."""

    def render(self, content: Any) -> bytes:
        return super().render(jsonable_encoder(content))


class LabeledSchemaIn(BaseModel):
    """
    Request schema whose fields are described (OpenAPI) by their labels.
    The labels are found by convention: `CustomerSchemaIn` in
    `schemas/invoice/customer.py` takes `CustomerLabel` in
    `labels/invoice/customer.py`, the field `company_id` the label
    `COMPANY_ID`.
    """

    @classmethod
    def __pydantic_init_subclass__(cls, **kwargs: Any) -> None:
        super().__pydantic_init_subclass__(**kwargs)

        module = cls.__module__.removeprefix(f"{__package__}.")
        label_class = getattr(
            importlib.import_module(f"{labels.__name__}.{module}"),
            f"{cls.__name__.removesuffix('SchemaIn')}Label",
        )
        for field_name, field in cls.model_fields.items():
            field.description = label_class[field_name.upper()].value
        cls.model_rebuild(force=True)
