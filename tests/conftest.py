"""
Shared pytest fixtures.

pytest-playwright already provides `page` and `base_url` fixtures
(base_url is read from pytest.ini's --base-url option). We add a
convenience fixture for the API-fetching flow.
"""
import pytest
from playwright.sync_api import APIRequestContext


@pytest.fixture()
def api_request_context(playwright) -> APIRequestContext:
    request_context = playwright.request.new_context()
    yield request_context
    request_context.dispose()
