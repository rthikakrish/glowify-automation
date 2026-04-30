from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver)
        self.url = "https://glowify-cosmetics-site.onrender.com/shop/cart/"
        self.cart_item = (By.CSS_SELECTOR, ".cart-item, tr[data-product]")
        self.product_name = (By.CSS_SELECTOR, ".product-name, td:nth-child(2)")
        self.product_price = (By.CSS_SELECTOR, ".product-price, .price")
        self.quantity_input = (By.CSS_SELECTOR, "input[type='number'], .quantity")
        self.remove_btn = (By.CSS_SELECTOR, ".remove, .delete, button[data-action='remove']")
        self.checkout_btn = (By.CSS_SELECTOR, ".checkout, .proceed-checkout, a[href*='checkout']")
        self.total_price = (By.CSS_SELECTOR, ".total, .grand-total, .cart-total")
        self.empty_cart_msg = (By.CSS_SELECTOR, ".empty-cart, .no-items")

    def open(self):
        self.driver.get(self.url)
        return self

    def get_cart_items(self):
        """Get all items in cart"""
        return self._find_all(self.cart_item)

    def get_cart_item_count(self) -> int:
        """Get count of items in cart"""
        items = self.driver.find_elements(*self.cart_item)
        return len(items)

    def is_cart_empty(self) -> bool:
        """Check if cart is empty"""
        try:
            self.driver.find_element(*self.empty_cart_msg)
            return True
        except:
            return False

    def get_total_price(self) -> str:
        """Get cart total price"""
        try:
            return self._find(self.total_price).text
        except:
            return "0"

    def remove_item(self, index: int = 0):
        """Remove item from cart by index"""
        remove_buttons = self.driver.find_elements(*self.remove_btn)
        if len(remove_buttons) > index:
            remove_buttons[index].click()
        return self

    def proceed_to_checkout(self):
        """Click checkout button"""
        return self._click(self.checkout_btn)

    def is_page_loaded(self) -> bool:
        return "cart" in self.driver.current_url.lower()


class WishlistPage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver)
        self.url = "https://glowify-cosmetics-site.onrender.com/shop/wishlist/"
        self.wishlist_item = (By.CSS_SELECTOR, ".wishlist-item, .product-card")
        self.product_name = (By.CSS_SELECTOR, ".product-name, .product-title")
        self.add_to_cart_btn = (By.CSS_SELECTOR, ".add-cart, .quick-add")
        self.remove_from_wishlist = (By.CSS_SELECTOR, ".remove, .delete, button[aria-label*='Remove']")
        self.empty_wishlist_msg = (By.CSS_SELECTOR, ".empty-wishlist, .no-items")

    def open(self):
        self.driver.get(self.url)
        return self

    def get_wishlist_items(self):
        """Get all items in wishlist"""
        return self._find_all(self.wishlist_item)

    def get_wishlist_count(self) -> int:
        """Get count of items in wishlist"""
        items = self.driver.find_elements(*self.wishlist_item)
        return len(items)

    def is_wishlist_empty(self) -> bool:
        """Check if wishlist is empty"""
        try:
            self.driver.find_element(*self.empty_wishlist_msg)
            return True
        except:
            return False

    def add_to_cart(self, index: int = 0):
        """Add item from wishlist to cart"""
        buttons = self.driver.find_elements(*self.add_to_cart_btn)
        if len(buttons) > index:
            buttons[index].click()
        return self

    def remove_item(self, index: int = 0):
        """Remove item from wishlist"""
        remove_buttons = self.driver.find_elements(*self.remove_from_wishlist)
        if len(remove_buttons) > index:
            remove_buttons[index].click()
        return self

    def is_page_loaded(self) -> bool:
        return "wishlist" in self.driver.current_url.lower()
