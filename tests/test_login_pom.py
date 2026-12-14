import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    assert InventoryPage(driver).get_title() == "Products"


@pytest.mark.smoke
def test_slow_user(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("performance_glitch_user", "secret_sauce")
    assert InventoryPage(driver).get_title() == "Products"





