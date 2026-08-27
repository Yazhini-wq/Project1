"""
API client used by the "API data fetching" flow.

Wraps Playwright's built-in ``APIRequestContext`` so tests interact
with a small, readable client instead of raw request calls. We use
JSONPlaceholder (https://jsonplaceholder.typicode.com) — a free,
public fake REST API sandbox — to demonstrate an API-testing flow
alongside the UI flows that run against the-internet.herokuapp.com.
"""
from __future__ import annotations

from playwright.sync_api import APIRequestContext

API_BASE_URL = "https://jsonplaceholder.typicode.com"


class ApiClient:
    def __init__(self, request_context: APIRequestContext):
        self.request_context = request_context

    def get_post(self, post_id: int) -> dict:
        response = self.request_context.get(f"{API_BASE_URL}/posts/{post_id}")
        response_json = response.json()
        return {"status": response.status, "ok": response.ok, "body": response_json}

    def create_post(self, title: str, body: str, user_id: int) -> dict:
        response = self.request_context.post(
            f"{API_BASE_URL}/posts",
            data={"title": title, "body": body, "userId": user_id},
        )
        return {"status": response.status, "ok": response.ok, "body": response.json()}
