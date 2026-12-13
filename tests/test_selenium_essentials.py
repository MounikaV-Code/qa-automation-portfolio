from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

BASE = "https://the-internet.herokuapp.com"


def test_dropdown(driver):
    driver.get(BASE + "/dropdown")
    dropdown = Select(driver.find_element(By.ID, "dropdown"))
    dropdown.select_by_visible_text("Option 2")
    assert dropdown.first_selected_option.text == "Option 2"


def test_alerts(driver):
    driver.get(BASE + "/javascript_alerts")
    wait = WebDriverWait(driver, 10)

    driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()
    alert = wait.until(EC.alert_is_present())
    print("\nAlert says:", alert.text)
    alert.accept()                                      # click OK

    driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()
    wait.until(EC.alert_is_present()).dismiss()  # click Cancel
    assert driver.find_element(By.ID, "result").text == "You clicked: Cancel"

    driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']").click()
    prompt = wait.until(EC.alert_is_present())
    prompt.send_keys("Mounika")                         # type into the prompt box
    prompt.accept()
    assert driver.find_element(By.ID, "result").text == "You entered: Mounika"


def test_frames(driver):
    driver.get(BASE + "/nested_frames")
    driver.switch_to.frame("frame-top")                 # go INTO the top frame
    driver.switch_to.frame("frame-middle")              # then into the middle frame
    assert driver.find_element(By.ID, "content").text == "MIDDLE"
    driver.switch_to.default_content()                  # back to the main page


def test_multiple_windows(driver):
    driver.get(BASE + "/windows")
    main_window = driver.current_window_handle          # remember the first tab
    driver.find_element(By.LINK_TEXT, "Click Here").click()
    WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))

    for handle in driver.window_handles:                # find the NEW tab
        if handle != main_window:
            driver.switch_to.window(handle)
    assert driver.find_element(By.TAG_NAME, "h3").text == "New Window"

    driver.close()                                      # close only the new tab
    driver.switch_to.window(main_window)                # go back


def test_mouse_hover(driver):
    driver.get(BASE + "/hovers")
    first_image = driver.find_elements(By.CLASS_NAME, "figure")[0]
    ActionChains(driver).move_to_element(first_image).perform()
    caption = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".figcaption h5")))
    assert caption.text == "name: user1"


def test_scroll_and_screenshot(driver):
    driver.get(BASE + "/large")
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")   # JavaScript scroll
    driver.save_screenshot("bottom_of_page.png")        # saved in the project root