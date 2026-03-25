from data.login_test_data import (
    INVALID_PASSWORD,
    INVALID_USERNAME,
    VALID_PASSWORD,
    VALID_USERNAME,
)
from pages.login_page import LoginPage


class TestLoginPage:
    def test_user_can_login_with_valid_credentials(self, driver, base_url):
        login_page = LoginPage(driver)
        login_page.load(base_url)
        login_page.login(VALID_USERNAME, VALID_PASSWORD)

        assert login_page.is_products_page_displayed()

    def test_user_sees_error_with_invalid_credentials(self, driver, base_url):
        login_page = LoginPage(driver)
        login_page.load(base_url)
        login_page.login(INVALID_USERNAME, INVALID_PASSWORD)

        assert login_page.is_login_error_displayed()
        assert "do not match" in login_page.get_error_message().lower()
