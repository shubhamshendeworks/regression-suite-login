import pytest
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from config.config import Config

class TestLogin:
    def _assert_login_failed(self, login_page, driver):
        assert not login_page.wait_for_url_change(Config.LOGIN_URL, timeout=3), "Login unexpectedly succeeded with invalid credentials"
        assert driver.current_url == Config.LOGIN_URL, "URL changed after expected login failure"

    def test_01_successful_login(self, driver):
        print("Starting test: test_01_successful_login")
        driver.get(Config.LOGIN_URL)
        login_page = LoginPage(driver)
        login_page.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)
        assert login_page.wait_for_url_contains("/faculty/dashboard", timeout=10), "Login did not navigate to dashboard"
        assert "/faculty/dashboard" in driver.current_url, "Unexpected post-login URL"

    def test_02_invalid_user(self, driver):
        print("Starting test: test_02_invalid_user")
        driver.get(Config.LOGIN_URL)
        login_page = LoginPage(driver)
        login_page.login(Config.INVALID_USERNAME, Config.INVALID_PASSWORD)
        self._assert_login_failed(login_page, driver)

    def test_03_invalid_password(self, driver):
        print("Starting test: test_03_invalid_password")
        driver.get(Config.LOGIN_URL)
        login_page = LoginPage(driver)
        login_page.login(Config.VALID_USERNAME, Config.INVALID_PASSWORD)
        self._assert_login_failed(login_page, driver)

    def test_04_user_not_found(self, driver):
        print("Starting test: test_04_user_not_found")
        driver.get(Config.LOGIN_URL)
        login_page = LoginPage(driver)
        login_page.login(Config.NON_EXISTENT_USERNAME, Config.VALID_PASSWORD)
        self._assert_login_failed(login_page, driver)

    def test_05_forgot_password(self, driver):
        print("Starting test: test_05_forgot_password")
        driver.get(Config.LOGIN_URL)
        login_page = LoginPage(driver)
        login_page.click_forgot_password()
        forgot_page = ForgotPasswordPage(driver)
        assert forgot_page.is_loaded(), "Forgot password page did not load"
        forgot_page.enter_email(Config.RESET_EMAIL)
        forgot_page.submit_request()
        confirmation = forgot_page.get_confirmation_message()
        assert confirmation and len(confirmation.strip()) > 0, "Forgot password confirmation message was not displayed"

