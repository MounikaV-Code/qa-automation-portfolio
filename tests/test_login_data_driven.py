import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.data_reader import read_json

LOGIN_DATA = read_json("test_data/login_data.json")


@pytest.mark.regression
@pytest.mark.parametrize("data", LOGIN_DATA, ids=[d["id"] for d in LOGIN_DATA])
def test_login(driver, data):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(data["username"], data["password"])

    if data["error"] == "":
        assert InventoryPage(driver).get_title() == "Products"
    else:
        assert data["error"] in login_page.get_error()








