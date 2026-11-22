# Errors and responses

Every response is a `ResponseContainer` (`message_id`, `message`, `data`).

- Use cases raise subclasses of `ApplicationError`.
- `app/infrastructure/api/errors/` maps each of them to a
  (`MessageId`, HTTP status) pair; `main.py` registers one handler for all.
- Endpoints let these errors propagate, so `get_db` rolls the transaction
  back before the response is built.
- An exception is caught only where the code knows how to handle it,
  never "to be safe".
- Every error from UseCase is always from applicationError (
  propagate domainError is not allowed)
- Anything else ends in the global fallback handler: Sentry +
  `SYSTEM_INTERNAL_FAIL` (500).

## OpenAPI (Swagger)

`app/infrastructure/api/responses/` describes the responses of every
endpoint.
(`responses/<entity>/<use_case>.py`, shared parts in `responses/shared/`).

- `error_response(Error, data_type)` takes the status and `MessageId`
  from `APPLICATION_ERRORS` - only the type of `data` is added.
- `DOCUMENT_RESPONSE` - 200 with the PDF and `Content-Disposition`.
- `INTERNAL_FAIL_RESPONSE` (500) is set once for the whole app in
  `main.py`.
- The docstring of the endpoint is its description.

`MessageId` format: 2 digits main entity, 2 digits sub-entity, 3 digits
counter. `90xxxxx` (system) is shared across all iZero services and must
keep the same values as the auth service.
