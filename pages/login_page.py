from playwright.sync_api import Page
from config.environment import BASE_URL

class LoginPage:
    def __init__(self, page:Page):
        self.page = page

        self.username = page.get_by_role("textbox", name="Username")
        self.login_button = page.get_by_role("button", name="Log In")
        self.password = page.get_by_role("textbox", name="Password")


    def open(self):
        self.page.goto(BASE_URL)

    def login(self,username,password):
        self.username.fill(username)
        self.login_button.click()
        self.password.fill(password)
        self.login_button.click()

