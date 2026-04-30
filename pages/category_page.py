from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class CategoryPage(BasePage):
    def __init__(self, driver: WebDriver, category: str):
        super().__init__(driver)
        self.category = category  # lipsticks, skincare, eye-makeup, hair-care, nails, fragnance
        self.url = f"https://glowify-cosmetics-site.onrender.com/shop/category/{category}/"
        
        # Filter elements
        self.filter_checkbox = (By.CSS_SELECTOR, ".filter-checkbox")
        self.brand_filter = (By.CSS_SELECTOR, "input[data-filter='brand']")
        self.color_filter = (By.CSS_SELECTOR, "input[data-filter='color']")
        self.price_filter = (By.CSS_SELECTOR, "input[data-filter='price']")
        self.discount_filter = (By.CSS_SELECTOR, "input[data-filter='discount']")
        
        # Sorting
        self.sort_dropdown = (By.CSS_SELECTOR, "select")
        
        # Products
        self.product_item = (By.CSS_SELECTOR, ".product-item")
        self.product_card = (By.CSS_SELECTOR, ".product-card")
        self.product_title = (By.CSS_SELECTOR, ".product-title")
        self.product_price = (By.CSS_SELECTOR, ".price")
        self.product_rating = (By.CSS_SELECTOR, ".rating")
        self.add_to_cart_btn = (By.CSS_SELECTOR, ".add-cart")
        self.wishlist_btn = (By.CSS_SELECTOR, ".wishlist")
        
        # Product container
        self.product_container = (By.ID, "productContainer")
        
        # Navigation
        self.cart_icon = (By.XPATH, "//a[@href='/shop/cart/']")

    def open(self):
        self.driver.get(self.url)
        self._find(self.product_container)
        return self

    def get_all_products(self):
        """Get all product items on the page"""
        return self._find_all(self.product_item)

    def get_product_count(self) -> int:
        """Get the count of products displayed"""
        products = self.driver.find_elements(*self.product_item)
        return len(products)

    def scroll_to_load_all_products(self, max_scrolls: int = 12):
        """Scroll category page until lazy-loaded products are visible."""
        previous_count = self.get_product_count()
        for _ in range(max_scrolls):
            self.scroll_to_bottom_until_stable(pause=0.8, max_scrolls=1)
            current_count = self.get_product_count()
            if current_count <= previous_count:
                break
            previous_count = current_count
        return self

    def filter_by_brand(self, brand_name: str):
        """Filter products by brand"""
        checkboxes = self.driver.find_elements(*self.brand_filter)
        for checkbox in checkboxes:
            if checkbox.get_attribute("value") == brand_name:
                checkbox.click()
                return self
        return self

    def filter_by_color(self, color_name: str):
        """Filter products by color"""
        checkboxes = self.driver.find_elements(*self.color_filter)
        for checkbox in checkboxes:
            if checkbox.get_attribute("value") == color_name:
                checkbox.click()
                return self
        return self

    def filter_by_price(self, price_range: str):
        """Filter products by price range (e.g., '0-499', '500-999', etc.)"""
        checkboxes = self.driver.find_elements(*self.price_filter)
        for checkbox in checkboxes:
            if checkbox.get_attribute("value") == price_range:
                checkbox.click()
                return self
        return self

    def filter_by_discount(self, discount_percent: str):
        """Filter products by discount (e.g., '10', '25', '50')"""
        checkboxes = self.driver.find_elements(*self.discount_filter)
        for checkbox in checkboxes:
            if checkbox.get_attribute("value") == discount_percent:
                checkbox.click()
                return self
        return self

    def sort_products(self, sort_option: str):
        """Sort products by option (e.g., 'price', 'rating', 'new', 'offer')"""
        select = Select(self.driver.find_element(*self.sort_dropdown))
        select.select_by_value(sort_option)
        return self

    def add_product_to_cart(self, product_index: int = 0):
        """Add a product to cart by index"""
        products = self.driver.find_elements(*self.add_to_cart_btn)
        if len(products) > product_index:
            products[product_index].click()
        return self

    def add_product_to_wishlist(self, product_index: int = 0):
        """Add a product to wishlist by index"""
        wishlist_buttons = self.driver.find_elements(*self.wishlist_btn)
        if len(wishlist_buttons) > product_index:
            wishlist_buttons[product_index].click()
        return self

    def click_product(self, product_index: int = 0):
        """Click on a product to view details"""
        products = self.driver.find_elements(*self.product_card)
        if len(products) > product_index:
            link = products[product_index].find_element(By.TAG_NAME, "a")
            link.click()
        return self

    def get_product_titles(self) -> list:
        """Get all product titles on the page"""
        titles = self.driver.find_elements(*self.product_title)
        return [title.text for title in titles]

    def get_product_prices(self) -> list:
        """Get all product prices on the page"""
        prices = self.driver.find_elements(*self.product_price)
        return [price.text for price in prices]

    def get_product_ratings(self) -> list:
        """Get all product ratings on the page"""
        ratings = self.driver.find_elements(*self.product_rating)
        return [rating.text for rating in ratings]

    def is_page_loaded(self) -> bool:
        """Check if category page is loaded with products"""
        try:
            products = self.driver.find_elements(*self.product_item)
            return len(products) > 0
        except:
            return False
