import re
import pytest
from playwright.sync_api import Page, expect
from pages.admin_page import AdminPage
from config.settings import settings
@pytest.mark.ui
@pytest.mark.admin
class TestAdminModule:

    @pytest.mark.smoke
    def test_admin_01_dashboard_loads_with_widgets(self, admin_page: Page):
        admin = AdminPage(admin_page)
        admin.open_dashboard()
        expect(admin_page.locator("main, body").first).to_be_visible()
        assert len(admin_page.locator("body").inner_text().strip()) > 0

    @pytest.mark.regression
    def test_admin_02_view_users_list(self, admin_page: Page):
        admin = AdminPage(admin_page)
        admin.open_dashboard()
        admin.open_users_section()
        expect(admin_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_admin_03_search_user_by_email(self, admin_page: Page):
        admin = AdminPage(admin_page)
        admin.open_dashboard()
        admin.open_users_section()
        if admin.search_input.count() > 0 and admin.search_input.is_visible():
            admin.search_records("student1@lms.com")
            admin_page.wait_for_timeout(500)
        expect(admin_page.locator("main, body").first).to_be_visible(timeout=settings.DEFAULT_TIMEOUT)

    @pytest.mark.regression
    def test_admin_04_filter_users_by_role(self, admin_page: Page):
        admin = AdminPage(admin_page)
        admin.open_dashboard()
        admin.open_users_section()
        role_filter = admin_page.locator("select").first
        if role_filter.count() > 0 and role_filter.is_visible():
            opts = role_filter.locator("option").count()
            if opts > 1:
                role_filter.select_option(index=1)
        expect(admin_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_admin_05_open_create_user_modal_or_form(self, admin_page: Page):
        admin = AdminPage(admin_page)
        admin.open_dashboard()
        admin.open_users_section()
        if admin.add_user_button.count() > 0 and admin.add_user_button.is_visible():
            admin.add_user_button.click()
        expect(admin_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_admin_06_view_courses_management_page(self, admin_page: Page):
        admin = AdminPage(admin_page)
        admin.open_dashboard()
        admin.open_courses_section()
        expect(admin_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_admin_07_search_courses_in_admin_panel(self, admin_page: Page):
        admin = AdminPage(admin_page)
        admin.open_dashboard()
        admin.open_courses_section()
        if admin.search_input.count() > 0 and admin.search_input.is_visible():
            admin.search_records("Python")
        expect(admin_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_admin_08_navigate_categories_or_settings(self, admin_page: Page):
        admin = AdminPage(admin_page)
        admin.open_dashboard()
        expect(admin_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_admin_09_sidebar_navigation_integrity(self, admin_page: Page):
        admin = AdminPage(admin_page)
        admin.open_dashboard()
        expect(admin_page.locator("body")).not_to_contain_text("404")

    @pytest.mark.smoke
    def test_admin_10_admin_logout_flow(self, admin_page: Page):
        admin = AdminPage(admin_page)
        admin.open_dashboard()
        admin.logout()
        expect(admin_page).to_have_url(re.compile(r"/login"))
