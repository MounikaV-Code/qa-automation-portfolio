from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


# Page 1: login

def test_add_backpack_to_cart(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

  # Page 2: products
    inventory_page = InventoryPage(driver)
    assert inventory_page.get_title() == "Products"
    assert inventory_page.get_item_count() == 6

    inventory_page.add_backpack_to_cart()
    assert inventory_page.get_cart_count() == "1"


