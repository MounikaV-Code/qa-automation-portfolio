import time
from selenium.webdriver.common.by import By


def test_new_window(driver):
    driver.get("https://the-internet.herokuapp.com/windows")

    # 1. Remember the first tab's ID, so we can come back later
    first_tab = driver.current_window_handle
    print("\nFirst tab ID:", first_tab)

    # 2. Click the link → a new tab opens (but Selenium is still on the first tab)
    driver.find_element(By.LINK_TEXT, "Click Here").click()
    time.sleep(2)

    # 3. See all tab IDs: there are now 2
    all_tabs = driver.window_handles
    print("All tab IDs:", all_tabs)

    # 4. Switch to the tab that is NOT the first one
    # for tab in all_tabs:
    #     if tab != first_tab:
    #         driver.switch_to.window(tab)

    # 5. Now Selenium is on the new tab
    heading = driver.find_element(By.TAG_NAME, "h3").text
    print("New tab says:", heading)
    assert heading == "New Window"

    # 6. Close the new tab and go back to the first one
    driver.close()
    driver.switch_to.window(first_tab)
    print("Back on:", driver.title)

    assert driver.current_window_handle == first_tab

