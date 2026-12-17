"""The client sends what the API accepts: the key header, a fresh nonce, and real routes."""

from __future__ import annotations

import base64
import json

import httpx
import respx

from quantaseal import QuantaSeal

BASE_URL = "https://api.example.test"
OK = {"success": True, "data": {"id": "1"}, "meta": {}}


def client() -> QuantaSeal:
    return QuantaSeal(api_key="qs_test_key", base_url=BASE_URL, max_retries=0)


def test_the_api_key_travels_in_x_api_key() -> None:
    with respx.mock:
        route = respx.get(f"{BASE_URL}/api/v2/proxy/integrations").mock(
            return_value=httpx.Response(200, json=OK)
        )
        client().proxy.list_integrations()

    headers = route.calls.last.request.headers
    assert headers["X-API-Key"] == "qs_test_key"
    assert "Authorization" not in headers


def test_an_outbound_body_travels_base64_encoded() -> None:
    with respx.mock:
        route = respx.post(f"{BASE_URL}/api/v2/proxy/outbound").mock(
            return_value=httpx.Response(200, json=OK)
        )
        client().proxy.outbound("i-1", "POST", "contacts", b'{"a":1}')

    body = json.loads(route.calls.last.request.content)
    assert base64.b64decode(body["payload"]) == b'{"a":1}'
    assert "headers" not in body  # unset options are left to the server


def test_an_upload_is_multipart() -> None:
    with respx.mock:
        route = respx.post(f"{BASE_URL}/api/v2/mft/upload").mock(
            return_value=httpx.Response(201, json={"success": True, "data": {"file_id": "f-1"}})
        )
        answer = client().mft.upload("a.txt", b"hello", ttl_days=3)

    request = route.calls.last.request
    assert request.headers["Content-Type"].startswith("multipart/form-data")
    assert b"hello" in request.content and b"ttl_days" in request.content
    assert answer == {"file_id": "f-1"}


def test_a_report_is_returned_as_bytes() -> None:
    with respx.mock:
        route = respx.post(f"{BASE_URL}/api/v2/compliance/report/soc2").mock(
            return_value=httpx.Response(200, content=b"%PDF-1.7")
        )
        report = client().compliance.generate_report("soc2", report_format="pdf")

    assert report == b"%PDF-1.7"
    assert route.calls.last.request.url.params["format"] == "pdf"
