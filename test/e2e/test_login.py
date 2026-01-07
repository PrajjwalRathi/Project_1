import pytest
from utils.constants import BASE_URL, INVENTORY_URL

def test_valid_login(login_page, inventory_page, test_data):
    """Test Case 1: Valid Login"""
    login_page.navigate(BASE_URL)
    login_page.login(test_data['valid_user'], test_data['password'])
    assert inventory_page.get_url() == INVENTORY_URL

def test_invalid_login(login_page, test_data):
    """Test Case 2: Login with Locked Out User"""
    login_page.navigate(BASE_URL)
    login_page.login(test_data['locked_user'], test_data['password'])
    assert "Epic sadface" in login_page.get_error_message()

def test_empty_login(login_page):
    """Test Case 3: Error Handling on Empty Form"""
    login_page.navigate(BASE_URL)
    login_page.login("", "")
    assert "Username is required" in login_page.get_error_message()