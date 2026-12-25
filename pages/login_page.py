from playwright.sync_api import Page

class LoginPage:
    def __init__(self,page:Page):
        self.page = page
        self.form = page.get_by_test_id("login-form")
        self.email = self.form.get_by_label("Email")
        self.password = self.form.get_by_label("Пароль")
        self.submit = self.form.get_by_role(role="button", name="Войти")
        self.error = page.get_by_test_id("login-error")


    def open(self):
        self.page.goto("/")

    def login(self,email,password):
        self.email.fill(email)
        self.password.fill(password)
        self.submit.click()