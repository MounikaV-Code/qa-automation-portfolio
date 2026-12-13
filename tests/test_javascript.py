import time
from selenium.webdriver.common.by import By


def test_scroll_with_js(driver):
    driver.get("https://the-internet.herokuapp.com/large")

    # 1. Ask the browser: how far down are we? (0 = top of the page)
    position = driver.execute_script("return window.pageYOffset;")
    print("\nScroll position at start:", position)

    # 2. Find the table at the bottom, and scroll until it is on screen
    table = driver.find_element(By.ID, "large-table")
    driver.execute_script("arguments[0].scrollIntoView();", table)
    time.sleep(1)

    # 3. Ask again: we should be much further down now
    position = driver.execute_script("return window.pageYOffset;")
    print("Scroll position after scroll:", position)
    assert position > 0

    # 4. Read the page title using JavaScript
    title = driver.execute_script("return document.title;")
    print("Title from JavaScript:", title)