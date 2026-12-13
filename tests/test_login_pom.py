
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    assert "inventory" in driver.current_url

def test_locked_user(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")
    assert "locked out" in login_page.get_error()

def test_wrong_password(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "wrong_pass")
    assert "password do not match" in login_page.get_error()

def test_slow_user(driver):
    login_page = LoginPage(driver)

    login_page.open()
    login_page.login("performance_glitch_user","secret_sauce")
    inventory_page = InventoryPage(driver)
    assert inventory_page.get_title() == "Products"
    assert "inventory" in driver.current_url






