import time

from selenium.webdriver.common.by import By


def test_valid_login(driver):
    driver.get("https://www.saucedemo.com")
    current_url =driver.current_url
    driver.find_element(By.ID,"user-name").send_keys("standard_user")
    driver.find_element(By.XPATH,"//input[@placeholder='Password']").send_keys("secret_sauce")
    driver.find_element(By.CSS_SELECTOR,".submit-button").click()
    time.sleep(5)
    page_title = driver.find_element(By.CLASS_NAME,"title").text

    assert "inventory" in current_url
    assert page_title == "Products"