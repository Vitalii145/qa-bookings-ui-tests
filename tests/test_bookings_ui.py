from playwright.sync_api import Page, expect

from config import USER
from pages.bookings_page import BookingsPage
from pages.login_page import LoginPage


def test_existing_is_found_by_name(page:Page):
    login = LoginPage(page)
    login.open()

    login.login(USER["email"], USER["password"])
    booking = BookingsPage(page)
    booking.find_guest("Sara Katz")

    row=booking.rows_of("Sara Katz")
    expect(row).to_have_count(1)
    expect(row.get_by)

def test_existing_booking():
    pass

