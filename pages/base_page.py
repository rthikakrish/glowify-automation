from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time


class BasePage:
    """Base page object with common functionality for all pages"""

    def __init__(self, driver: WebDriver, timeout: int = 15):
        self.driver = driver
        self.timeout = timeout

    def _find(self, locator):
        """Find a single element with explicit wait"""
        return WebDriverWait(self.driver, self.timeout).until(
            EC.presence_of_element_located(locator)
        )

    def _find_clickable(self, locator):
        """Find and wait for element to be clickable"""
        return WebDriverWait(self.driver, self.timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def _find_visible(self, locator):
        """Find and wait for element to be visible"""
        return WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def _find_all(self, locator):
        """Find multiple elements"""
        return WebDriverWait(self.driver, self.timeout).until(
            EC.presence_of_all_elements_located(locator)
        )

    def _fill_input(self, locator: tuple, value: str):
        """Fill an input field"""
        element = self._find(locator)
        element.clear()
        element.send_keys(value)
        return self

    def _click(self, locator: tuple):
        """Click an element"""
        self._find_clickable(locator).click()
        return self

    def get_current_url(self) -> str:
        """Get the current page URL"""
        return self.driver.current_url

    def get_page_title(self) -> str:
        """Get the page title"""
        return self.driver.title

    def get_error_text(self, error_locator: tuple) -> str:
        """Get error messages from the page"""
        try:
            WebDriverWait(self.driver, self.timeout).until(
                lambda d: d.find_elements(*error_locator)
            )
        except TimeoutException:
            return ""

        errors = self.driver.find_elements(*error_locator)
        texts = [error.text for error in errors if error.text.strip()]
        return " ".join(texts).strip()

    def has_errors(self, error_locator: tuple) -> bool:
        """Check if there are any validation errors"""
        try:
            errors = self.driver.find_elements(*error_locator)
            return len([e for e in errors if e.text.strip()]) > 0
        except:
            return False

    def wait_for_url_to_contain(self, text: str, timeout: int = None):
        """Wait for URL to contain a specific text"""
        timeout = timeout or self.timeout
        WebDriverWait(self.driver, timeout).until(
            EC.url_contains(text)
        )

    def wait_for_url_to_not_contain(self, text: str, timeout: int = None):
        """Wait for URL to not contain a specific text"""
        timeout = timeout or self.timeout
        WebDriverWait(self.driver, timeout).until(
            lambda d: text not in d.current_url
        )

    def scroll_to_bottom(self):
        """Scroll to bottom of page and wait for dynamic content."""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(0.8)
        return self

    def scroll_to_top(self):
        """Scroll back to top of page."""
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(0.3)
        return self

    def get_scroll_position(self) -> int:
        """Get current vertical scroll position."""
        return int(self.driver.execute_script("return Math.round(window.pageYOffset || document.documentElement.scrollTop);"))

    def scroll_to_bottom_until_stable(self, pause: float = 0.8, max_scrolls: int = 12):
        """Scroll down repeatedly until page height stops increasing."""
        previous_height = int(self.driver.execute_script("return document.body.scrollHeight;"))
        for _ in range(max_scrolls):
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(pause)
            current_height = int(self.driver.execute_script("return document.body.scrollHeight;"))
            if current_height <= previous_height:
                break
            previous_height = current_height
        return self
