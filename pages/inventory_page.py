from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    BACKPACK_ADD_BUTTON = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def get_title(self):
        return self.get_text(self.TITLE) # waits until the title is visible

    def get_item_count(self):
        self.get_title()    # wait for the page first...
        return len(self.driver.find_elements(*self.ITEMS)) #then count

    def add_backpack_to_cart(self):
        self.click(self.BACKPACK_ADD_BUTTON)
    def get_cart_count(self):
        return self.get_text(self.CART_BADGE)

