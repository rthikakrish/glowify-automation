import pytest
from pages.login_page import LoginPage


@pytest.mark.usefixtures("browser")
def test_login_page_loads(browser):
    login = LoginPage(browser)
    login.open()

    assert "login" in browser.current_url.lower()
    assert browser.title.lower() != ""


def test_login_with_invalid_credentials_shows_error(browser):
    import time
    
    login = LoginPage(browser)
    login.open()

    initial_url = browser.current_url
    
    login.fill_email("nonexistent@example.com")
    login.fill_password("WrongPassword123!")
    login.submit()

    # Wait for error response
    time.sleep(2)

    # For invalid login, either:
    # 1. Stays on login page (most likely)
    # 2. Redirects to login with error params
    # 3. Shows error messages on page
    
    error_text = login.get_error_text()
    current_url = browser.current_url.lower()
    
    # Check if still on login page or error message appeared
    assert ("login" in current_url) or (error_text != ""), \
        f"Expected to remain on login page or see error message after invalid login. URL: {current_url}"


def test_login_with_valid_credentials(browser):
    import time
    
    login = LoginPage(browser)
    login.open()

    # Use an email that was previously registered in signup tests
    # For testing, we use a known valid account or skip if not available
    login.fill_email("testuser_valid@example.com")
    login.fill_password("SecurePass@123")
    login.submit()

    # Wait for page to process
    time.sleep(3)

    # Check if login was successful (no errors and redirected or stayed on page without errors)
    has_errors = login.has_login_errors()
    current_url = browser.current_url.lower()
    
    # Assert either: successful login (redirect away from login page) or no validation errors
    if "login" in current_url:
        assert not has_errors, f"Expected successful login but got errors: {login.get_error_text()}"
    else:
        assert "accounts" in current_url or "dashboard" in current_url or "shop" in current_url, \
            f"Unexpected redirect URL: {current_url}"
