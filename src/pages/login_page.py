from src.pages.base_page import BasePage


class LoginPage(BasePage):
    page_name = "login_page"

    def open(self):
        self.driver.get(self.settings.base_url)

    def login(self, username, password):
        self.type_text("username_input", username)
        self.type_text("password_input", password)
        self.click("login_button")
