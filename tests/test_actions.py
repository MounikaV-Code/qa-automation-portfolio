import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains


def test_hover(driver):
    driver.get("https://the-internet.herokuapp.com/hovers")

    # 1. Find all 3 pictures (a list), take the first one [0]
    pictures = driver.find_elements(By.CLASS_NAME, "figure")
    first_picture = pictures[0]

    # 2. Before hovering, the caption is hidden
    caption = driver.find_element(By.CSS_SELECTOR, ".figcaption h5")
    print("\nVisible before hover?", caption.is_displayed())

    # 3. Hover the mouse over the picture
    actions = ActionChains(driver)
    actions.move_to_element(first_picture).perform()
    time.sleep(1)

    # 4. After hovering, the caption shows
    print("Visible after hover?", caption.is_displayed())
    print("Caption says:", caption.text)
    assert caption.text == "name: user1"