
import os
from datetime import datetime

import pytest
from selenium import webdriver


@pytest.fixture
def login_data():
    print("\nSETUP: Preparing login data")
    data = {"username" : "standard_user", "password":"secret_sauce"}
    yield data
    print("\nTEARDOWN: cleaning up")

def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true",help="run browser without a window")


@pytest.fixture
def driver(request):  #request is a built-in pytest fixture (like driver is yours). Asking for it by name gives you info about the current run.
    options = webdriver.ChromeOptions()
    prefs = {"credentials_enable_service": False,
             "profile.password_manager_enabled":False,
             "profile.password_manager_leak_detected":False,
             }
    options.add_experimental_option("prefs",prefs)
    options.add_argument("--diabale-features=PasswordLeakDetection")


    if request.config.getoption("--headless"):  #settings of the run , was headless typed
        options.add_argument("--headless=new"), #typed the add the setting start without a window =new selects Chrome's modern headless mode, which behaves like the real browser.
    options.add_argument("w--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield                                   # 1. let pytest build the result first

    if report.when == "call" and report.failed:     # 2. only for a FAILED test body
        driver = item.funcargs.get("driver")         # 3. get this test's browser
        if driver:
            # 4. save a screenshot file
            os.makedirs("screenshots", exist_ok=True)
            now = datetime.now().strftime("%Y%m%d_%H%M%S")
            driver.save_screenshot(f"screenshots/{item.name}_{now}.png")

            # 5. put the same screenshot inside the HTML report
            pytest_html = item.config.pluginmanager.getplugin("html")
            if pytest_html:
                image = driver.get_screenshot_as_base64()
                report.extras = getattr(report, "extras", []) + [pytest_html.extras.image(image)]

    return report                                    # 6. hand the result back to pytest