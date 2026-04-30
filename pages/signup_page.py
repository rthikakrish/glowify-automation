from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from pages.base_page import BasePage


class SignupPage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver)
        self.url = "https://glowify-cosmetics-site.onrender.com/accounts/signup/"
        self.name_locator = (By.ID, "name")
        self.email_locator = (By.ID, "email")
        self.password_locator = (By.ID, "password")
        self.submit_locator = (By.CSS_SELECTOR, "button.auth-btn")
        self.error_locator = (By.CSS_SELECTOR, "small.error, .errorlist, .invalid-feedback, .text-danger")

    def open(self):
        self.driver.get(self.url)
        self._find(self.name_locator)
        return self

    def fill_name(self, value: str):
        return self._fill_input(self.name_locator, value)

    def fill_email(self, value: str):
        return self._fill_input(self.email_locator, value)

    def fill_password(self, value: str):
        return self._fill_input(self.password_locator, value)

    def submit(self):
        return self._click(self.submit_locator)

    def get_error_text(self) -> str:
        return super().get_error_text(self.error_locator)

    def has_signup_errors(self) -> bool:
        return self.has_errors(self.error_locator)
