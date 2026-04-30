import pytest
from pages.signup_page import SignupPage


@pytest.mark.usefixtures("browser")
def test_signup_page_loads(browser):
    signup = SignupPage(browser)
    signup.open()

    assert "signup" in browser.current_url.lower()
    assert browser.title.lower() != ""


def test_signup_invalid_email_shows_error(browser):
    signup = SignupPage(browser)
    signup.open()

    signup.fill_name("Test User")
    signup.fill_email("invalid-email")
    signup.fill_password("Password123!")
    signup.submit()

    error_text = signup.get_error_text()
    assert error_text != "", "Expected validation errors to appear for invalid signup input"


def test_signup_with_valid_details(browser):
    import time
    import uuid
    
    signup = SignupPage(browser)
    signup.open()

    # Generate unique email to avoid duplicate account errors
    unique_email = f"testuser_{uuid.uuid4().hex[:8]}@example.com"
    
    signup.fill_name("John Doe")
    signup.fill_email(unique_email)
    signup.fill_password("SecurePass@123")
    signup.submit()

    # Wait for page to process
    time.sleep(3)

    # Check if signup was successful (no errors) or redirect occurred
    has_errors = signup.has_signup_errors()
    current_url = browser.current_url.lower()
    
    # Assert either: no validation errors and redirected, or still on signup with no errors
    assert not has_errors, f"Expected no errors but got: {signup.get_error_text()}"
    assert ("signup" not in current_url or "accounts" in current_url), f"Unexpected URL: {current_url}"
