import pytest
from pages.checkout_page import CheckoutPage
from utils.constants import BASE_URL

def test_end_to_end_purchase(page, login_page, inventory_page, test_data):
    """Test Case 4: Complex User Flow (Add to cart -> Checkout)"""
    checkout_page = CheckoutPage(page)

    # 1. Login
    login_page.navigate(BASE_URL)
    login_page.login(test_data['valid_user'], test_data['password'])
    
    # 2. Add Item
    inventory_page.add_backpack_to_cart()
    inventory_page.go_to_cart()
    
    # 3. Checkout Flow
    page.locator("[data-test='checkout']").click()
    checkout_page.fill_info(test_data['first_name'], test_data['last_name'], test_data['zip'])
    checkout_page.finish_order()
    
    assert "Thank you for your order!" in checkout_page.get_completion_message()

def test_navigation_menu(login_page, test_data, page):
    """Test Case 5: Navigation Verification"""
    login_page.navigate(BASE_URL)
    login_page.login(test_data['valid_user'], test_data['password'])
    
    # Open Menu
    page.locator("#react-burger-menu-btn").click()
    logout_link = page.locator("#logout_sidebar_link")
    
    assert logout_link.is_visible()