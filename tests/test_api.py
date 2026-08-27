"""
Flow 2: API data fetching.

Target: https://jsonplaceholder.typicode.com (free public REST sandbox)
Demonstrates a non-UI flow driven through Playwright's APIRequestContext.
"""
from pages.api_client import ApiClient


def test_get_post_returns_expected_fields(api_request_context):
    client = ApiClient(api_request_context)

    result = client.get_post(1)

    assert result["ok"] is True
    assert result["status"] == 200
    assert result["body"]["id"] == 1
    assert "title" in result["body"]
    assert "body" in result["body"]


def test_create_post_returns_201(api_request_context):
    client = ApiClient(api_request_context)

    result = client.create_post(
        title="Portfolio Test",
        body="Created by the pytest-playwright API flow.",
        user_id=1,
    )

    assert result["status"] == 201
    assert result["body"]["title"] == "Portfolio Test"
    assert result["body"]["userId"] == 1
