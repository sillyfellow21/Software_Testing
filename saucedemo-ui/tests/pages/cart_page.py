from selenium.webdriver.common.by import By
from .base_page import BasePage


class CartPage(BasePage):
    CART_ITEM = (By.CLASS_NAME, "cart_item")
    CHECKOUT = (By.ID, "checkout")
    REMOVE_BACKPACK = (By.ID, "remove-sauce-labs-backpack")

    def has_items(self):
        return len(self.find_all(self.CART_ITEM)) > 0

    def checkout(self):
        self.click(self.CHECKOUT)

    def remove_backpack(self):
        self.click(self.REMOVE_BACKPACK)
