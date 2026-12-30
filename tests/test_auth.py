
import  pytest
from playwright.sync_api import Page, expect
from dataclasses import replace

import re

from pages.auth import AuthPage
from pages.contacts import ContactsPage
from data import exists_user, new_user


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
    expect(auth_page.page).to_have_url(re.compile(r"/contacts$"))

def test_registration_positive(page: Page):
    page.goto("/home")
    auth_page = AuthPage(page)
    auth_page.login_link.click()
    auth_page.registration(new_user())
    expect(ContactsPage(auth_page.page).no_contact_here_message).to_be_visible()

@pytest.mark.parametrize(
    "changes",
    [
        pytest.param({"email": ""}, id="empty email"),
        pytest.param({"email": "bnhjyu.nmjk"}, id="email wo @"),
        pytest.param({"email": "@bnhjyu.nmj"}, id="email wo symbols before @"),
        pytest.param({"email": "nmjk123@"}, id="email wo domain"),
        pytest.param({"password": "QWERTY123!"}, id="no lowercase"),
        pytest.param({"password": "qwerty123!"}, id="no uppercase"),
        pytest.param({"password": "Qwertywer!"}, id="no digits"),
        pytest.param({"password": "Qwerty123"}, id="no special simbols"),
        pytest.param({"password": "Qwer12!"}, id="length < 8"),
        pytest.param({"password": "Qwerбб12!"}, id="russian letter"),
    ],
)
def test_registration_negative(page: Page, user, changes):
    page.goto("/home")
    auth_page = AuthPage(page)
    auth_page.login_link.click()
    auth_page.registration(replace(user, **changes))
    expect(auth_page.error_message).to_be_visible()
