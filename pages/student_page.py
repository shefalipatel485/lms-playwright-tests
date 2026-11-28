from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from config.settings import settings

class StudentPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.search_input = page.locator(
            "input[placeholder*='Search' i], input[type='search']"
        ).first
        self.course_cards = page.locator(
            "[data-testid='course-card'], .course-card, .card, main .grid > div, table tbody tr"
        )
        self.enroll_button = page.locator(
            "button:has-text('Enroll'), a:has-text('Enroll')"
        ).first
        self.mark_complete_btn = page.locator(
            "button:has-text('Complete'), button:has-text('Mark')"
        ).first
        self.profile_name_input = page.locator("input[name='name'], input[placeholder*='Name' i]").first
        self.save_profile_btn = page.locator(
            "button:has-text('Save'), button:has-text('Update'), button[type='submit']"
        ).first

    def open_dashboard(self):
        self.navigate("/student/dashboard")
        expect(self.page.locator("main, body").first).to_be_visible(timeout=settings.DEFAULT_TIMEOUT)

    def browse_courses(self):
        self.click_nav_or_fallback("Browse", "/student/courses")

    def open_my_courses(self):
        self.click_nav_or_fallback("My Courses", "/student/my-courses")

    def open_profile(self):
        self.click_nav_or_fallback("Profile", "/student/profile")

    def search_course(self, keyword: str):
        expect(self.search_input).to_be_visible(timeout=settings.DEFAULT_TIMEOUT)
        self.search_input.fill(keyword)
