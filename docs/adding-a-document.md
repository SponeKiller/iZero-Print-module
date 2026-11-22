# Adding a document
This document will describe how to add a new document do Print Module 

## 1. Domain Layer
Separate document on components
Validates data - dtype, length, required ... 

`app/domain/delivery_notes/entities/`

- One entity per part of the document (`DeliveryNote`, `DeliveryItem`,
  ...), built through `create`, which calls `_validate` and then the
  constructor. No `update` - a print request is never changed.
- `_validate` checks only the values supplied by the caller, with the
  functions of `app/domain/shared/validation.py`. The keyword is the
  reported field.
- An entity never builds or checks other entities or value objects; it
  gets them already built.
- Reuse the shared value objects (`Address`, `CompanyId`, `VatId`,
  `Iban`). A new value object is a frozen dataclass validated in
  `__post_init__`.

## 2. Application layer

### A. DTOs and format

`app/application/dto/delivery_note/` -  `<Entity>In` (as supplied) 
and `<Entity>Out` - every component has its own dto (it has to mach 
domain entity)

`app/application/format/delivery_note/` - here is stored how data
will be represented on document.
Folder/file structure reflect how domanin is structured

Reusable parts are in `app/application/format/shared/`

## B. components, variants, labels, design

In `app/application/constants/templates/`, every folder has a subfolder
per document, the same as the domain: `<folder>/delivery_note/` with one
file per entity (`variants/delivery_note/delivery_note.py`, ...).
Reusable parts are in `<folder>/shared/` (address, document, header,
footer).

| Folder | Add |
|--------|-----|
| `variants/` | `DeliveryNoteVariant(StrEnum)` - available variants for certain componenty (`LINES = "lines"`)|
| `labels/` | `DeliveryNoteLabel(StrEnum)` - lables for input text (`TITLE = "Dodací list"`) |
| `components/` | `DeliveryNoteComponent` - here are definition of components `name: ClassVar[str] = "delivery_note/delivery_note"` (path of its templates folder), `labels`, `variant` |
| `design/` | `DeliveryNoteDesign(Enum)` - Here are define how documenty will by structured from components (Parent has to 
be alway DocumentComponent)

## C. the print use case

`app/application/use_cases/delivery_notes/print_delivery_note.py` 

1. Build the domain objects from the DTO inside
   `try: ... except DomainValidationError as e: raise InvalidDocumentDataError(e.problem) from e`.
2. `formatted = format_delivery_note(note)`.
3. `self.template_engine.fill(DeliveryNoteDesign.CLASSIC.value, formatted)`.
4. `self.document_renderer.render(document, DocumentFormat.PDF)`.
5. Return `PrintDeliveryNoteOut(filename=f"delivery-note-{note.number}.pdf", ...)`.

## 3. Infrastructure

### A. Templates

In the templates directory (`app/infrastructure/templates`), the same
subfolders as in the domain: `delivery_note/` and `shared/` (address,
document, footer). Inside, one folder per component (its `name`) and one
set of files per variant:

```
templates/delivery_note/
├── classic.html.jinja       layout: areas on the paper, render(child, data.child)
├── classic.css.jinja        sizes of the areas from dimensions
└── classic.dimensions.json  needs, slots, rows, gap_mm
```

- The parent places its children: `{{ render(component.supplier, data.supplier) }}` in HTML
  and includes their styles with `{{ style(component.supplier) }}` in CSS.
- Texts only from labels (`{{ labels.TITLE }}`), values only from data
  (`{{ data.number }}`).
- Optional data goes to if blocks (`{% if data.vat_id %}`).


`<variant>.dimensions.json` - how much space the component needs and how
it splits it among its children (millimetres):

```json
{
  "needs": { "max_width_mm": 178 },
  "slots": {
    "supplier": { "width_mm": 84, "height_mm": 110 },
    "customer": { "width_mm": 84, "height_mm": 110 },
    "items":    { "width_mm": 178 }
  },
  "rows": [["supplier", "customer"], ["items"]],
  "gap_mm": 10
}
```

- `needs` - the most the component can be wide (required) and high
  (left out when it flows over pages).
- `slots` - the place given to each child, by its attribute name;
  `height_mm` only when the place is limited.
- `rows` - slots from top to bottom, one row = side by side, `gap_mm`
  between them.
- A child must fit its slot and a row must fit its parent.

### B. API

| File | Add |
|------|-----|
| `app/infrastructure/api/schemas/delivery_note/` | Pydantic schemas mirroring the DTO files (`DeliveryNoteSchemaIn`, ...) - shape, types, required |
| `app/infrastructure/api/endpoints/delivery_note/__init__.py` | `router = build_aggregate_router(__file__, __package__, prefix="/delivery-notes", tags=["delivery_note"])` |
| `app/infrastructure/api/endpoints/delivery_note/print_delivery_note.py` | is allway POST method a url is documents/document_type `POST /delivery_notes/classic` : schema -> DTO, run the use case, return `Response` with the PDF and `Content-Disposition: inline; filename*=UTF-8''{quote(result.filename, safe='')}` |
| `app/infrastructure/api/responses/delivery_note/print_delivery_note.py` | `PRINT_DELIVERY_NOTE_RESPONSES = {**DOCUMENT_RESPONSE, **error_response(InvalidDocumentDataError, list[ValidationProblemSchemaOut])}` - passed to the endpoint as `responses=`, shown in Swagger |
| `app/infrastructure/api/router.py` | `router.include_router(delivery_note.router)` |

`InvalidDocumentDataError` is already mapped to 422 `PRINT_INVALID_DATA`
in `app/infrastructure/api/errors/`; a new application error needs its
own `MessageId` (`30xxxxx`), mapping and `error_response(...)` in the
responses of the endpoint.

## 4. Tests

Every layer of the document gets its tests. Rules for all of them:

- Every test file holds its own data - no shared test data module. A
  test checks the values it defined itself.
- The in-memory fakes of the ports are shared by all documents:
  `tests/support/fake_template_engine.py` and
  `tests/support/fake_document_renderer.py`. Both remember what they were
  given and raise the `error` passed to them, if any.
- Tests that print a real PDF need Chromium and fail without it - they
  are never skipped.
- No test needs a database.
- Run everything with `pytest`, one folder with `pytest tests/visual`.

### A. E2E

`tests/e2e/delivery_note/test_print_delivery_note.py` - the HTTP contract through
FastAPI `TestClient`, the renderer replaced by `FakeDocumentRenderer` through
`app.dependency_overrides` (copy `tests/e2e/invoice/test_print_invoice.py`):

- 200: `Content-Type: application/pdf`, `Content-Disposition` with the
  percent-encoded file name, the real template filled with the data
- 422 `PRINT_INVALID_DATA`: invalid value (one problem from the domain),
  missing value or part, wrong type, body that is not JSON - always as
  `{code, field, message}`, nothing rendered
- 500 `SYSTEM_INTERNAL_FAIL`: failing template engine or renderer
- one end-to-end test with the real renderer

### B. Unit

One folder per layer, the tests of one document in its own subfolder
(`tests/unit/<layer>/delivery_note/`):

| Folder | Test file | What it checks |
|--------|-----------|----------------|
| `tests/unit/domain/delivery_note` | `test_delivery_note.py` | Test validation of data  |
| `tests/unit/application/delivery_note` | `test_format_delivery_note.py` - test formating data |
| `tests/unit/application/delivery_note` | `test_print_delivery_note.py` | Test orchestration of document|
| `tests/unit/infrastructure/delivery_note` | `test_jinja_template_engine.py` | Test if output in HTML is correct |

SHARED
| `tests/unit/infrastructure` | `test_component_dimensions.py` and`test_chromium_document_renderer.py`| Test template
dimension or if document renders properly

### C. Visual

`tests/visual/delivery_note/` - one test file per printed PDF (`test_complete_delivery_note.py`). 
Each file holds its data, prints it with the real adapters and calls
`assert_pdf_looks_like(pdf, __file__)` from `tests/visual/compare_pdf.py`.

The approved images are named after the test file: `/delivery_note/images/<test file>.png`,
or `images/<test file>_page_<n>.png` for every page of a longer document.

## 5. Documentation

- New document is documented only by Swagger 

- New featerue is written to technical documentation and here  to /docs  how to work with new feature 
