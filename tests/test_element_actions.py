import time

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By


def test_element_actions(driver):
    driver.get("https://www.saucedemo.com")
    time.sleep(2)

    username=driver.find_element(By.ID,"user-name")
    print("\n placeholder:", username.get_attribute("placeholder"))
    print("visible?",username.is_displayed())
    print("enabled?",username.is_enabled())
    username.send_keys("wrong-name")
    print("value typed:",username.get_attribute("value"))

    username.send_keys(Keys.COMMAND + "a")
    username.send_keys(Keys.BACKSPACE)

    print("value after clear:",username.get_attribute("value"))
    driver.find_element(By.ID,"login-button").click()
    error = driver.find_element(By.XPATH,"//h3[@role='alert']")
    print("Error text", error.text)
    assert error.text == "Epic sadface: Username is required"

    username.send_keys(Keys.COMMAND + "a")
    username.send_keys(Keys.BACKSPACE)


