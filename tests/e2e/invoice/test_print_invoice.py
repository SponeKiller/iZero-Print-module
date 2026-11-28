from contextlib import contextmanager
from typing import Any

import pytest
from fastapi.testclient import TestClient

from app.application.constants.templates.labels.invoice.customer import (
    CustomerLabel,
)
from app.application.constants.templates.labels.invoice.invoice_item import (
    InvoiceItemLabel,
)
from app.infrastructure.api.dependencies.printing import (
    get_document_renderer,
    get_template_engine,
)
from app.infrastructure.api.main import app
from app.infrastructure.api.middleware import http_audit
from app.infrastructure.api.schemas.message_id import MessageId
from tests.support.fake_document_renderer import FakeDocumentRenderer
from tests.support.fake_template_engine import FakeTemplateEngine

URL = "/api/invoices/classic"


def invoice_json() -> dict[str, Any]:
    """Valid invoice data as the JSON body of the print endpoint."""
    return {
        "number": "2026-0042",
        "issue_date": "2026-11-02",
        "supplier": {
            "name": "Dodavatel s.r.o.",
            "company_id": "12345678",
            "vat_id": "CZ12345678",
            "address": {
                "street": "Dlouhá 12",
                "city": "Praha",
                "postal_code": "110 00",
                "country": "Česká republika",
            },
        },
        "customer": {
            "name": "Odběratel a.s.",
            "address": {
                "street": "Krátká 3",
                "city": "Brno",
                "postal_code": "602 00",
                "country": "Česká republika",
            },
        },
        "items": [
            {
                "description": "Konzultace",
                "quantity": "2.5",
                "unit": "h",
                "unit_price": 1200,
                "vat_rate": 21,
                "total": "3630.00",
            },
        ],
        "payments": {
            "iban": "CZ6508000000192000145399",
            "amount_to_pay": "3630.00",
            "currency": "CZK",
            "variable_symbol": "20260042",
            "due_date": "2026-11-16",
        },
    }


@contextmanager
def _no_database():
    raise RuntimeError("tests run without a database")
    yield


@pytest.fixture(autouse=True)
def without_audit_database(monkeypatch):
    # The audit middleware swallows its own failures - make it fail fast
    # instead of trying to reach PostgreSQL.
    monkeypatch.setattr(http_audit, "db_session", _no_database)


@pytest.fixture
def renderer():
    return FakeDocumentRenderer()


@pytest.fixture
def client(renderer):
    app.dependency_overrides[get_document_renderer] = lambda: renderer
    with TestClient(app, raise_server_exceptions=False) as client:
        yield client
    app.dependency_overrides.clear()


def test_valid_invoice_is_returned_as_pdf(client, renderer):
    response = client.post(URL, json=invoice_json())

    assert response.status_code == 200
    assert response.headers["content-type"] == "application/pdf"
    assert response.headers["content-disposition"] == (
        "inline; filename*=UTF-8''invoice-2026-0042.pdf"
    )
    assert response.content.startswith(b"%PDF-fake ")
    # the real template was filled with the supplied data
    assert "2026-0042" in renderer.rendered[0]
    assert "CZ65 0800 0000 1920 0014 5399" in renderer.rendered[0]


def test_file_name_is_encoded_in_the_header(client):
    body = invoice_json()
    body["number"] = 'FV/2026 "42"'

    response = client.post(URL, json=body)

    assert response.status_code == 200
    assert response.headers["content-disposition"] == (
        "inline; filename*=UTF-8''invoice-FV%2F2026%20%2242%22.pdf"
    )


def test_invalid_data_returns_the_problem_and_prints_nothing(
    client, renderer
):
    body = invoice_json()
    body["customer"]["address"]["city"] = "x" * 101
    body["items"][0]["quantity"] = "12345678.901"

    response = client.post(URL, json=body)

    # Each invalid part is reported with the full path of its field
    assert response.status_code == 422
    assert response.json() == {
        "message_id": MessageId.PRINT_INVALID_DATA,
        "message": None,
        "data": [
            {
                "code": "too_long",
                "field": "customer.address.city",
                "message": "Must have at most 100 characters.",
            },
            {
                "code": "too_long",
                "field": "items[0].quantity",
                "message": "Must have at most 10 digits.",
            },
        ],
    }
    assert renderer.rendered == []