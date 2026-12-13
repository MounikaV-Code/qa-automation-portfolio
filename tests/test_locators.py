import time
from selenium.webdriver.common.by import By


def test_locator_strategies(driver):
    driver.get("https://www.saucedemo.com")
    time.sleep(2)

    driver.find_element(By.CSS_SELECTOR,"input[data-test='username']").send_keys("standard_user")
    driver.find_element(By.XPATH,"//form/div[2]/input").send_keys("secret_sauce")
    driver.find_element(By.XPATH,"//form/input").click()
    time.sleep(2)
    products = driver.find_elements(By.CSS_SELECTOR,".inventory_item")
    assert len(products) == 6

    name = driver.find_element(By.XPATH,"//div[text()='Sauce Labs Backpack']").text
    print("Found Product:", name)

    driver.find_element(By.XPATH,"//button[contains(@id,'backpack')]").click()
    cart = driver.find_element(By.CSS_SELECTOR,".shopping_cart_link").text

    assert cart == "1"



