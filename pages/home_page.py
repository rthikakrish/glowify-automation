from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver)
        self.url = "https://glowify-cosmetics-site.onrender.com/"
        
        # Navigation elements
        self.logo = (By.CSS_SELECTOR, ".logo-img")
        self.home_link = (By.XPATH, "//a[contains(@class, 'nav-link') and contains(text(), 'Home')]")
        self.shop_link = (By.XPATH, "//a[contains(@class, 'nav-link')][contains(., 'Shop')]")
        self.offers_link = (By.XPATH, "//a[contains(@class, 'nav-link')][contains(., 'Offers')]")
        self.about_link = (By.XPATH, "//a[contains(@class, 'nav-link')][contains(., 'About')]")
        self.contact_link = (By.XPATH, "//a[contains(@class, 'nav-link')][contains(., 'Contact')]")
        
        # Icons
        self.cart_icon = (By.XPATH, "//a[@href='/shop/cart/']")
        self.wishlist_icon = (By.XPATH, "//a[@href='/shop/wishlist/']")
        self.account_icon = (By.XPATH, "//a[@href='/accounts/login/']")
        
        # Search
        self.search_input = (By.ID, "searchPlaceholder")
        self.search_button = (By.CSS_SELECTOR, ".search-btn")
        
        # Hero carousel
        self.hero_carousel = (By.ID, "heroCarousel")
        self.carousel_item = (By.CSS_SELECTOR, ".carousel-item")
        self.shop_now_btn = (By.CSS_SELECTOR, ".shop-btn-ban")
        
        # Categories
        self.category_item = (By.CSS_SELECTOR, ".category-item")
        self.category_link = (By.CSS_SELECTOR, ".category-link")
        
        # Cart badge
        self.cart_badge = (By.CSS_SELECTOR, ".cart-badge")

    def open(self):
        self.driver.get(self.url)
        self._find(self.logo)
        return self

    def search_product(self, product_name: str):
        element = self._fill_input(self.search_input, product_name)
        # Submit search by pressing Enter key
        self.driver.find_element(*self.search_input).send_keys(Keys.RETURN)
        return self

    def get_cart_count(self) -> str:
        """Get the number of items in cart from badge"""
        try:
            return self._find(self.cart_badge).text
        except:
            return "0"

    def click_cart(self):
        return self._click(self.cart_icon)

    def click_wishlist(self):
        return self._click(self.wishlist_icon)

    def click_account(self):
        return self._click(self.account_icon)

    def click_home(self):
        return self._click(self.home_link)

    def click_shop(self):
        return self._click(self.shop_link)

    def click_offers(self):
        return self._click(self.offers_link)

    def click_about(self):
        return self._click(self.about_link)

    def click_contact(self):
        return self._click(self.contact_link)

    def click_shop_now(self):
        """Click Shop Now button on hero carousel"""
        return self._click(self.shop_now_btn)

    def get_featured_products(self):
        """Get all featured product elements"""
        return self._find_all(self.category_item)

    def get_hero_carousel_items(self):
        """Get all carousel items"""
        return self._find_all(self.carousel_item)

    def is_page_loaded(self) -> bool:
        """Check if home page is loaded"""
        try:
            self._find(self.hero_carousel)
            self._find(self.search_input)
            return True
        except:
            return False
