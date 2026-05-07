from tests.pages.login_page import LoginPage
from tests.pages.inventory_page import InventoryPage


def test_sort_by_price_low_high(driver, base_url):
    login = LoginPage(driver, base_url)
    login.open()
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver, base_url)
    inventory.sort_by("lohi")
    prices = inventory.prices()
    assert prices == sorted(prices)
