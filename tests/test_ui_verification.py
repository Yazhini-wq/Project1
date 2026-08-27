"""
Flow 3: UI verification (checkboxes + dropdown).

Target: https://the-internet.herokuapp.com/checkboxes
        https://the-internet.herokuapp.com/dropdown
"""
from pages.checkboxes_page import CheckboxesPage
from pages.dropdown_page import DropdownPage


def test_checkboxes_default_state(page):
    checkboxes_page = CheckboxesPage(page).open()

    assert checkboxes_page.count() == 2
    assert checkboxes_page.is_checked(0) is False
    assert checkboxes_page.is_checked(1) is True


def test_toggling_checkboxes_flips_their_state(page):
    checkboxes_page = CheckboxesPage(page).open()

    checkboxes_page.toggle(0)
    checkboxes_page.toggle(1)

    assert checkboxes_page.is_checked(0) is True
    assert checkboxes_page.is_checked(1) is False


def test_dropdown_selection_is_reflected(page):
    dropdown_page = DropdownPage(page).open()

    dropdown_page.select_option("2")

    assert dropdown_page.selected_label() == "Option 2"
