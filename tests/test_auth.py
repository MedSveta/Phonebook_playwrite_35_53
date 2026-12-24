
import  pytest
from playwright.sync_api import Page, expect

from pages.auth import AuthPage
from data import exists_user


def test_login_link_open(page: Page):
    page.goto("/home")
    auth_page = AuthPage(page)
    auth_page.login_link.click()
    expect(auth_page.login_button).to_be_visible()

def test_login_positive(page: Page):
    page.goto("/home")
    auth_page = AuthPage(page)
    auth_page.login_link.click()
    auth_page.login(exists_user())

