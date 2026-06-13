# Selenium Login Automation Framework

This is a Selenium-based automation framework for testing login functionality using pytest and the Page Object Model (POM).

## Structure

- `pages/`: Page object classes
- `tests/`: Test cases
- `utils/`: Utility functions
- `config/`: Configuration settings

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Update `config/config.py` with your application's URLs, credentials, and non-existent username values.

4. Update locators in `pages/login_page.py` and `pages/forgot_password_page.py` to match your application's elements.

5. Add the correct username and password values in `config/config.py` before running the tests.

6. Review the `screenshots/` folder after a failed run; pytest will capture screenshots automatically for failed tests.

## Running Tests

Run all tests:
```
pytest
```

Run specific test:
```
pytest tests/test_login.py::TestLogin::test_valid_login
```

## Page Object Model

The framework uses POM to separate test logic from page-specific code. Each page has its own class with methods for interactions.