from playwright.sync_api import Page, expect


class BookingForm:
    def __init__(self, page: Page):
        self.page = page
        self.dialog = page.get_by_role("dialog")
        self.name = self.dialog.get_by_label("Имя гостя *")
        self.email = self.dialog.get_by_label("Email")
        self.room = self.dialog.get_by_label("Номер")
        self.guests = self.dialog.get_by_label("Гостей ")
        self.check_in = self.dialog.get_by_label("Заезд")
        self.check_out = self.dialog.get_by_label("Выезд")
        self.price = self.dialog.get_by_test_id("booking-price-value")
        self.submit = self.dialog.get_by_role("button",name="Создать")
        self.error = self.dialog.get_by_role("alert")


    def fill_guest(self, name,email):
        self.name.fill(name)
        self.email.fill(email)

    def choose_room(self,number):
        self.room.select_option(str(number))

    def set_guest(self,count):
        self.guests.fill(str(count))

    def set_dates(self,check_in,check_out):
        self.check_in.fill(check_in)
        self.check_out.fill(check_out)

    def submit_booking(self):
        self.submit.click()







