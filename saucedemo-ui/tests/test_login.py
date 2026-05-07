from tests.pages.login_page import LoginPage
from tests.pages.inventory_page import InventoryPage


def test_login_valid(driver, base_url):
    login = LoginPage(driver, base_url)
    login.open()
    login.login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver, base_url)
    assert inventory.is_loaded()


def test_login_invalid(driver, base_url):
    login = LoginPage(driver, base_url)
    login.open()
    login.login("standard_user", "wrong_password")
    assert "Username and password do not match" in login.error_message()
