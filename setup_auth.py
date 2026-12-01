from pages.login_page import LoginPage
from config.settings import SALESFORCE_USERNAME, SALESFORCE_PASSWORD


def create_auth(browser):

    context = browser.new_context()

    page = context.new_page()

    login_page = LoginPage(page)

    login_page.open()

    login_page.login(
        SALESFORCE_USERNAME,
        SALESFORCE_PASSWORD
    )

    print("Waiting for OTP verification...")

    # Keep browser open for manual OTP
    page.pause()

    print("After OTP URL:", page.url)

    context.storage_state(
        path="auth.json"
    )

    context.close()