from .base_page import BasePage


class CheckboxesPage(BasePage):
    """Page Object for https://the-internet.herokuapp.com/checkboxes

    Used as the UI-verification flow: assert initial state, toggle
    checkboxes and verify the resulting checked/unchecked state.
    """

    path = "/checkboxes"

    def __init__(self, page):
        super().__init__(page)
        self.checkboxes = page.locator("#checkboxes input[type='checkbox']")

    def is_checked(self, index: int) -> bool:
        return self.checkboxes.nth(index).is_checked()

    def toggle(self, index: int) -> "CheckboxesPage":
        self.checkboxes.nth(index).click()
        return self

    def count(self) -> int:
        return self.checkboxes.count()
