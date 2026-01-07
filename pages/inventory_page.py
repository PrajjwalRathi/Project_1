from pages.base_page import BasePage

class InventoryPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.header_title = page.locator(".title")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.add_to_cart_backpack = page.locator("[data-test='add-to-cart-sauce-labs-backpack']")
        self.cart_link = page.locator(".shopping_cart_link")

    def add_backpack_to_cart(self):
        self.add_to_cart_backpack.click()

    def go_to_cart(self):
        self.cart_link.click()