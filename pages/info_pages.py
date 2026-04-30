from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from pages.base_page import BasePage


class OffersPage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver)
        self.url = "https://glowify-cosmetics-site.onrender.com/shop/offers/"
        self.page_title = (By.CSS_SELECTOR, "h1, h2")
        self.offer_card = (By.CSS_SELECTOR, ".offer-card, .product-card")

    def open(self):
        self.driver.get(self.url)
        self._find(self.page_title)
        return self

    def is_page_loaded(self) -> bool:
        return "offer" in self.driver.current_url.lower()


class AboutPage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver)
        self.url = "https://glowify-cosmetics-site.onrender.com/about/"
        self.page_heading = (By.CSS_SELECTOR, "h1, h2")

    def open(self):
        self.driver.get(self.url)
        self._find(self.page_heading)
        return self

    def is_page_loaded(self) -> bool:
        return "about" in self.driver.current_url.lower()


class ContactPage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver)
        self.url = "https://glowify-cosmetics-site.onrender.com/contact/"
        self.page_heading = (By.CSS_SELECTOR, "h1, h2")
        self.form = (By.TAG_NAME, "form")
        self.full_name = (By.CSS_SELECTOR, "input[name='name'], #name, input[placeholder*='Name']")
        self.email = (By.CSS_SELECTOR, "input[name='email'], #email, input[type='email']")
        self.mobile = (By.CSS_SELECTOR, "input[name='mobile'], input[name='phone'], #phone, input[type='tel']")
        self.message = (By.CSS_SELECTOR, "textarea[name='message'], #message, textarea")
        self.send_button = (By.CSS_SELECTOR, "form button, button[type='submit'], .contact-submit, .send-btn")
        self.success_message = (By.CSS_SELECTOR, ".alert-success, .success, .toast-success")
        self.error_message = (By.CSS_SELECTOR, ".error, .text-danger, .invalid-feedback, small.error")

    def open(self):
        self.driver.get(self.url)
        self._find(self.page_heading)
        return self

    def is_page_loaded(self) -> bool:
        return "contact" in self.driver.current_url.lower()

    def fill_contact_form(self, name: str, email: str, mobile: str, message: str):
        self._fill_input(self.full_name, name)
        self._fill_input(self.email, email)
        self._fill_input(self.mobile, mobile)
        self._fill_input(self.message, message)
        return self

    def submit_contact_form(self):
        buttons = self.driver.find_elements(*self.send_button)
        for button in buttons:
            if button.is_displayed() and button.is_enabled():
                self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", button)
                try:
                    button.click()
                except Exception:
                    self.driver.execute_script("arguments[0].click();", button)
                return self
        raise AssertionError("Visible, enabled contact form submit button not found")
        return self

    def get_success_text(self) -> str:
        return self.get_error_text(self.success_message)

    def get_form_error_text(self) -> str:
        return self.get_error_text(self.error_message)
