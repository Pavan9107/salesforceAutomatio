import os
import pytest

from config.environment import BASE_URL
from setup_auth import create_auth


@pytest.fixture
def logged_in_page(browser):
    print("Current working directory:", os.getcwd())
    print("Does auth.json exist?", os.path.exists("auth.json"))

    if not os.path.exists("auth.json"):

        print("Auth file missing. Creating...")
        create_auth(browser)


    context = browser.new_context(
        storage_state="auth.json"
    )
    print(context.cookies())

    page = context.new_page()



    page.goto(f"{BASE_URL}/lightning/page/home")
    print(page.url)
    print(page.title())

    yield page


    context.close()