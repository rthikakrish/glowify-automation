from pages.info_pages import ContactPage


def test_contact_form_fields_present(browser):
    page = ContactPage(browser).open()
    assert page.is_page_loaded(), "Contact page should load"
    assert page.driver.find_element(*page.full_name).is_displayed(), "Full Name field should be visible"
    assert page.driver.find_element(*page.email).is_displayed(), "Email field should be visible"
    assert page.driver.find_element(*page.mobile).is_displayed(), "Mobile field should be visible"
    assert page.driver.find_element(*page.message).is_displayed(), "Message field should be visible"
    assert page.driver.find_element(*page.send_button).is_displayed(), "Send button should be visible"


def test_contact_form_submit_valid_data(browser):
    page = ContactPage(browser).open()
    page.fill_contact_form(
        name="Karthika Test",
        email="karthika.test@example.com",
        mobile="9876543210",
        message="Need help with skincare product recommendation.",
    )
    page.submit_contact_form()

    # Site behavior may vary (toast, reset, or no explicit success), so check no error text appears.
    assert page.get_form_error_text() == "", "Valid submission should not show form errors"
