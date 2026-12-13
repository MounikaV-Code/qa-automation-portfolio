import json
import time

import pytest
from selenium.webdriver.common.by import By

from tests.test_login_negative import get_error


with open("test_data/login_data.json") as f:
       LOGIN_DATA = json.load(f)

@pytest.mark.parametrize("data" , LOGIN_DATA, ids=[d["id"] for d in LOGIN_DATA])
def test_login(driver, data):
       driver.get("https://www.saucedemo.com")
       time.sleep(2)
       driver.find_element(By.ID, "user-name").send_keys(data["username"])
       driver.find_element(By.XPATH, "//input[@placeholder='Password']").send_keys(data["password"])
       driver.find_element(By.CSS_SELECTOR, ".submit-button").click()
       if data["error"] == "" :
              assert "inventory" in driver.current_url
       else:
              error = driver.find_element(By.XPATH,"//h3[@role='alert']").text
              assert error == data["error"]
              assert "inventory" not in data["error"]










