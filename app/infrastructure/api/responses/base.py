from typing import Any

from app.application.exceptions.base import ApplicationError
from app.infrastructure.api.errors import APPLICATION_ERRORS
from app.infrastructure.api.schemas.base import ResponseContainer
from app.infrastructure.api.schemas.message_id import MessageId

# Responses of an endpoint as shown in OpenAPI (Swagger), by HTTP status


def error_response(
    error: type[ApplicationError],
    data: Any = None,
) -> dict[int, dict[str, Any]]:
    """
    Describe the response to an application error. The status and the
    `MessageId` come from `APPLICATION_ERRORS`, so they are never
    written twice.

    Args:
        error: Application error the endpoint can end with
        data: Type of `data` in the response, None if it has none

    Returns:
        The response by its HTTP status
    """
    message_id, status_code = APPLICATION_ERRORS[error]

    return {
        status_code: {
            "model": ResponseContainer[data],
            "description": message_id.name,
        },
    }


# Unexpected failure answered by the global handler of every endpoint
INTERNAL_FAIL_RESPONSE: dict[int | str, dict[str, Any]] = {
    500: {
        "model": ResponseContainer[None],
        "description": MessageId.SYSTEM_INTERNAL_FAIL.name,
    },
}
