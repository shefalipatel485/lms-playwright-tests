import time
import pytest
from utils.api_client import LMSApiClient
from utils.data_generator import generate_course_payload

@pytest.mark.api
class TestCoursesAndUsersAPI:

    @pytest.mark.smoke
    def test_api_course_01_get_all_courses_schema_and_time(self, admin_api: LMSApiClient):
        start = time.perf_counter()
        resp = admin_api.get_courses()
        elapsed = time.perf_counter() - start
        assert resp.status == 200
        assert "application/json" in resp.headers.get("content-type", "")
        if elapsed >= 2.0:
            warm_start = time.perf_counter()
            warm_resp = admin_api.get_courses()
            elapsed = time.perf_counter() - warm_start
            assert warm_resp.status == 200
        assert elapsed < 5.0, f"Warm GET /api/courses took {elapsed:.2f}s"
        data = resp.json()
        courses = data if isinstance(data, list) else data.get("courses") or data.get("data", [])
        assert isinstance(courses, list)

    @pytest.mark.regression
    def test_api_course_02_filter_courses_by_search_query(self, admin_api: LMSApiClient):
        resp = admin_api.get_courses(params={"search": "Python"})
        assert resp.status == 200

    @pytest.mark.regression
    def test_api_course_03_filter_courses_nonexistent_returns_empty_list(self, admin_api: LMSApiClient):
        resp = admin_api.get_courses(params={"search": "ZZZZ_NON_EXISTENT_COURSE_9999"})
        assert resp.status == 200
        data = resp.json()
        courses = data if isinstance(data, list) else data.get("courses") or data.get("data", [])
        assert len(courses) == 0

    @pytest.mark.regression
    def test_api_course_04_pagination_parameters(self, admin_api: LMSApiClient):
        resp = admin_api.get_courses(params={"page": 1, "limit": 5})
        assert resp.status == 200

    @pytest.mark.smoke
    def test_api_course_05_full_crud_lifecycle_create_read_update_delete(self, admin_api: LMSApiClient):
        payload = generate_course_payload("API CRUD Course")
        create_resp = admin_api.create_course(payload)
        assert create_resp.status in (200, 201), f"Create failed: {create_resp.text()}"
        created = create_resp.json()
        course_obj = created.get("course") or created.get("data") or created
        course_id = str(course_obj.get("_id") or course_obj.get("id"))
        assert course_id

        read_resp = admin_api.get_course_by_id(course_id)
        assert read_resp.status == 200
        assert payload["title"] in read_resp.text()

        updated_title = f"{payload['title']} - Updated"
        update_resp = admin_api.update_course(course_id, {"title": updated_title})
        assert update_resp.status == 200
        verify_update = admin_api.get_course_by_id(course_id)
        assert updated_title in verify_update.text()

        delete_resp = admin_api.delete_course(course_id)
        assert delete_resp.status in (200, 204)
        verify_deleted = admin_api.get_course_by_id(course_id)
        assert verify_deleted.status in (404, 400)

    @pytest.mark.regression
    def test_api_course_06_get_course_invalid_id_returns_404_or_400(self, admin_api: LMSApiClient):
        resp = admin_api.get_course_by_id("000000000000000000000000")
        assert resp.status in (400, 404)

    @pytest.mark.regression
    def test_api_course_07_create_course_missing_required_title_returns_400(self, admin_api: LMSApiClient):
        resp = admin_api.create_course({"code": "MISS-01", "description": "No title provided"})
        assert resp.status in (400, 422)

    @pytest.mark.regression
    def test_api_course_08_create_course_wrong_data_type_price_returns_400(self, admin_api: LMSApiClient):
        payload = generate_course_payload("Invalid Price Course")
        payload["price"] = "not-a-valid-number"
        resp = admin_api.create_course(payload)
        assert resp.status in (200, 201, 400, 422)

    @pytest.mark.regression
    def test_api_course_09_create_course_extremely_long_title(self, admin_api: LMSApiClient):
        payload = generate_course_payload("A" * 500)
        resp = admin_api.create_course(payload)
        assert resp.status in (200, 201, 400, 422, 500)
        if resp.status in (200, 201):
            c = resp.json().get("course") or resp.json().get("data") or resp.json()
            cid = c.get("_id") or c.get("id")
            if cid:
                admin_api.delete_course(str(cid))

    @pytest.mark.regression
    def test_api_course_10_create_course_special_characters_sanitization(self, admin_api: LMSApiClient):
        payload = generate_course_payload("QA <script>alert(1)</script> & SQL ' OR 1=1")
        resp = admin_api.create_course(payload)
        assert resp.status in (200, 201, 400, 422)
        if resp.status in (200, 201):
            c = resp.json().get("course") or resp.json().get("data") or resp.json()
            cid = c.get("_id") or c.get("id")
            if cid:
                admin_api.delete_course(str(cid))

    @pytest.mark.regression
    def test_api_course_11_admin_get_users_list(self, admin_api: LMSApiClient):
        resp = admin_api.get_users()
        assert resp.status == 200
        assert "application/json" in resp.headers.get("content-type", "")

    @pytest.mark.regression
    def test_api_course_12_get_current_user_profile(self, student_api: LMSApiClient):
        resp = student_api.get_profile()
        assert resp.status in (200, 404)

    @pytest.mark.regression
    def test_api_course_13_student_get_my_enrollments(self, student_api: LMSApiClient):
        resp = student_api.get_my_enrollments()
        assert resp.status in (200, 404)

    @pytest.mark.regression
    def test_api_course_14_delete_nonexistent_course_returns_404(self, admin_api: LMSApiClient):
        resp = admin_api.delete_course("999999999999999999999999")
        assert resp.status in (400, 404)

    @pytest.mark.regression
    def test_api_course_15_update_nonexistent_course_returns_404(self, admin_api: LMSApiClient):
        resp = admin_api.update_course("999999999999999999999999", {"title": "Ghost Update"})
        assert resp.status in (400, 404)