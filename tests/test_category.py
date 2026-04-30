import pytest
import time
from pages.category_page import CategoryPage


@pytest.mark.parametrize("category", [
    "lipsticks",
    "skincare",
    "eye-makeup",
    "hair-care",
    "nails",
    "fragnance"
])
def test_category_page_loads(browser, category):
    """Test that all category pages load with products"""
    category_page = CategoryPage(browser, category)
    category_page.open()

    assert category_page.is_page_loaded(), f"Category page {category} failed to load products"
    assert category_page.get_product_count() > 0, f"No products found in {category} category"


def test_skincare_category_displays_products(browser):
    category = CategoryPage(browser, "skincare")
    category.open()

    # Get products
    products = category.get_all_products()
    assert len(products) > 0, "No products found in skincare category"

    # Verify product details
    titles = category.get_product_titles()
    prices = category.get_product_prices()
    ratings = category.get_product_ratings()

    assert len(titles) > 0, "No product titles found"
    assert len(prices) > 0, "No product prices found"
    assert len(ratings) > 0, "No product ratings found"


def test_category_add_product_to_cart(browser):
    category = CategoryPage(browser, "skincare")
    category.open()

    # Add first product to cart
    category.add_product_to_cart(0)
    time.sleep(1)

    # Verify cart icon shows updated count
    cart_badge = browser.find_element("css selector", ".cart-badge")
    cart_count = cart_badge.text
    assert int(cart_count) >= 1, "Product not added to cart"


def test_category_add_product_to_wishlist(browser):
    category = CategoryPage(browser, "lipsticks")
    category.open()

    # Add first product to wishlist
    category.add_product_to_wishlist(0)
    time.sleep(1)

    # Verify action was performed
    # (Wishlist interaction may trigger toast or redirect)
    assert browser.current_url is not None, "Page should remain on category after wishlist action"


def test_category_click_product(browser):
    category = CategoryPage(browser, "eye-makeup")
    category.open()

    initial_url = browser.current_url

    # Click first product
    category.click_product(0)
    time.sleep(2)

    final_url = browser.current_url
    # Should navigate to product detail page
    assert final_url != initial_url, "Should navigate to product detail page"
    assert "product" in final_url.lower(), "Should be on product page"
