from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from .base_page import BasePage


class InventoryPage(BasePage):
    INVENTORY_LIST = (By.CLASS_NAME, "inventory_list")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    SORT_SELECT = (By.CLASS_NAME, "product_sort_container")
    ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def is_loaded(self):
        return self.is_visible(self.INVENTORY_LIST)

    def add_backpack(self):
        self.click(self.ADD_BACKPACK)

    def open_cart(self):
        self.click(self.CART_LINK)

    def cart_count(self):
        badges = self.find_all(self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def sort_by(self, value):
        Select(self.find(self.SORT_SELECT)).select_by_value(value)

    def prices(self):
        prices = []
        for item in self.find_all(self.ITEM_PRICE):
            prices.append(float(item.text.replace("$", "")))
        return prices

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
