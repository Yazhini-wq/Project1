from .base_page import BasePage


class LoginPage(BasePage):
    """Page Object for https://the-internet.herokuapp.com/login"""

    path = "/login"

    def __init__(self, page):
        super().__init__(page)
        self.username_input = page.locator("#username")
        self.password_input = page.locator("#password")
        self.submit_button = page.locator("button[type='submit']")
        self.flash_message = page.locator("#flash")
        self.logout_button = page.locator("a.button[href='/logout']")

    def login(self, username: str, password: str) -> "LoginPage":
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.submit_button.click()
        return self

    def logout(self) -> "LoginPage":
        self.logout_button.click()
        return self

    def get_flash_text(self) -> str:
        return self.flash_message.inner_text()
