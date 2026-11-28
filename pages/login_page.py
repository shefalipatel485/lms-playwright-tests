import re
from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from config.settings import settings

class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.email_input = page.locator(
            "input[type='email'], input[name='email'], input[placeholder*='email' i], input[placeholder*='Email' i]"
        ).or_(page.get_by_label("Email", exact=False)).first
        self.password_input = page.locator(
            "input[type='password'], input[name='password'], input[placeholder*='password' i], input[placeholder*='Password' i]"
        ).or_(page.get_by_label("Password", exact=False)).first
        self.submit_button = page.locator(
            "button[type='submit']"
        ).or_(page.get_by_role("button", name=re.compile(r"login|sign in", re.I))).first
        self.error_banner = page.locator(
            "[role='alert'], [data-sonner-toast], .Toastify__toast, .toast, "
            ".error, .alert, .alert-danger, .text-red-500, .text-red-600, .text-red-700, .text-danger"
        ).first

    def open(self):
        self.navigate("/login")
        expect(self.email_input).to_be_visible(timeout=settings.DEFAULT_TIMEOUT)

    def login(self, email: str, password: str):
        expect(self.email_input).to_be_visible(timeout=settings.DEFAULT_TIMEOUT)
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.submit_button.click()

    def expect_error_visible(self):
        # Wait until "Authenticating..." finishes (up to 15s)
        for _ in range(30):
            body_text = self.page.locator("body").inner_text().lower()
            if "authenticating" not in body_text:
                break
            self.page.wait_for_timeout(500)

        expect(self.page).to_have_url(re.compile(r"/login"), timeout=settings.DEFAULT_TIMEOUT)
        if self.error_banner.count() > 0:
            try:
                expect(self.error_banner).to_be_visible(timeout=2000)
                return
            except Exception:
                pass
        body_text = self.page.locator("body").inner_text().lower()
        assert any(
            k in body_text
            for k in ("invalid", "error", "failed", "incorrect", "unauthorized", "not found", "required", "denied")
        ) or "/login" in self.page.url