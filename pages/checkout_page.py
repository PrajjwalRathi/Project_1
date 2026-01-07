from pages.base_page import BasePage

class CheckoutPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.first_name = page.locator("[data-test='firstName']")
        self.last_name = page.locator("[data-test='lastName']")
        self.zip_code = page.locator("[data-test='postalCode']")
        self.continue_btn = page.locator("[data-test='continue']")
        self.finish_btn = page.locator("[data-test='finish']")
        self.complete_header = page.locator(".complete-header")

    def fill_info(self, fname, lname, zip):
        self.first_name.fill(fname)
        self.last_name.fill(lname)
        self.zip_code.fill(zip)
        self.continue_btn.click()

    def finish_order(self):
        self.finish_btn.click()

    def get_completion_message(self):
        return self.complete_header.inner_text()