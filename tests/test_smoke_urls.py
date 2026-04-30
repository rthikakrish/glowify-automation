import pytest


URLS = [
    "https://glowify-cosmetics-site.onrender.com/",
    "https://glowify-cosmetics-site.onrender.com/shop/category/lipsticks/",
    "https://glowify-cosmetics-site.onrender.com/shop/category/skincare/",
    "https://glowify-cosmetics-site.onrender.com/shop/category/eye-makeup/",
    "https://glowify-cosmetics-site.onrender.com/shop/category/hair-care/",
    "https://glowify-cosmetics-site.onrender.com/shop/category/nails/",
    "https://glowify-cosmetics-site.onrender.com/shop/category/fragnance/",
    "https://glowify-cosmetics-site.onrender.com/shop/offers/",
    "https://glowify-cosmetics-site.onrender.com/about/",
    "https://glowify-cosmetics-site.onrender.com/contact/",
    "https://glowify-cosmetics-site.onrender.com/shop/cart/",
    "https://glowify-cosmetics-site.onrender.com/shop/wishlist/",
    "https://glowify-cosmetics-site.onrender.com/accounts/login/",
    "https://glowify-cosmetics-site.onrender.com/accounts/signup/",
]


@pytest.mark.parametrize("url", URLS)
def test_public_pages_smoke(browser, url):
    """Basic smoke check that each shared URL loads."""
    browser.get(url)
    current = browser.current_url.lower()
    title = (browser.title or "").strip().lower()
    page_source = browser.page_source.lower()

    assert "glowify-cosmetics-site.onrender.com" in current, f"Unexpected redirect: {current}"
    assert title != "", f"Title is empty for {url}"
    assert "404" not in title, f"404 title on {url}"
    assert "not found" not in page_source, f"Not Found content shown on {url}"
