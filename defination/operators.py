from selenium.webdriver.common.by import By

class LoginPageLocators:
    username_field = (By.ID, "user-name")
    password_field = (By.ID, "password")
    login_button = (By.NAME, "login-button")
    error_message = (By.CSS_SELECTOR, ".error-message-container > h3:nth-child(1)")

