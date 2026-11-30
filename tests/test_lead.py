from pages.lead_page import LeadPage

def test_lead(logged_in_page):
    page = logged_in_page
    lead = LeadPage(page)
    lead.go_to_leads()
    lead.click_new_lead()
    lead.create_new_lead()


