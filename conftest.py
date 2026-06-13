import os
import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import WebDriverException, TimeoutException
from openpyxl import Workbook

try:
    from webdriver_manager.chrome import ChromeDriverManager
except ImportError:
    ChromeDriverManager = None

CHROME_BINARY_PATHS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]

SCREENSHOT_DIR = os.path.join(os.getcwd(), "screenshots")

# List to store test results
test_results = []

def get_chrome_binary_path():
    for path in CHROME_BINARY_PATHS:
        if os.path.exists(path):
            return path
    return None


def wait_for_bottom_right_notification(driver, timeout=3):
    try:
        WebDriverWait(driver, timeout).until(
            lambda d: d.execute_script(
                """
                const elems = Array.from(document.querySelectorAll('body *'));
                return elems.some(e => {
                    const rect = e.getBoundingClientRect();
                    const style = window.getComputedStyle(e);
                    const visible = style.visibility !== 'hidden' && style.display !== 'none' && rect.width > 0 && rect.height > 0;
                    if (!visible) return false;
                    const isBottomRight = rect.bottom >= window.innerHeight - 180 && rect.right >= window.innerWidth - 180;
                    const text = e.textContent || '';
                    const meta = (e.className || '') + ' ' + (e.id || '') + ' ' + (e.getAttribute('role') || '');
                    return isBottomRight && /toast|notification|snackbar|alert|message/i.test(meta + text);
                });
                """
            )
        )
        return True
    except TimeoutException:
        return False

@pytest.fixture(scope="class")
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-software-rasterizer")
    options.add_argument("--disable-background-timer-throttling")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-translate")

    chrome_binary = get_chrome_binary_path()
    if chrome_binary:
        options.binary_location = chrome_binary

    driver_instance = None

    if ChromeDriverManager is not None:
        try:
            service = Service(ChromeDriverManager().install())
            driver_instance = webdriver.Chrome(service=service, options=options)
        except Exception:
            driver_instance = None

    if driver_instance is None:
        try:
            driver_instance = webdriver.Chrome(options=options)
        except WebDriverException as exc:
            raise RuntimeError(
                "Unable to start Chrome WebDriver. "
                "Make sure Chrome is installed and chromedriver is available, "
                "or allow Selenium Manager to download the driver by using Selenium 4.15+ and a compatible browser."
            ) from exc

    yield driver_instance
    driver_instance.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        test_name = item.name
        page_name = item.parent.name.split('::')[0] if '::' in item.parent.name else 'LoginPage'
        status = 'Passed' if report.passed else 'Failed'
        
        # Store result
        test_results.append({
            'Page Name': page_name,
            'Test Case Name': test_name,
            'Status': status
        })
        
        if report.failed:
            driver_instance = item.funcargs.get("driver") if hasattr(item, "funcargs") else None
            if driver_instance is not None:
                os.makedirs(SCREENSHOT_DIR, exist_ok=True)
                # Scroll to bottom first; toast may appear in the bottom-right region
                driver_instance.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                if wait_for_bottom_right_notification(driver_instance, timeout=3):
                    time.sleep(0.5)
                screenshot_file = os.path.join(SCREENSHOT_DIR, f"{item.name}.png")
                try:
                    driver_instance.save_screenshot(screenshot_file)
                    print(f"\nScreenshot saved to: {screenshot_file}")
                except Exception:
                    print("\nUnable to capture screenshot on failure.")

@pytest.hookimpl(trylast=True)
def pytest_sessionfinish(session, exitstatus):
    # Generate Excel report
    wb = Workbook()
    ws = wb.active
    ws.title = "Test Results"
    
    # Headers
    ws['A1'] = 'Page Name'
    ws['B1'] = 'Test Case Name'
    ws['C1'] = 'Status'
    
    # Data
    for i, result in enumerate(test_results, start=2):
        ws[f'A{i}'] = result['Page Name']
        ws[f'B{i}'] = result['Test Case Name']
        ws[f'C{i}'] = result['Status']
    
    # Save Excel
    report_path = os.path.join(os.getcwd(), "test_report.xlsx")
    wb.save(report_path)
    print(f"\nExcel report generated: {report_path}")
