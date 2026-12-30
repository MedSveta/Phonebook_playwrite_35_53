from playwright.sync_api import Page

from models import User
from pages.base import BasePage

class AuthPage(BasePage):

    path = "/login"

    def __init__(self, page: Page):
        super().__init__(page)
        self.login_button = page.get_by_role("button", name="login")
        self.email = page.locator("input[placeholder='Email']")
        self.password = page.locator("input[placeholder='Password']")
        self.registration_button = page.get_by_role("button", name="registration")
        self.error_message = page.locator("//*[text()='Registration failed with code 400']")

    def login(self, user: User) -> None:
        self.fill_form(user)
        self.login_button.click()

    def fill_form(self, user: User) -> None:
        self.email.fill(user.email)
        self.password.fill(user.password)

    def registration(self, user: User) -> None:
        self.fill_form(user)
        self.registration_button.click()

    def registration_wrong(self, user: User) -> None:
        self.fill_form(user)
        self.click_and_get_alert(self.registration_button)