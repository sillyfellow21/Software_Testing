from tests.pages.login_page import LoginPage
from tests.pages.inventory_page import InventoryPage
from tests.pages.cart_page import CartPage
from tests.pages.checkout_page import CheckoutPage


def test_add_to_cart_and_checkout(driver, base_url):
    login = LoginPage(driver, base_url)
    login.open()
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver, base_url)
    inventory.add_backpack()
    assert inventory.cart_count() == 1

    inventory.open_cart()
    cart = CartPage(driver, base_url)
    assert cart.has_items()
    cart.checkout()

    checkout = CheckoutPage(driver, base_url)
    checkout.fill_info("QA", "Intern", "12345")
    checkout.finish()
    assert checkout.is_complete()
