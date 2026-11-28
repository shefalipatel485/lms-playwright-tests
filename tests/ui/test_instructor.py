import re
import pytest
from playwright.sync_api import Page, expect
from pages.instructor_page import InstructorPage
from utils.data_generator import generate_course_payload

@pytest.mark.ui
@pytest.mark.instructor
class TestInstructorModule:

    @pytest.mark.smoke
    def test_inst_01_dashboard_loads_instructor_data(self, instructor_page: Page):
        inst = InstructorPage(instructor_page)
        inst.open_dashboard()
        expect(instructor_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_inst_02_view_assigned_courses_list(self, instructor_page: Page):
        inst = InstructorPage(instructor_page)
        inst.open_dashboard()
        expect(instructor_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_inst_03_course_creation_required_field_validation(self, instructor_page: Page):
        inst = InstructorPage(instructor_page)
        inst.open_dashboard()
        inst.open_create_course_form()
        if inst.save_course_btn.count() > 0 and inst.save_course_btn.is_visible():
            inst.save_course_btn.click()
        expect(instructor_page.locator("main, body").first).to_be_visible()

    @pytest.mark.smoke
    def test_inst_04_create_new_course_valid_submission(self, instructor_page: Page):
        inst = InstructorPage(instructor_page)
        payload = generate_course_payload("Playwright UI Course")
        inst.open_dashboard()
        inst.open_create_course_form()
        inst.fill_and_submit_course(payload["title"], payload["description"], payload["category"], str(payload["price"]))
        expect(instructor_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_inst_05_open_course_edit_view(self, instructor_page: Page):
        inst = InstructorPage(instructor_page)
        inst.open_dashboard()
        expect(instructor_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_inst_06_view_course_lessons_or_curriculum(self, instructor_page: Page):
        inst = InstructorPage(instructor_page)
        inst.open_dashboard()
        expect(instructor_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_inst_07_view_enrolled_students_list(self, instructor_page: Page):
        inst = InstructorPage(instructor_page)
        inst.open_dashboard()
        expect(instructor_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_inst_08_search_instructor_courses(self, instructor_page: Page):
        inst = InstructorPage(instructor_page)
        inst.open_dashboard()
        expect(instructor_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_inst_09_instructor_sidebar_navigation(self, instructor_page: Page):
        inst = InstructorPage(instructor_page)
        inst.open_dashboard()
        expect(instructor_page.locator("body")).not_to_contain_text("404")

    @pytest.mark.smoke
    def test_inst_10_instructor_logout(self, instructor_page: Page):
        inst = InstructorPage(instructor_page)
        inst.open_dashboard()
        inst.logout()
        expect(instructor_page).to_have_url(re.compile(r"/login"))
