from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    def find_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click_element(self, locator):
        try:
            element = self.find_clickable(locator)
        except TimeoutException:
            element = self.find_element(locator)

        self.driver.execute_script("arguments[0].scrollIntoView({block:'center', inline:'center'});", element)
        self.driver.execute_script("arguments[0].click();", element)

    def enter_text(self, locator, text):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center', inline:'center'});", element)
        try:
            element.click()
            element.clear()
            element.send_keys(text)
        except WebDriverException:
            self.driver.execute_script(
                "arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input', { bubbles: true })); arguments[0].dispatchEvent(new Event('change', { bubbles: true }));",
                element,
                text,
            )

    def get_text(self, locator):
        element = self.find_element(locator)
        return element.text.strip()

    def wait_for_url_change(self, url, timeout=5):
        try:
            return WebDriverWait(self.driver, timeout).until(EC.url_changes(url))
        except TimeoutException:
            return False

    def wait_for_url_contains(self, text, timeout=5):
        try:
            return WebDriverWait(self.driver, timeout).until(EC.url_contains(text))
        except TimeoutException:
            return False
