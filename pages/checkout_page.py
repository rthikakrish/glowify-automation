from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from pages.base_page import BasePage


_CARD_NUMBER_LOCS = [
    (By.CSS_SELECTOR, "#card_number, input[name='card_number']"),
    (By.CSS_SELECTOR, "input[placeholder*='Card Number'], input[placeholder*='card number']"),
    (By.CSS_SELECTOR, "input[autocomplete='cc-number'], input[name='cardnumber']"),
]
_EXPIRY_LOCS = [
    (By.CSS_SELECTOR, "#expiry_date, input[name='expiry_date'], input[name='expiry']"),
    (By.CSS_SELECTOR, "input[placeholder*='MM'], input[autocomplete='cc-exp']"),
]
_CVV_LOCS = [
    (By.CSS_SELECTOR, "#cvv, input[name='cvv']"),
    (By.CSS_SELECTOR, "input[placeholder*='CVV'], input[autocomplete='cc-csc']"),
]
_CARD_NAME_LOCS = [
    (By.CSS_SELECTOR, "#cardholder_name, input[name='cardholder_name']"),
    (By.CSS_SELECTOR, "input[placeholder*='name on card'], input[autocomplete='cc-name']"),
]


class CheckoutPage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver)
        self.url = "https://glowify-cosmetics-site.onrender.com/shop/checkout/"
        
        # Order Summary
        self.order_summary = (By.CSS_SELECTOR, ".order-summary, .checkout-summary")
        self.order_items = (By.CSS_SELECTOR, ".order-items, .cart-items")
        self.order_total = (By.CSS_SELECTOR, ".order-total, .total-price, .grand-total")
        self.subtotal = (By.CSS_SELECTOR, ".subtotal, .sub-total")
        self.shipping_cost = (By.CSS_SELECTOR, ".shipping, .shipping-cost")
        self.tax = (By.CSS_SELECTOR, ".tax, .tax-amount")
        self.price_summary_heading = (By.XPATH, "//*[contains(., 'Price Summary')]")
        self.payment_options_heading = (By.XPATH, "//*[contains(., 'Payment Options')]")
        self.payment_method_heading = (By.XPATH, "//*[contains(., 'Payment Method')]")
        
        # Shipping Information
        self.shipping_form = (By.CSS_SELECTOR, "#checkoutForm, .shipping-form, form[data-form='shipping']")
        self.first_name = (By.CSS_SELECTOR, "input[name='first_name'], #first_name")
        self.last_name = (By.CSS_SELECTOR, "input[name='last_name'], #last_name")
        self.email = (By.CSS_SELECTOR, "input[name='email'], input[type='email'], #email")
        self.phone = (By.CSS_SELECTOR, "input[name='mobile'], input[name='phone'], #phone")
        self.address = (By.CSS_SELECTOR, "input[name='address'], #address")
        self.city = (By.CSS_SELECTOR, "input[name='city'], #city")
        self.state = (By.CSS_SELECTOR, "input[name='state'], #state")
        self.postal_code = (By.CSS_SELECTOR, "input[name='pincode'], input[name='postal_code'], #postal_code")
        self.country = (By.CSS_SELECTOR, "input[name='country'], #country")
        
        # Billing Address
        self.same_as_shipping = (By.CSS_SELECTOR, "#same_as_shipping, input[name='same_as_shipping']")
        self.billing_form = (By.CSS_SELECTOR, ".billing-form, form[data-form='billing']")
        
        # Shipping Method
        self.shipping_method = (By.CSS_SELECTOR, ".shipping-method, input[name='shipping_method'], input[name='shipping']")
        self.standard_shipping = (By.CSS_SELECTOR, "input[name='shipping'][value='standard'], input[name='shipping'][value='50'], input[value='standard']")
        self.express_shipping = (By.CSS_SELECTOR, "input[name='shipping'][value='express'], input[name='shipping'][value='100'], input[value='express']")
        self.overnight_shipping = (By.CSS_SELECTOR, "input[value='overnight']")
        
        # Payment Information
        self.payment_form = (By.CSS_SELECTOR, ".payment-form, form[data-form='payment']")
        self.card_number = (By.CSS_SELECTOR, "#card_number, input[name='card_number']")
        self.card_name = (By.CSS_SELECTOR, "#cardholder_name, input[name='cardholder_name']")
        self.card_expiry = (By.CSS_SELECTOR, "#expiry_date, input[name='expiry_date']")
        self.card_cvv = (By.CSS_SELECTOR, "#cvv, input[name='cvv']")
        
        # Payment Methods
        self.payment_method = (By.CSS_SELECTOR, "input[name='payment_method']")
        self.credit_card_option = (By.CSS_SELECTOR, "input[value='credit_card']")
        self.debit_card_option = (By.CSS_SELECTOR, "input[value='debit_card']")
        self.upi_option = (By.CSS_SELECTOR, "input[value='upi']")
        self.wallet_option = (By.CSS_SELECTOR, "input[value='wallet']")
        self.netbanking_option = (By.CSS_SELECTOR, "input[value='netbanking'], input[value='net_banking']")
        self.payment_method_credit_xpath = (
            By.XPATH,
            "//label[contains(., 'Credit Card')] | //button[contains(., 'Credit Card')] "
            "| //div[contains(@class,'payment')][contains(., 'Credit Card')] "
            "| //*[contains(@class,'payment-method')][contains(., 'Credit Card')]",
        )
        self.payment_method_netbanking_xpath = (
            By.XPATH,
            "//label[contains(., 'Net Banking')] | //button[contains(., 'Net Banking')] "
            "| //*[contains(., 'Net Banking')][contains(., 'Bank') or contains(@class,'payment')]",
        )
        self.payment_method_upi_xpath = (
            By.XPATH,
            "//label[contains(., 'UPI')] | //button[contains(., 'UPI')] "
            "| //*[contains(@class,'payment')][contains(., 'UPI')]",
        )
        
        # Promo Code
        self.promo_code_input = (By.ID, "promo_code")
        self.apply_promo_btn = (By.CSS_SELECTOR, "button[data-action='apply_promo']")
        self.promo_discount = (By.CSS_SELECTOR, ".promo-discount, .discount")
        
        # Terms & Conditions
        self.terms_checkbox = (By.CSS_SELECTOR, "#agree_terms, input[name='agree_terms']")
        self.terms_link = (By.CSS_SELECTOR, "a[href*='terms']")
        
        # Action Buttons
        self.place_order_btn = (
            By.CSS_SELECTOR,
            "#placeOrderBtn, .place-order, button[data-action='place_order'], button.btn-checkout",
        )
        self.place_order_btn_xpath = (By.XPATH, "//button[contains(normalize-space(.), 'Place Order')]")
        self.continue_shopping_btn = (By.CSS_SELECTOR, ".continue-shopping, a[href*='shop']")
        self.back_to_cart_btn = (By.CSS_SELECTOR, ".back-to-cart, a[href*='cart']")
        
        # Error/Success Messages
        self.error_message = (By.CSS_SELECTOR, ".error, .alert-danger")
        self.success_message = (By.CSS_SELECTOR, ".success, .alert-success")
        self.order_confirmation = (By.CSS_SELECTOR, ".order-confirmation, .confirmation")
        
        # Loading/Processing
        self.processing_spinner = (By.CSS_SELECTOR, ".spinner, .loading")

    def open(self):
        self.driver.get(self.url)
        self._find(self.shipping_form)
        return self

    def has_element(self, locator) -> bool:
        """Check if at least one element exists for locator."""
        return len(self.driver.find_elements(*locator)) > 0

    def has_price_summary_ui(self) -> bool:
        return self.has_element(self.price_summary_heading) or self.has_element(self.order_summary)

    def has_payment_options_ui(self) -> bool:
        return (
            self.has_element(self.payment_options_heading)
            or self.has_element(self.payment_method_heading)
            or self.has_element(self.payment_form)
        )

    def _default_content(self):
        self.driver.switch_to.default_content()

    def _click_first_visible(self, locator) -> bool:
        for el in self.driver.find_elements(*locator):
            if el.is_displayed():
                self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
                try:
                    el.click()
                except Exception:
                    self.driver.execute_script("arguments[0].click();", el)
                return True
        return False

    def _fill_first_visible_in_context(self, locators, value: str) -> bool:
        for loc in locators:
            for el in self.driver.find_elements(*loc):
                if el.is_displayed() and el.is_enabled():
                    self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
                    el.clear()
                    el.send_keys(value)
                    return True
        return False

    def _fill_field_across_frames(self, locators, value: str) -> bool:
        self._default_content()
        if self._fill_first_visible_in_context(locators, value):
            self._default_content()
            return True
        frames = self.driver.find_elements(By.TAG_NAME, "iframe")
        for frame in frames:
            self._default_content()
            try:
                self.driver.switch_to.frame(frame)
                if self._fill_first_visible_in_context(locators, value):
                    self._default_content()
                    return True
            except Exception:
                pass
            self._default_content()
        self._default_content()
        return False

    def _all_card_number_locators(self):
        merged = [self.card_number] + list(_CARD_NUMBER_LOCS)
        uniq = []
        for item in merged:
            if item not in uniq:
                uniq.append(item)
        return uniq

    def _all_expiry_locators(self):
        merged = [self.card_expiry] + list(_EXPIRY_LOCS)
        uniq = []
        for item in merged:
            if item not in uniq:
                uniq.append(item)
        return uniq

    def _all_cvv_locators(self):
        merged = [self.card_cvv] + list(_CVV_LOCS)
        uniq = []
        for item in merged:
            if item not in uniq:
                uniq.append(item)
        return uniq

    def _all_cardholder_locators(self):
        merged = [self.card_name] + list(_CARD_NAME_LOCS)
        uniq = []
        for item in merged:
            if item not in uniq:
                uniq.append(item)
        return uniq

    def has_card_payment_fields(self) -> bool:
        locators = self._all_card_number_locators()
        self._default_content()
        for loc in locators:
            for el in self.driver.find_elements(*loc):
                if el.is_displayed():
                    return True
        frames = self.driver.find_elements(By.TAG_NAME, "iframe")
        for frame in frames:
            self._default_content()
            try:
                self.driver.switch_to.frame(frame)
                for loc in locators:
                    for el in self.driver.find_elements(*loc):
                        if el.is_displayed():
                            self._default_content()
                            return True
            except Exception:
                pass
            self._default_content()
        return False

    def has_credit_card_choice(self) -> bool:
        return self.has_element(self.credit_card_option) or bool(
            self.driver.find_elements(*self.payment_method_credit_xpath)
        )

    def has_upi_choice(self) -> bool:
        return self.has_element(self.upi_option) or bool(
            self.driver.find_elements(*self.payment_method_upi_xpath)
        )

    def has_net_banking_choice(self) -> bool:
        return self.has_element(self.netbanking_option) or bool(
            self.driver.find_elements(*self.payment_method_netbanking_xpath)
        )

    def has_netbanking_vendor_list(self) -> bool:
        src = self.driver.page_source
        return any(code in src for code in ("BARB_R", "PUNB_R", "CNRB", "UTBI", "Netbanking", "Net Banking"))

    def card_number_field_has_digits(self, min_digits: int = 13) -> bool:
        """True if a visible card field contains at least min_digits digits (main doc or iframe)."""

        def digit_count(value: str) -> int:
            return sum(1 for c in (value or "") if c.isdigit())

        def scan_context() -> bool:
            for loc in self._all_card_number_locators():
                for el in self.driver.find_elements(*loc):
                    if el.is_displayed():
                        if digit_count(el.get_attribute("value") or "") >= min_digits:
                            return True
            return False

        self._default_content()
        if scan_context():
            return True
        for frame in self.driver.find_elements(By.TAG_NAME, "iframe"):
            self._default_content()
            try:
                self.driver.switch_to.frame(frame)
                if scan_context():
                    self._default_content()
                    return True
            except Exception:
                pass
            self._default_content()
        return False

    def is_page_loaded(self) -> bool:
        """Check if checkout page is loaded"""
        try:
            self._find(self.shipping_form)
            return True
        except:
            return False

    # Order Summary Methods
    def get_order_total(self) -> str:
        """Get order total amount"""
        try:
            return self._find(self.order_total).text
        except:
            return "0"

    def get_subtotal(self) -> str:
        """Get subtotal amount"""
        try:
            return self._find(self.subtotal).text
        except:
            return "0"

    def get_shipping_cost(self) -> str:
        """Get shipping cost"""
        try:
            return self._find(self.shipping_cost).text
        except:
            return "0"

    def get_tax_amount(self) -> str:
        """Get tax amount"""
        try:
            return self._find(self.tax).text
        except:
            return "0"

    # Shipping Information Methods
    def fill_first_name(self, name: str):
        """Fill first name field"""
        return self._fill_input(self.first_name, name)

    def fill_last_name(self, name: str):
        """Fill last name field"""
        return self._fill_input(self.last_name, name)

    def fill_email(self, email: str):
        """Fill email field"""
        if not self.has_element(self.email):
            return self
        return self._fill_input(self.email, email)

    def fill_phone(self, phone: str):
        """Fill phone number field"""
        return self._fill_input(self.phone, phone)

    def fill_address(self, address: str):
        """Fill shipping address field"""
        return self._fill_input(self.address, address)

    def fill_city(self, city: str):
        """Fill city field"""
        return self._fill_input(self.city, city)

    def fill_state(self, state: str):
        """Fill state field"""
        return self._fill_input(self.state, state)

    def fill_postal_code(self, postal_code: str):
        """Fill postal code field"""
        return self._fill_input(self.postal_code, postal_code)

    def fill_country(self, country: str):
        """Fill country field"""
        if not self.has_element(self.country):
            return self
        return self._fill_input(self.country, country)

    def fill_shipping_address(self, first_name: str, last_name: str, email: str, 
                             phone: str, address: str, city: str, state: str, 
                             postal_code: str, country: str):
        """Fill complete shipping address"""
        self.fill_first_name(first_name)
        self.fill_last_name(last_name)
        self.fill_email(email)
        self.fill_phone(phone)
        self.fill_address(address)
        self.fill_city(city)
        self.fill_state(state)
        self.fill_postal_code(postal_code)
        self.fill_country(country)
        return self

    # Billing Address Methods
    def check_same_as_shipping(self):
        """Check 'same as shipping' checkbox"""
        if not self.has_element(self.same_as_shipping):
            return self
        return self._click(self.same_as_shipping)

    def is_same_as_shipping_checked(self) -> bool:
        """Check if 'same as shipping' is checked"""
        try:
            checkbox = self.driver.find_element(*self.same_as_shipping)
            return checkbox.is_selected()
        except:
            return False

    # Shipping Method Selection
    def select_standard_shipping(self):
        """Select standard shipping method"""
        return self._click(self.standard_shipping)

    def select_express_shipping(self):
        """Select express shipping method"""
        if not self.has_element(self.express_shipping):
            return self
        return self._click(self.express_shipping)

    def select_overnight_shipping(self):
        """Select overnight shipping method"""
        return self._click(self.overnight_shipping)

    # Payment Information Methods
    def fill_card_number(self, card_number: str):
        """Fill card number field (main page or payment iframe)."""
        self._fill_field_across_frames(self._all_card_number_locators(), card_number)
        return self

    def fill_cardholder_name(self, name: str):
        """Fill cardholder name when the field exists."""
        self._fill_field_across_frames(self._all_cardholder_locators(), name)
        return self

    def fill_expiry_date(self, expiry: str):
        """Fill expiry date field (MM/YY format)."""
        self._fill_field_across_frames(self._all_expiry_locators(), expiry)
        return self

    def fill_cvv(self, cvv: str):
        """Fill CVV field."""
        self._fill_field_across_frames(self._all_cvv_locators(), cvv)
        return self

    def fill_payment_details(self, card_number: str, cardholder_name: str, 
                            expiry_date: str, cvv: str):
        """Fill complete payment details"""
        self.fill_card_number(card_number)
        self.fill_cardholder_name(cardholder_name)
        self.fill_expiry_date(expiry_date)
        self.fill_cvv(cvv)
        return self

    # Payment Method Selection
    def select_credit_card(self):
        """Select credit card as payment method"""
        self._default_content()
        if self._click_first_visible(self.credit_card_option):
            return self
        if self._click_first_visible(self.payment_method_credit_xpath):
            return self
        return self

    def select_net_banking(self):
        """Select Net Banking payment rail."""
        self._default_content()
        if self._click_first_visible(self.netbanking_option):
            return self
        if self._click_first_visible(self.payment_method_netbanking_xpath):
            return self
        return self

    def select_debit_card(self):
        """Select debit card as payment method"""
        self._default_content()
        if self._click_first_visible(self.debit_card_option):
            return self
        debit_xpath = (By.XPATH, "//label[contains(., 'Debit')] | //button[contains(., 'Debit')]")
        if self._click_first_visible(debit_xpath):
            return self
        return self

    def select_upi(self):
        """Select UPI as payment method"""
        self._default_content()
        if self._click_first_visible(self.upi_option):
            return self
        if self._click_first_visible(self.payment_method_upi_xpath):
            return self
        return self

    def select_wallet(self):
        """Select wallet as payment method"""
        if not self.has_element(self.wallet_option):
            return self
        return self._click(self.wallet_option)

    # Promo Code Methods
    def enter_promo_code(self, promo_code: str):
        """Enter promo code"""
        if not self.has_element(self.promo_code_input):
            return self
        return self._fill_input(self.promo_code_input, promo_code)

    def apply_promo_code(self):
        """Click apply promo code button"""
        if not self.has_element(self.apply_promo_btn):
            return self
        return self._click(self.apply_promo_btn)

    def get_promo_discount(self) -> str:
        """Get promo code discount amount"""
        try:
            return self._find(self.promo_discount).text
        except:
            return "0"

    # Terms & Conditions
    def accept_terms(self):
        """Check terms and conditions checkbox"""
        if not self.has_element(self.terms_checkbox):
            return self
        return self._click(self.terms_checkbox)

    def is_terms_checked(self) -> bool:
        """Check if terms checkbox is checked"""
        try:
            checkbox = self.driver.find_element(*self.terms_checkbox)
            return checkbox.is_selected()
        except:
            return False

    # Order Placement
    def place_order(self):
        """Click place order button"""
        self._default_content()
        if self._click_first_visible(self.place_order_btn):
            return self
        return self._click(self.place_order_btn_xpath)

    # Navigation
    def continue_shopping(self):
        """Click continue shopping button"""
        return self._click(self.continue_shopping_btn)

    def back_to_cart(self):
        """Click back to cart button"""
        return self._click(self.back_to_cart_btn)

    # Error/Success Messages
    def get_error_message(self) -> str:
        """Get error message if checkout fails"""
        try:
            return self._find(self.error_message).text
        except:
            return ""

    def get_success_message(self) -> str:
        """Get success message"""
        try:
            return self._find(self.success_message).text
        except:
            return ""

    def has_order_confirmation(self) -> bool:
        """Check if order confirmation is displayed"""
        try:
            self._find(self.order_confirmation)
            return True
        except:
            return False

    def is_processing(self) -> bool:
        """Check if payment is processing"""
        try:
            self._find(self.processing_spinner)
            return True
        except:
            return False
