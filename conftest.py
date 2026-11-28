import os
import pytest
from playwright.sync_api import Browser, Playwright
from config.settings import settings
from pages.login_page import LoginPage
from utils.api_client import LMSApiClient

AUTH_DIR = ".auth"
os.makedirs(AUTH_DIR, exist_ok=True)

ROLE_CREDENTIALS = {
    "admin": (settings.ADMIN_EMAIL, settings.ADMIN_PASSWORD, "/admin/dashboard"),
    "instructor": (settings.INSTRUCTOR_EMAIL, settings.INSTRUCTOR_PASSWORD, "/instructor/dashboard"),
    "student": (settings.STUDENT_EMAIL, settings.STUDENT_PASSWORD, "/student/dashboard"),
}

def extract_token(body: dict) -> str:
    if not isinstance(body, dict):
        return ""
    return (
        body.get("access_token")
        or body.get("token")
        or body.get("accessToken")
        or body.get("data", {}).get("access_token", "")
        or body.get("data", {}).get("token", "")
        or ""
    )

def _ensure_storage_state(browser: Browser, role: str) -> str:
    state_path = os.path.join(AUTH_DIR, f"{role}_state.json")
    if os.path.exists(state_path):
        os.remove(state_path)

    email, password, expected_dash = ROLE_CREDENTIALS[role]
    nav_timeout = max(settings.DEFAULT_TIMEOUT, 60000)

    last_exc = None
    for attempt in range(2):
        context = browser.new_context()
        page = context.new_page()
        page.set_default_timeout(nav_timeout)
        try:
            login_page = LoginPage(page)
            login_page.open()
            login_page.login(email, password)
            page.wait_for_url(f"**{expected_dash}**", timeout=nav_timeout)
            context.storage_state(path=state_path)
            context.close()
            return state_path
        except Exception as exc:
            last_exc = exc
            context.close()
            if attempt == 1:
                raise last_exc

def _build_role_page(browser: Browser, storage_state_path: str):
    context = browser.new_context(
        storage_state=storage_state_path,
        record_video_dir="reports/videos/",
    )
    page = context.new_page()
    page.set_default_timeout(max(settings.DEFAULT_TIMEOUT, 45000))
    return context, page

@pytest.fixture(scope="session")
def admin_storage_state(browser: Browser) -> str:
    return _ensure_storage_state(browser, "admin")

@pytest.fixture(scope="session")
def instructor_storage_state(browser: Browser) -> str:
    return _ensure_storage_state(browser, "instructor")

@pytest.fixture(scope="session")
def student_storage_state(browser: Browser) -> str:
    return _ensure_storage_state(browser, "student")

@pytest.fixture
def admin_page(browser: Browser, admin_storage_state: str):
    context, page = _build_role_page(browser, admin_storage_state)
    yield page
    context.close()

@pytest.fixture
def instructor_page(browser: Browser, instructor_storage_state: str):
    context, page = _build_role_page(browser, instructor_storage_state)
    yield page
    context.close()

@pytest.fixture
def student_page(browser: Browser, student_storage_state: str):
    context, page = _build_role_page(browser, student_storage_state)
    yield page
    context.close()

@pytest.fixture(scope="session")
def api_request_context(playwright: Playwright):
    ctx = playwright.request.new_context(
        base_url=settings.API_BASE_URL,
        timeout=max(settings.API_TIMEOUT, 60000),
        extra_http_headers={"Accept": "application/json"},
    )
    yield ctx
    ctx.dispose()

def _fetch_token(api_request_context, email: str, password: str) -> str:
    client = LMSApiClient(api_request_context)
    resp = client.login(email, password)
    assert resp.ok, f"API login failed for {email}: {resp.status} {resp.text()}"
    body = resp.json()
    token = extract_token(body)
    assert token, f"No token found in login response: {body}"
    return token

@pytest.fixture(scope="session")
def admin_token(api_request_context) -> str:
    return _fetch_token(api_request_context, settings.ADMIN_EMAIL, settings.ADMIN_PASSWORD)

@pytest.fixture(scope="session")
def instructor_token(api_request_context) -> str:
    return _fetch_token(api_request_context, settings.INSTRUCTOR_EMAIL, settings.INSTRUCTOR_PASSWORD)

@pytest.fixture(scope="session")
def student_token(api_request_context) -> str:
    return _fetch_token(api_request_context, settings.STUDENT_EMAIL, settings.STUDENT_PASSWORD)

@pytest.fixture
def admin_api(api_request_context, admin_token) -> LMSApiClient:
    return LMSApiClient(api_request_context, token=admin_token)

@pytest.fixture
def instructor_api(api_request_context, instructor_token) -> LMSApiClient:
    return LMSApiClient(api_request_context, token=instructor_token)

@pytest.fixture
def student_api(api_request_context, student_token) -> LMSApiClient:
    return LMSApiClient(api_request_context, token=student_token)

@pytest.fixture
def anon_api(api_request_context) -> LMSApiClient:
    return LMSApiClient(api_request_context, token=None)

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        for fixture_name in ("page", "admin_page", "instructor_page", "student_page"):
            page = item.funcargs.get(fixture_name)
            if page:
                os.makedirs("reports/screenshots", exist_ok=True)
                screenshot_path = f"reports/screenshots/{item.name}.png"
                page.screenshot(path=screenshot_path, full_page=True)
                break