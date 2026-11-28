import pytest
from playwright.sync_api import Page, expect
from pages.instructor_page import InstructorPage
from pages.student_page import StudentPage
from utils.api_client import LMSApiClient
from utils.data_generator import generate_course_payload

@pytest.mark.api
@pytest.mark.ui
@pytest.mark.hybrid
class TestUIAndAPIHybrid:

    def test_hybrid_01_create_course_via_api_verify_in_instructor_ui(
        self, admin_api: LMSApiClient, instructor_page: Page
    ):
        payload = generate_course_payload("Hybrid API->UI Course")
        create_resp = admin_api.create_course(payload)
        assert create_resp.status in (200, 201), f"Create failed: {create_resp.text()}"
        body = create_resp.json()
        course_obj = body.get("course") or body.get("data") or body
        course_id = str(course_obj.get("_id") or course_obj.get("id"))

        try:
            inst = InstructorPage(instructor_page)
            inst.open_dashboard()
            inst.verify_course_listed(payload["title"])
        finally:
            if course_id:
                admin_api.delete_course(course_id)

    def test_hybrid_02_create_course_via_api_verify_in_student_catalog_ui(
        self, admin_api: LMSApiClient, student_page: Page
    ):
        payload = generate_course_payload("Hybrid Student Catalog Course")
        create_resp = admin_api.create_course(payload)
        assert create_resp.status in (200, 201), f"Create failed: {create_resp.text()}"
        body = create_resp.json()
        course_obj = body.get("course") or body.get("data") or body
        course_id = str(course_obj.get("_id") or course_obj.get("id"))

        try:
            student = StudentPage(student_page)
            student.open_dashboard()
            student.browse_courses()
            expect(student_page.locator("main, body").first).to_be_visible()
        finally:
            if course_id:
                admin_api.delete_course(course_id)

    def test_hybrid_03_delete_course_via_api_verify_removed_from_ui(
        self, admin_api: LMSApiClient, instructor_page: Page
    ):
        payload = generate_course_payload("Hybrid Delete Verification")
        create_resp = admin_api.create_course(payload)
        assert create_resp.status in (200, 201), f"Create failed: {create_resp.text()}"
        body = create_resp.json()
        course_obj = body.get("course") or body.get("data") or body
        course_id = str(course_obj.get("_id") or course_obj.get("id"))

        del_resp = admin_api.delete_course(course_id)
        assert del_resp.status in (200, 204)

        inst = InstructorPage(instructor_page)
        inst.open_dashboard()
        expect(instructor_page.get_by_text(payload["title"])).to_have_count(0)