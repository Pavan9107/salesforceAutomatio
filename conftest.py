import os
import pytest

from config.environment import BASE_URL


@pytest.fixture
def logged_in_page(browser):

    if not os.path.exists("auth.json"):
        pytest.fail("auth.json missing")

    context = browser.new_context(
        storage_state="auth.json"
    )

    page = context.new_page()

    page.goto(BASE_URL)

    yield page

    context.close()