import time

import pytest
from selenium.webdriver.common.by import By

URL = "https://www.saucedemo.com"
def login(driver, username, password):
    driver.get(URL)
    driver.find_element(By.ID,"user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()
    print("\nTyped:", driver.find_element(By.ID, "user-name").get_attribute("value"),
          "|", driver.find_element(By.ID, "password").get_attribute("value"))

def get_error(driver):
    return driver.find_element(By.XPATH,"//h3[@role='alert']").text

@pytest.mark.regression
def test_wrong_password(driver):
    login(driver,"standard_user", "wrong_pass")
    assert get_error(driver) == "Epic sadface: Username and password do not match any user in this service"
    assert "inventory" not in driver.current_url



@pytest.mark.regression
def test_locked_out_user(driver):
    login(driver, "locked_out_user", "secret_sauce")
    assert get_error(driver) == "Epic sadface: Sorry, this user has been locked out."
@pytest.mark.regression
def test_inventory_needs_login(driver):
    driver.get(URL + "/inventory.html")
    time.sleep(2)
    assert "inventory" not in driver.current_url
    assert "Epic sadface: You can only access '/inventory.html' when you are logged in" in get_error(driver)



