from .poe import BasePage
from .operators import LoginPageLocators

class LoginPage(BasePage):
    def login(self, username, password):
        self.send_keys(LoginPageLocators.username_field, username)
        self.send_keys(LoginPageLocators.password_field, password)
        self.click(LoginPageLocators.login_button)

    def get_error_message(self):
        return self.get_text(LoginPageLocators.error_message)

    def is_error_displayed(self):
        return self.is_displayed(LoginPageLocators.error_message)
