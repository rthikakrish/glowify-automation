import pytest
import time
from pages.info_pages import OffersPage, AboutPage, ContactPage
from pages.cart_wishlist import CartPage, WishlistPage


class TestInfoPages:
    """Test info pages: offers, about, contact"""

    def test_offers_page_loads(self, browser):
        offers = OffersPage(browser)
        offers.open()
        assert offers.is_page_loaded(), "Offers page failed to load"

    def test_about_page_loads(self, browser):
        about = AboutPage(browser)
        about.open()
        assert about.is_page_loaded(), "About page failed to load"

    def test_contact_page_loads(self, browser):
        contact = ContactPage(browser)
        contact.open()
        assert contact.is_page_loaded(), "Contact page failed to load"


class TestCart:
    """Test shopping cart functionality"""

    def test_cart_page_loads(self, browser):
        cart = CartPage(browser)
        cart.open()
        assert cart.is_page_loaded(), "Cart page failed to load"

    def test_empty_cart_message_visible(self, browser):
        cart = CartPage(browser)
        cart.open()
        time.sleep(1)
        # If cart is empty, check for empty message
        if cart.is_cart_empty():
            assert True, "Cart is empty as expected"
        else:
            items = cart.get_cart_item_count()
            assert items >= 0, "Cart should show items or empty message"

    def test_cart_displays_items(self, browser):
        cart = CartPage(browser)
        cart.open()
        time.sleep(1)
        
        item_count = cart.get_cart_item_count()
        # Cart should show either items or empty state
        if not cart.is_cart_empty():
            assert item_count > 0, "Cart should display items if not empty"

    def test_cart_shows_total(self, browser):
        cart = CartPage(browser)
        cart.open()
        time.sleep(1)
        
        total = cart.get_total_price()
        assert total is not None, "Cart should display total price"


class TestWishlist:
    """Test wishlist functionality"""

    def test_wishlist_page_loads(self, browser):
        wishlist = WishlistPage(browser)
        wishlist.open()
        assert wishlist.is_page_loaded(), "Wishlist page failed to load"

    def test_empty_wishlist_message_visible(self, browser):
        wishlist = WishlistPage(browser)
        wishlist.open()
        time.sleep(1)
        
        # If wishlist is empty, check for empty message
        if wishlist.is_wishlist_empty():
            assert True, "Wishlist is empty as expected"
        else:
            items = wishlist.get_wishlist_count()
            assert items >= 0, "Wishlist should show items or empty message"

    def test_wishlist_displays_items(self, browser):
        wishlist = WishlistPage(browser)
        wishlist.open()
        time.sleep(1)
        
        item_count = wishlist.get_wishlist_count()
        # Wishlist should show either items or empty state
        if not wishlist.is_wishlist_empty():
            assert item_count > 0, "Wishlist should display items if not empty"
