from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver, timeout=30)
        self.url = "https://glowify-cosmetics-site.onrender.com/accounts/login/"
        self.email_locators = [
            (By.NAME, "email"),
            (By.ID, "email"),
            (By.CSS_SELECTOR, "input[type='email']"),
        ]
        self.password_locators = [
            (By.NAME, "password"),
            (By.ID, "password"),
            (By.CSS_SELECTOR, "input[type='password']"),
        ]
        self.submit_locator = (By.CSS_SELECTOR, "button.auth-btn")
        self.error_locator = (By.CSS_SELECTOR, "small.error, .errorlist, .invalid-feedback, .text-danger")

    def open(self):
        self.driver.get(self.url)
        WebDriverWait(self.driver, self.timeout).until(
            lambda d: d.execute_script("return document.readyState") in ("interactive", "complete")
        )
        self._resolve_first_present(self.email_locators)
        return self

    def _resolve_first_present(self, locators):
        for locator in locators:
            if self.driver.find_elements(*locator):
                return locator
        # One retry helps when Render cold-starts and late-renders the form.
        self.driver.refresh()
        WebDriverWait(self.driver, self.timeout).until(
            lambda d: d.execute_script("return document.readyState") in ("interactive", "complete")
        )
        for locator in locators:
            if self.driver.find_elements(*locator):
                return locator
        return locators[0]

    def fill_email(self, value: str):
        return self._fill_input(self._resolve_first_present(self.email_locators), value)

    def fill_password(self, value: str):
        return self._fill_input(self._resolve_first_present(self.password_locators), value)

    def submit(self):
        return self._click(self.submit_locator)

    def get_error_text(self) -> str:
        return super().get_error_text(self.error_locator)

    def has_login_errors(self) -> bool:
        return self.has_errors(self.error_locator)
