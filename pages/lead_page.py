from playwright.sync_api import Page, expect

from config.environment import BASE_URL


class LeadPage:
    def __init__(self, page: Page):
        self.page = page

    def go_to_leads(self):
        print(self.page.url)
        print(self.page.title())
        self.page.goto(
            f"{BASE_URL}/lightning/o/Lead/list"
        )
        self.page.get_by_title("Leads").click()


    def click_new_lead(self):
        self.page.get_by_role("button", name="New").click()

    def create_new_lead(self):
        self.page.get_by_placeholder("Last Name").fill("Sharvana")
        self.page.locator('input[name="Company"]').fill("blockrock")
        self.page.locator('button[name="SaveEdit"]').click()






