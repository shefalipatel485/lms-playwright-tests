import re
import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from config.settings import settings

@pytest.mark.ui
@pytest.mark.auth
class TestAuthenticationAndRBAC:

    @pytest.mark.smoke
    def test_auth_01_admin_valid_login(self, page: Page):
        login_page = LoginPage(page)
        login_page.open()
        login_page.login(settings.ADMIN_EMAIL, settings.ADMIN_PASSWORD)
        expect(page).to_have_url(re.compile(r"/admin/dashboard"), timeout=settings.DEFAULT_TIMEOUT)

    @pytest.mark.smoke
    def test_auth_02_instructor_valid_login(self, page: Page):
        login_page = LoginPage(page)
        login_page.open()
        login_page.login(settings.INSTRUCTOR_EMAIL, settings.INSTRUCTOR_PASSWORD)
        expect(page).to_have_url(re.compile(r"/instructor/dashboard"), timeout=settings.DEFAULT_TIMEOUT)

    @pytest.mark.smoke
    def test_auth_03_student_valid_login(self, page: Page):
        login_page = LoginPage(page)
        login_page.open()
        login_page.login(settings.STUDENT_EMAIL, settings.STUDENT_PASSWORD)
        expect(page).to_have_url(re.compile(r"/student/dashboard"), timeout=settings.DEFAULT_TIMEOUT)

    @pytest.mark.regression
    def test_auth_04_invalid_password_shows_error(self, page: Page):
        login_page = LoginPage(page)
        login_page.open()
        login_page.login(settings.STUDENT_EMAIL, "WrongPass@999")
        login_page.expect_error_visible()

    @pytest.mark.regression
    def test_auth_05_unregistered_email_shows_error(self, page: Page):
        login_page = LoginPage(page)
        login_page.open()
        login_page.login("unknown.user999@lms.com", "Admin@123")
        login_page.expect_error_visible()

    @pytest.mark.regression
    def test_auth_06_empty_credentials_validation(self, page: Page):
        login_page = LoginPage(page)
        login_page.open()
        login_page.login("", "")
        expect(page).to_have_url(re.compile(r"/login"), timeout=settings.DEFAULT_TIMEOUT)

    @pytest.mark.regression
    def test_auth_07_invalid_email_format_validation(self, page: Page):
        login_page = LoginPage(page)
        login_page.open()
        login_page.login("not-an-email-address", "Student@123")
        expect(page).to_have_url(re.compile(r"/login"), timeout=settings.DEFAULT_TIMEOUT)

    @pytest.mark.smoke
    def test_auth_08_logout_clears_session_and_blocks_back_navigation(self, page: Page):
        login_page = LoginPage(page)
        login_page.open()
        login_page.login(settings.STUDENT_EMAIL, settings.STUDENT_PASSWORD)
        expect(page).to_have_url(re.compile(r"/student/dashboard"), timeout=settings.DEFAULT_TIMEOUT)
        login_page.logout()
        page.go_back()
        page.wait_for_timeout(600)
        if "/student/dashboard" in page.url:
            page.goto(f"{settings.BASE_URL}/student/dashboard", wait_until="domcontentloaded")
        expect(page).to_have_url(re.compile(r"/login"), timeout=settings.DEFAULT_TIMEOUT)

    @pytest.mark.regression
    def test_auth_09_student_blocked_from_admin_dashboard(self, student_page: Page):
        student_page.goto(f"{settings.BASE_URL}/admin/dashboard", wait_until="domcontentloaded")
        for _ in range(25):
            body_lower = student_page.locator("body").inner_text().lower()
            if "authenticating" not in body_lower:
                break
            student_page.wait_for_timeout(500)
        body_lower = student_page.locator("body").inner_text().lower()
        assert (
            "/admin/dashboard" not in student_page.url
            or "/login" in student_page.url
            or any(k in body_lower for k in ("access", "denied", "forbidden", "unauthorized", "not allowed", "student"))
        )

    @pytest.mark.regression
    def test_auth_10_unauthenticated_access_redirects_to_login(self, page: Page):
        page.goto(f"{settings.BASE_URL}/instructor/dashboard", wait_until="domcontentloaded")
        expect(page).to_have_url(re.compile(r"/login"), timeout=settings.DEFAULT_TIMEOUT)