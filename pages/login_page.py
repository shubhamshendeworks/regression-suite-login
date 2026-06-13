from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    # Locators
    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (
        By.XPATH,
        "//button[@type='submit' and .//p[normalize-space()='LOG IN']][contains(@class,'mantine-Button-root') or contains(@class,'mantine-Button-filled')]",
    )
    FORGOT_PASSWORD_LINK = (By.XPATH, "//p[normalize-space()='Forgot password?']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message, .alert-error, .mantine-Text-root, .mantine-Text-error")

    def __init__(self, driver):
        super().__init__(driver)

    def enter_username(self, username):
        self.enter_text(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        self.enter_text(self.PASSWORD_INPUT, password)

    def click_login(self):
        self.click_element(self.LOGIN_BUTTON)

    def click_forgot_password(self):
        self.click_element(self.FORGOT_PASSWORD_LINK)

    def get_error_message(self):
        try:
            return self.get_text(self.ERROR_MESSAGE)
        except Exception:
            return ""

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()