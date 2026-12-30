from playwright.sync_api import Page, Locator

from pages.base import BasePage

class ContactsPage(BasePage):
    path = "/contacts"

    def __init__(self, page: Page):
        super().__init__(page)
        self.no_contact_here_message = page.locator("h1", has_text=" No Contacts here!")
