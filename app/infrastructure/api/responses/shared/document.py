from typing import Any

# Printed document returned by every print endpoint
DOCUMENT_RESPONSE: dict[int | str, dict[str, Any]] = {
    200: {
        "description": "The printed document",
        "content": {
            "application/pdf": {
                "schema": {"type": "string", "format": "binary"},
            },
        },
        "headers": {
            "Content-Disposition": {
                "description": "inline; filename*=UTF-8''<file name>",
                "schema": {"type": "string"},
            },
        },
    },
}
