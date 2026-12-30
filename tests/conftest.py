import pytest
from playwright.sync_api import Page

from data import new_user

from models import User
from pages.auth import AuthPage


@pytest.fixture
def auth_page(page: Page):
    return AuthPage(page).open()

@pytest.fixture
def user() -> User:
    return new_user()