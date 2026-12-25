from datetime import timedelta, date

from playwright.sync_api import Page, expect

from config import USER


def test_suite_room_is_in_catalogue(page:Page):
    page.goto("/")

    form = page.get_by_test_id("login-form")
    form.get_by_label("Email").fill(USER["email"])
    form.get_by_label("Пароль").fill(USER["password"])
    form.get_by_role(role="button", name="Войти").click()

    page.get_by_role("button", name="Номера").click()
    cards = page.get_by_test_id("room-card")
    expect(cards).to_have_count(50)
    suite = cards.filter(has_text="№46")

    expect(suite).to_contain_text("suite")
    expect(suite).to_contain_text("$260")
    expect(suite.get_by_role(role="button", name="Забронировать")).to_be_enabled()


def test_search_free_suite(page:Page):
    page.goto("/")
    form = page.get_by_test_id("login-form")
    form.get_by_label("Email").fill(USER["email"])
    form.get_by_label("Пароль").fill(USER["password"])
    form.get_by_role(role="button", name="Войти").click()

    page.get_by_role("button", name="Номера").click()
    check_in = date.today() + timedelta(days=3000)
    check_out = check_in + timedelta(days=2)

    # print(type(check_in), check_out)
    # print(type(check_in.isoformat()),check_in.isoformat())

    arrival = page.get_by_label("Заезд",exact=True)
    departure = page.get_by_label("Выезд",exact=True)

    arrival.fill(check_in.isoformat())
    departure.fill(check_out.isoformat())

    expect(arrival).to_have_value(check_in.isoformat())
    expect(departure).to_have_value(check_out.isoformat())

    category = page.get_by_label("Категория")
    category.select_option("suite")

    page.get_by_role(role="button", name="Найти свободные").click()
    cards = page.get_by_test_id("room-card")
    summary = page.get_by_test_id("rooms-summary")
    expect(summary).to_contain_text("2 ноч.")
    expect(cards).to_have_count(5)


