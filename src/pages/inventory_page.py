from src.pages.base_page import BasePage


class InventoryPage(BasePage):
    page_name = "inventory_page"

    def is_loaded(self):
        return self.is_visible("title")

    def add_product_to_cart(self, product_name):
        self.wait_for_visible("product_card_by_name", product_name=product_name)
        self.click("add_to_cart_by_name", product_name=product_name)

    def cart_count(self):
        return self.get_text("cart_badge")

    def open_cart(self):
        self.click("cart_link")
