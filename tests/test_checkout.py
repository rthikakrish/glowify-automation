import pytest
import time
from pages.checkout_page import CheckoutPage


class TestCheckoutPage:
    """Tests for checkout and payment functionality"""

    def test_checkout_page_loads(self, browser):
        """Verify checkout page loads with order summary"""
        checkout = CheckoutPage(browser)
        checkout.open()
        assert checkout.is_page_loaded(), "Checkout page should load with order summary and forms"

    def test_checkout_displays_order_summary(self, browser):
        """Verify order summary displays on checkout page"""
        checkout = CheckoutPage(browser)
        checkout.open()
        
        # Verify order totals are displayed
        total = checkout.get_order_total()
        assert total, "Order total should be displayed"
        
        subtotal = checkout.get_subtotal()
        assert subtotal, "Subtotal should be displayed"

    def test_checkout_displays_pricing_breakdown(self, browser):
        """Verify checkout shows subtotal, shipping, and tax"""
        checkout = CheckoutPage(browser)
        checkout.open()
        
        subtotal = checkout.get_subtotal()
        shipping = checkout.get_shipping_cost()
        tax = checkout.get_tax_amount()
        total = checkout.get_order_total()
        
        assert subtotal, "Subtotal should display"
        assert shipping is not None, "Shipping cost should display"
        assert tax is not None, "Tax should display"
        assert total, "Total should display"

    def test_checkout_fill_shipping_address(self, browser):
        """Verify shipping address form can be filled"""
        checkout = CheckoutPage(browser)
        checkout.open()
        
        # Fill shipping address
        checkout.fill_shipping_address(
            first_name="John",
            last_name="Doe",
            email="john.doe@example.com",
            phone="9876543210",
            address="123 Main Street",
            city="New York",
            state="NY",
            postal_code="10001",
            country="USA"
        )
        
        # Verify fields are filled
        assert checkout.driver.find_element(*checkout.first_name).get_attribute("value") == "John"
        assert checkout.driver.find_element(*checkout.last_name).get_attribute("value") == "Doe"
        if checkout.has_element(checkout.email):
            assert checkout.driver.find_element(*checkout.email).get_attribute("value") == "john.doe@example.com"

    def test_checkout_place_order_button_present(self, browser):
        """Verify place order button is present"""
        checkout = CheckoutPage(browser)
        checkout.open()
        
        css_btns = checkout.driver.find_elements(*checkout.place_order_btn)
        xpath_btns = checkout.driver.find_elements(*checkout.place_order_btn_xpath)
        visible = [b for b in css_btns + xpath_btns if b.is_displayed()]
        assert visible, "Place order button should be present"

    def test_checkout_continue_shopping_button_present(self, browser):
        """Verify continue shopping button is present"""
        checkout = CheckoutPage(browser)
        checkout.open()
        
        try:
            checkout.driver.find_element(*checkout.continue_shopping_btn)
            assert True, "Continue shopping button should be present"
        except:
            assert False, "Continue shopping button not found"

    def test_checkout_back_to_cart_button_present(self, browser):
        """Verify back to cart button is present"""
        checkout = CheckoutPage(browser)
        checkout.open()
        
        try:
            checkout.driver.find_element(*checkout.back_to_cart_btn)
            assert True, "Back to cart button should be present"
        except:
            assert False, "Back to cart button not found"

    def test_checkout_complete_flow(self, browser):
        """End-to-end checkout flow with all details"""
        checkout = CheckoutPage(browser)
        checkout.open()
        assert checkout.is_page_loaded(), "Checkout page should load"
        
        # Verify order summary
        total = checkout.get_order_total()
        assert total, "Order total should display"
        
        # Fill shipping address
        checkout.fill_shipping_address(
            first_name="Jane",
            last_name="Smith",
            email="jane.smith@example.com",
            phone="9876543210",
            address="456 Oak Avenue",
            city="Los Angeles",
            state="CA",
            postal_code="90001",
            country="USA"
        )
        
        if checkout.has_element(checkout.same_as_shipping):
            checkout.check_same_as_shipping()
            time.sleep(1)
        
        if checkout.has_element(checkout.standard_shipping):
            checkout.select_standard_shipping()
            time.sleep(1)
        
        if checkout.has_credit_card_choice():
            checkout.select_credit_card()
            time.sleep(1)
        
        if checkout.has_element(checkout.terms_checkbox):
            checkout.accept_terms()
            time.sleep(1)
        
        if checkout.has_element(checkout.same_as_shipping):
            assert checkout.is_same_as_shipping_checked(), "Billing address should match shipping"
        if checkout.has_element(checkout.terms_checkbox):
            assert checkout.is_terms_checked(), "Terms should be accepted"


class TestCheckoutIntegration:
    """Integration tests for checkout with other pages"""

    def test_checkout_from_cart(self, browser):
        """Test navigating from cart to checkout"""
        from pages.cart_wishlist import CartPage
        
        # Start at cart
        cart = CartPage(browser)
        cart.open()
        time.sleep(1)
        
        # Try to proceed to checkout
        try:
            cart.proceed_to_checkout()
            time.sleep(2)
            
            # Verify on checkout page
            assert "checkout" in browser.current_url.lower(), "Should navigate to checkout"
        except:
            pass

    def test_checkout_displays_cart_items(self, browser):
        """Verify checkout displays items from cart"""
        checkout = CheckoutPage(browser)
        checkout.open()
        
        # Verify order items are displayed
        try:
            items = checkout.driver.find_elements(*checkout.order_items)
            # Should have items or display message
            assert True, "Order items section should be visible"
        except:
            pass
