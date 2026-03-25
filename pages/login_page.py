from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    def load(self, base_url):
        self.open(base_url)

    def login(self, username, password):
        self.type(LoginPageLocators.USERNAME_INPUT, username)
        self.type(LoginPageLocators.PASSWORD_INPUT, password)
        self.click(LoginPageLocators.LOGIN_BUTTON)

    def get_error_message(self):
        return self.get_text(LoginPageLocators.ERROR_MESSAGE)

    def is_login_error_displayed(self):
        return self.is_visible(LoginPageLocators.ERROR_MESSAGE)

    def is_products_page_displayed(self):
        return self.is_visible(LoginPageLocators.PRODUCTS_TITLE)
