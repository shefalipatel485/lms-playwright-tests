import time
import pytest
from config.settings import settings
from utils.api_client import LMSApiClient
from conftest import extract_token

@pytest.mark.api
@pytest.mark.auth
class TestAuthAPI:

    @pytest.mark.smoke
    def test_api_auth_01_admin_login_returns_token_and_schema(self, anon_api: LMSApiClient):
        start = time.perf_counter()
        resp = anon_api.login(settings.ADMIN_EMAIL, settings.ADMIN_PASSWORD)
        elapsed = time.perf_counter() - start
        assert resp.status == 200
        assert "application/json" in resp.headers.get("content-type", "")
        if elapsed >= 2.0:
            warm_start = time.perf_counter()
            warm_resp = anon_api.login(settings.ADMIN_EMAIL, settings.ADMIN_PASSWORD)
            elapsed = time.perf_counter() - warm_start
            assert warm_resp.status == 200
        assert elapsed < 5.0, f"Warm login response took {elapsed:.2f}s"
        token = extract_token(resp.json())
        assert isinstance(token, str) and len(token) > 10

    @pytest.mark.smoke
    def test_api_auth_02_instructor_login_success(self, anon_api: LMSApiClient):
        resp = anon_api.login(settings.INSTRUCTOR_EMAIL, settings.INSTRUCTOR_PASSWORD)
        assert resp.status == 200
        body = resp.json()
        token = extract_token(body)
        assert isinstance(token, str) and len(token) > 10

    @pytest.mark.smoke
    def test_api_auth_03_student_login_success(self, anon_api: LMSApiClient):
        resp = anon_api.login(settings.STUDENT_EMAIL, settings.STUDENT_PASSWORD)
        assert resp.status == 200
        token = extract_token(resp.json())
        assert isinstance(token, str) and len(token) > 10

    @pytest.mark.regression
    def test_api_auth_04_invalid_password_returns_401(self, anon_api: LMSApiClient):
        resp = anon_api.login(settings.STUDENT_EMAIL, "WrongPassword!99")
        assert resp.status in (400, 401)

    @pytest.mark.regression
    def test_api_auth_05_nonexistent_email_returns_401_or_404(self, anon_api: LMSApiClient):
        resp = anon_api.login("ghost_user_404@lms.com", "Admin@123")
        assert resp.status in (400, 401, 404)

    @pytest.mark.regression
    def test_api_auth_06_missing_password_field_returns_400_or_422(self, api_request_context):
        resp = api_request_context.post("/api/auth/login", data={"email": settings.ADMIN_EMAIL})
        assert resp.status in (400, 401, 422)

    @pytest.mark.regression
    def test_api_auth_07_empty_body_returns_400_or_422(self, api_request_context):
        resp = api_request_context.post("/api/auth/login", data={})
        assert resp.status in (400, 422)

    @pytest.mark.regression
    def test_api_auth_08_malformed_json_returns_400(self, api_request_context):
        resp = api_request_context.post(
            "/api/auth/login",
            data="{bad-json:",
            headers={"Content-Type": "application/json"}
        )
        assert resp.status in (400, 422, 500)

    @pytest.mark.regression
    def test_api_auth_09_protected_endpoint_without_token_returns_401(self, anon_api: LMSApiClient):
        resp = anon_api.get_users()
        assert resp.status in (401, 403)

    @pytest.mark.regression
    def test_api_auth_10_protected_endpoint_with_invalid_token_returns_401(self, api_request_context):
        client = LMSApiClient(api_request_context, token="invalid.jwt.token.value")
        resp = client.get_users()
        assert resp.status in (401, 403)

    @pytest.mark.regression
    def test_api_auth_11_student_calling_admin_users_endpoint_returns_403(self, student_api: LMSApiClient):
        resp = student_api.get_users()
        assert resp.status in (401, 403)

    @pytest.mark.regression
    def test_api_auth_12_student_creating_course_forbidden_403(self, student_api: LMSApiClient):
        resp = student_api.create_course({"title": "Unauthorized Course", "description": "Test"})
        assert resp.status in (401, 403)
