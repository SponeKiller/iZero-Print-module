from typing import Any

from app.application.exceptions.printing import InvalidDocumentDataError
from app.infrastructure.api.responses.base import error_response
from app.infrastructure.api.responses.shared.document import (
    DOCUMENT_RESPONSE,
)
from app.infrastructure.api.schemas.shared.validation_problem import (
    ValidationProblemSchemaOut,
)

PRINT_INVOICE_RESPONSES: dict[int | str, dict[str, Any]] = {
    **DOCUMENT_RESPONSE,
    **error_response(
        InvalidDocumentDataError, list[ValidationProblemSchemaOut]
    ),
}
