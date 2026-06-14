from src.pages.base_page import BasePage


class CartPage(BasePage):
    page_name = "cart_page"

    def is_loaded(self):
        return self.is_visible("title")

    def has_product(self, product_name):
        return self.is_visible("item_by_name", product_name=product_name)

    def is_social_icon_clickable(self, icon_name):
        return self.is_clickable("social_media_icon_by_name", social_media_name=icon_name)
