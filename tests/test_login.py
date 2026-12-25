import re

import pytest
from playwright.sync_api import Page, expect
from config import USER
from pages.login_page import LoginPage


def test_page_is_shown(page: Page):
    login = LoginPage(page)
    login.open()

    expect(page).to_have_title(re.compile("QA Bookings"))
    expect(page.get_by_role(role="heading",name="Добро пожаловать")).to_be_visible()
    expect(login.submit).to_be_visible()


def test_practice_locators(page: Page):
    page.goto("/")

    button = page.get_by_role("button",name="Войти")
    expect(button).to_be_visible()

    form = page.get_by_test_id("login-form")
    expect(form).to_be_visible()

    email = form.get_by_label("Email")
    expect(email).to_be_visible()

    email.fill("test@gmail.com")
    expect(email).to_have_value("test@gmail.com")

def test_user_can_login(page: Page):

    login = LoginPage(page)
    login.open()

    login.login(USER["email"], USER["password"])


    expect(page.get_by_test_id("user-name")).to_have_text("Anna Levi")
    rows = page.get_by_test_id("booking-row")
    expect(rows.first).to_be_visible()
    assert rows.count() >0



def test_wrong_password_is_rejected(page: Page):
    page.goto("/")

    form = page.get_by_test_id("login-form")
    form.get_by_label("Email").fill(USER["email"])
    form.get_by_label("Пароль").fill(USER["wrong_password"])
    form.get_by_role(role="button",name="Войти").click()

    expect(form.get_by_role("alert")).to_have_text("Email or password is incorrect")


@pytest.mark.parametrize(
"email,password,message",
    [
        (USER["email"],"wrong-password","Email or password is incorrect"),
        ("nobody@gmail.com", USER["password"],"Email or password is incorrect"),
        ("",USER["password"],"Request validation failed")
    ],
    ids =   ["wrong_password","unknown_email","empty_email"]
)
def test_login_is_rejected(page: Page,email,password,message):
    login = LoginPage(page)
    login.open()

    login.login(email, password)

    expect(login.error).to_contain_text(message)
    expect(login.form).to_be_visible()

def test_user_can_login_out(page: Page):
    login = LoginPage(page)
    login.open()

    login.login(USER["email"], USER["password"])

    page.get_by_role(role="button", name="Выйти").click()

    expect(page.get_by_test_id("user-name")).to_have_text("Anna Levi")
    expect(page.get_by_test_id("login-form")).to_be_visible()

    expect(page.get_by_test_id("user-chip")).to_be_hidden()


