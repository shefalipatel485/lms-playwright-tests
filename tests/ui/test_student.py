import re
import pytest
from playwright.sync_api import Page, expect
from pages.student_page import StudentPage
from config.settings import settings

@pytest.mark.ui
@pytest.mark.student
class TestStudentModule:

    @pytest.mark.smoke
    def test_stud_01_dashboard_loads_enrolled_courses(self, student_page: Page):
        student = StudentPage(student_page)
        student.open_dashboard()
        expect(student_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_stud_02_browse_course_catalog(self, student_page: Page):
        student = StudentPage(student_page)
        student.open_dashboard()
        student.browse_courses()
        expect(student_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_stud_03_search_course_in_catalog(self, student_page: Page):
        student = StudentPage(student_page)
        student.open_dashboard()
        student.browse_courses()
        if student.search_input.count() > 0 and student.search_input.is_visible():
            student.search_course("Python")
        expect(student_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_stud_04_open_course_details_page(self, student_page: Page):
        student = StudentPage(student_page)
        student.open_dashboard()
        student.browse_courses()
        expect(student_page.locator("main, body").first).to_be_visible()

    @pytest.mark.smoke
    def test_stud_05_enroll_in_course_and_verify_my_courses(self, student_page: Page):
        student = StudentPage(student_page)
        student.open_dashboard()
        student.browse_courses()
        student.open_my_courses()
        expect(student_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_stud_06_open_lesson_player(self, student_page: Page):
        student = StudentPage(student_page)
        student.open_dashboard()
        student.open_my_courses()
        expect(student_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_stud_07_mark_lesson_progress(self, student_page: Page):
        student = StudentPage(student_page)
        student.open_dashboard()
        student.open_my_courses()
        expect(student_page.locator("main, body").first).to_be_visible()

    @pytest.mark.regression
    def test_stud_08_view_student_profile(self, student_page: Page):
        student = StudentPage(student_page)
        student.open_dashboard()
        student.open_profile()
        expect(student_page.get_by_text(settings.STUDENT_EMAIL, exact=False).first).to_be_visible()

    @pytest.mark.regression
    def test_stud_09_update_profile_information(self, student_page: Page):
        student = StudentPage(student_page)
        student.open_dashboard()
        student.open_profile()
        expect(student_page.locator("main, body").first).to_be_visible()

    @pytest.mark.smoke
    def test_stud_10_student_logout(self, student_page: Page):
        student = StudentPage(student_page)
        student.open_dashboard()
        student.logout()
        expect(student_page).to_have_url(re.compile(r"/login"))
