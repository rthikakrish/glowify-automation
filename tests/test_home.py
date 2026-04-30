import pytest
from pages.home_page import HomePage


@pytest.mark.usefixtures("browser")
def test_home_page_loads(browser):
    home = HomePage(browser)
    home.open()

    assert home.is_page_loaded(), "Home page failed to load"
    assert "glowify" in browser.title.lower()


def test_home_page_has_navigation(browser):
    import time
    
    home = HomePage(browser)
    home.open()

    # Verify navigation links are visible
    nav_elements = [
        home.home_link,
        home.shop_link,
        home.offers_link,
        home.about_link,
        home.contact_link,
    ]

    for nav_element in nav_elements:
        try:
            element = home._find_visible(nav_element)
            assert element.is_displayed(), f"Navigation element {nav_element} is not visible"
        except Exception:
            pytest.fail(f"Navigation element {nav_element} not found")


def test_home_page_cart_icon_visible(browser):
    home = HomePage(browser)
    home.open()

    # Check cart icon and count
    cart_count = home.get_cart_count()
    assert cart_count.isdigit(), "Cart count should be a number"


def test_home_page_hero_carousel_present(browser):
    home = HomePage(browser)
    home.open()

    # Get carousel items
    carousel_items = home.get_hero_carousel_items()
    assert len(carousel_items) > 0, "Hero carousel should have at least one slide"


def test_home_page_search_functionality(browser):
    import time
    
    home = HomePage(browser)
    home.open()

    # Test search
    home.search_product("skincare")
    time.sleep(2)

    # Should redirect to search results
    current_url = browser.current_url.lower()
    assert "search" in current_url or "shop" in current_url, \
        f"Search should navigate to search/shop page. Got: {current_url}"


def test_home_page_category_items_visible(browser):
    home = HomePage(browser)
    home.open()

    # Get featured products/categories
    products = home.get_featured_products()
    assert len(products) > 0, "Home page should display featured products/categories"


def test_home_page_account_icon_redirects_to_login(browser):
    import time
    
    home = HomePage(browser)
    home.open()

    home.click_account()
    time.sleep(2)

    assert "login" in browser.current_url.lower(), \
        f"Account icon should redirect to login page. Got: {browser.current_url}"
