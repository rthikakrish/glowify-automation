import pytest

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.signup_page import SignupPage
from pages.category_page import CategoryPage
from pages.info_pages import OffersPage, AboutPage, ContactPage
from pages.cart_wishlist import CartPage, WishlistPage
from pages.checkout_page import CheckoutPage


def _assert_page_scrolls(page_obj) -> None:
    start_pos = page_obj.get_scroll_position()
    page_obj.scroll_to_bottom()
    end_pos = page_obj.get_scroll_position()
    assert end_pos >= start_pos, "Page should scroll down successfully"
    page_obj.scroll_to_top()


def test_home_page_scroll(browser):
    page = HomePage(browser).open()
    assert page.is_page_loaded(), "Home page should load"
    _assert_page_scrolls(page)


def test_login_page_scroll(browser):
    page = LoginPage(browser).open()
    assert "login" in browser.current_url.lower(), "Login page should load"
    _assert_page_scrolls(page)


def test_signup_page_scroll(browser):
    page = SignupPage(browser).open()
    assert "signup" in browser.current_url.lower(), "Signup page should load"
    _assert_page_scrolls(page)


@pytest.mark.parametrize("category", ["lipsticks", "skincare", "eye-makeup", "hair-care", "nails", "fragnance"])
def test_category_pages_scroll(browser, category):
    page = CategoryPage(browser, category).open()
    assert page.is_page_loaded(), f"{category} category should load"
    start_count = page.get_product_count()
    page.scroll_to_load_all_products()
    end_count = page.get_product_count()
    assert end_count >= start_count, f"{category} should keep or increase visible product count after scrolling"
    _assert_page_scrolls(page)


def test_offers_page_scroll(browser):
    page = OffersPage(browser).open()
    assert page.is_page_loaded(), "Offers page should load"
    _assert_page_scrolls(page)


def test_about_page_scroll(browser):
    page = AboutPage(browser).open()
    assert page.is_page_loaded(), "About page should load"
    _assert_page_scrolls(page)


def test_contact_page_scroll(browser):
    page = ContactPage(browser).open()
    assert page.is_page_loaded(), "Contact page should load"
    _assert_page_scrolls(page)


def test_cart_page_scroll(browser):
    page = CartPage(browser).open()
    assert page.is_page_loaded(), "Cart page should load"
    _assert_page_scrolls(page)


def test_wishlist_page_scroll(browser):
    page = WishlistPage(browser).open()
    assert page.is_page_loaded(), "Wishlist page should load"
    _assert_page_scrolls(page)


def test_checkout_page_scroll(browser):
    page = CheckoutPage(browser).open()
    assert page.is_page_loaded(), "Checkout page should load for scroll test"
    _assert_page_scrolls(page)
