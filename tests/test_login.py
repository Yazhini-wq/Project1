"""
Flow 1: Login (valid & invalid credentials).

Target: https://the-internet.herokuapp.com/login
"""
import pytest

from pages.login_page import LoginPage

VALID_USERNAME = "tomsmith"
VALID_PASSWORD = "SuperSecretPassword!"


def test_successful_login(page):
    login_page = LoginPage(page).open()
    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    assert "You logged into a secure area" in login_page.get_flash_text()
    assert page.url.endswith("/secure")


def test_invalid_password_shows_error(page):
    login_page = LoginPage(page).open()
    login_page.login(VALID_USERNAME, "wrong-password")

    assert "Your password is invalid!" in login_page.get_flash_text()
    assert page.url.endswith("/login")


def test_invalid_username_shows_error(page):
    login_page = LoginPage(page).open()
    login_page.login("no-such-user", VALID_PASSWORD)

    assert "Your username is invalid!" in login_page.get_flash_text()


def test_logout_returns_to_login_page(page):
    login_page = LoginPage(page).open()
    login_page.login(VALID_USERNAME, VALID_PASSWORD)
    login_page.logout()

    assert page.url.endswith("/login")
