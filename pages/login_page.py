from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com"
    USERNAME = (By.ID,"user-name")
    PASSWORD = (By.ID,"password")
    LOGIN_BUTTON = (By.ID,"login-button")
    ERROR = (By.XPATH, "//h3[@data-test='error']")

    #  2. Every page object receives the browser (driver) when it's created


    # 3. Actions a user can do on this page

    def open(self):
        self.open_url(self.URL)

    def login(self,username, password):
        self.type_text(self.USERNAME, username)
        self.type_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)


    def get_error(self):
        return self.get_text(self.ERROR)





