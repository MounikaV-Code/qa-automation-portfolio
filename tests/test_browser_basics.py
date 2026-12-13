import time


def test_browser_commands(driver):
    driver.get("https://www.saucedemo.com")
    print("\nTitle:", driver.title)              # text in the browser tab
    print("URL:", driver.current_url)            # address bar

    driver.get("https://www.saucedemo.com/inventory.html")
    time.sleep(2)
    print("URL after 2nd page:", driver.current_url)

    driver.back()                                # browser Back button
    print("URL after back:", driver.current_url)

    driver.refresh()                             # reload the page
    assert driver.title == "Swag Labs"