from playwright.sync_api import Page, expect

class BookingsPage:
    def __init__(self,page:Page):
        self.page = page
        self.new_button = page.get_by_test_id("new-booking-button")
        self.search = page.get_by_label("Поиск по имени гостя")
        self.rows = page.get_by_test_id("booking-row")

    def open_new_booking(self):
        self.new_button.click()

    def find_guest(self,name):
        self.search.fill(name)


    def row_of(self,name):
        return self.rows.filter(has_text=name)
