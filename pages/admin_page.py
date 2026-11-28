from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from config.settings import settings

class AdminPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.stat_cards = page.locator(
            "[data-testid='stat-card'], .stat-card, .card, .shadow, main .grid > div, main > div > div"
        )
        self.search_input = page.locator(
            "input[placeholder*='Search' i], input[type='search'], input[placeholder*='Filter' i]"
        ).first
        self.user_rows = page.locator("table tbody tr, [data-testid='user-row'], ul li, .user-item")
        self.add_user_button = page.locator(
            "button:has-text('Add User'), button:has-text('Create User'), button:has-text('New User'), button:has-text('Add'), button:has-text('Create')"
        ).first

    def open_dashboard(self):
        self.navigate("/admin/dashboard")
        expect(self.page.locator("main, body").first).to_be_visible(timeout=settings.DEFAULT_TIMEOUT)

    def search_records(self, query: str):
        expect(self.search_input).to_be_visible(timeout=settings.DEFAULT_TIMEOUT)
        self.search_input.fill(query)

    def open_users_section(self):
        self.click_nav_or_fallback("Users", "/admin/users")

    def open_courses_section(self):
        self.click_nav_or_fallback("Courses", "/admin/courses")

    def open_reports_section(self):
        self.click_nav_or_fallback("Reports", "/admin/reports")

    def open_categories_section(self):
        self.click_nav_or_fallback("Categories", "/admin/categories")
