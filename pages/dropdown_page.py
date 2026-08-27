from .base_page import BasePage


class DropdownPage(BasePage):
    """Page Object for https://the-internet.herokuapp.com/dropdown

    A second UI-verification flow: select an option and verify it
    becomes the selected value.
    """

    path = "/dropdown"

    def __init__(self, page):
        super().__init__(page)
        self.dropdown = page.locator("#dropdown")

    def select_option(self, value: str) -> "DropdownPage":
        self.dropdown.select_option(value)
        return self

    def selected_label(self) -> str:
        return self.dropdown.locator("option:checked").inner_text()
