import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


def login(driver, username):
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

def test_no_wait(driver):
    login(driver, "performance_glitch_user")
    title = driver.find_element(By.CLASS_NAME,"title").text
    assert title == "Products"

def test_explicit_wait(driver):
    login(driver, "performance_glitch_user")
    start = time.time()
    wait = WebDriverWait(driver,10)
    title = wait.until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "title")))
    print(f"\n Waited {time.time() - start:.1f} seconds")
    assert title.text == "Products"
    wait.until(expected_conditions.element_to_be_clickable((By.ID,"add-to-cart-sauce-labs-backpack"))).click()
    assert driver.find_element(By.CLASS_NAME,"shopping_cart_link").text == "1"



