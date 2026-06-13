from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ForgotPasswordPage(BasePage):
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='email'], input[type='email'], input[type='text']")
    SUBMIT_BUTTON = (
        By.XPATH,
        "//button[@type='submit' and .//p[normalize-space()='Send a Link']][contains(@class,'mantine-Button-root') or contains(@class,'mantine-Button-filled')]",
    )
    CONFIRMATION_MESSAGE = (
        By.XPATH,
        "//*[(contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'),'link sent successfully') or contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'),'password reset link to') or contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'),'please check your inbox'))]",
    )
    PAGE_HEADING = (
        By.XPATH,
        "//h1[normalize-space()='Forgot Password?'] | //p[normalize-space()='Forgot Password?'] | //p[normalize-space()='Forgot password?']",
    )

    def __init__(self, driver):
        super().__init__(driver)

    def is_loaded(self):
        try:
            return self.wait.until(
                lambda d: "No worries! Enter your registered/institutional email address" in d.find_element(By.TAG_NAME, "body").text
            )
        except Exception:
            return False

    def enter_email(self, email):
        self.enter_text(self.EMAIL_INPUT, email)

    def submit_request(self):
        self.click_element(self.SUBMIT_BUTTON)

    def get_confirmation_message(self):
        try:
            return self.get_text(self.CONFIRMATION_MESSAGE)
        except Exception:
            body_text = self.driver.find_element(By.TAG_NAME, "body").text
            matched = [
                phrase
                for phrase in [
                    "Link sent successfully",
                    "We've sent a password reset link",
                    "Please check your inbox",
                ]
                if phrase in body_text
            ]
            return body_text if matched else ""
