from pages.login_page import LoginPage

from config.credentials import USERNAME, PASSWORD


def create_auth(browser):

        context = browser.new_context()

        page = context.new_page()

        login_page = LoginPage(page)

        login_page.open()

        login_page.login(
            USERNAME,
            PASSWORD
        )

        page.wait_for_url("**/lightning/**", timeout=60000)

        print("After login URL:", page.url)
        print("After login title:", page.title())

        page.wait_for_timeout(5000)

        context.storage_state(
            path="auth.json"
        )

        context.close()


