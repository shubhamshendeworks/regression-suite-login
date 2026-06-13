class Config:
    BASE_URL = "https://accreditation.studiumtech.in"
    LOGIN_URL = f"{BASE_URL}/login"
    FORGOT_PASSWORD_URL = f"{BASE_URL}/forgot-password"
    VALID_USERNAME = "admin@indirauni.in"
    VALID_PASSWORD = "indirauni#studium"
    INVALID_USERNAME = "invalid_user"
    INVALID_PASSWORD = "invalid_password"
    NON_EXISTENT_USERNAME = "notfound@indirauni.in"
    RESET_EMAIL = "abhishekp@studiumtech.in"
    LOGIN_SUCCESS_KEYWORDS = ["dashboard", "home", "profile", "welcome"]
