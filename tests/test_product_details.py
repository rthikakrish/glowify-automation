import time

import pytest

from pages.category_page import CategoryPage


@pytest.mark.parametrize("category", ["lipsticks", "skincare", "eye-makeup", "hair-care", "nails", "fragnance"])
def test_product_detail_navigation_from_category(browser, category):
    """Verify first product opens detail page from each category."""
    category_page = CategoryPage(browser, category)
    category_page.open()

    assert category_page.is_page_loaded(), f"{category} category page should load"
    assert category_page.get_product_count() > 0, f"{category} category should contain products"

    start_url = browser.current_url
    category_page.click_product(0)
    time.sleep(2)
    end_url = browser.current_url

    assert end_url != start_url, f"{category}: clicking a product should navigate away from category page"
    assert "product" in end_url.lower(), f"{category}: expected product detail URL, got {end_url}"

