# LMS Full-Stack Platform — Playwright (Python) E2E & API Automation Suite

Automated End-to-End UI and REST API testing framework built with **Python 3.10+**, **Playwright (Sync API)**, and **pytest** following the **Page Object Model (POM)** design pattern.

## 1. Application Exploration Summary (Per Role)
Before designing the automation suite, each role was explored manually to map routes, workflows, and network API calls:
* **Admin (`/admin/dashboard`)**: Platform analytics widgets, User Management (view/search/filter/create users), Course Management/oversight, Categories/Reports navigation, and session logout.
* **Instructor (`/instructor/dashboard`)**: Instructor summary metrics, My Courses list, Create/Edit Course forms (title, description, category, price validation), Lesson/Curriculum management, Enrolled Students list, and logout.
* **Student (`/student/dashboard`)**: Enrolled courses & learning progress dashboard, Course Catalog browsing/searching, Course Details & Enrollment flow, Lesson player & completion tracking, Profile management, and logout.
* **Backend API (`https://lms-backend-api-z581.onrender.com`)**: JWT Authentication (`POST /api/auth/login`), Courses CRUD (`GET/POST/PUT/DELETE /api/courses`), Users (`GET /api/users`), Profile (`GET /api/auth/me`), and Enrollments (`GET/POST /api/enrollments`).

## 2. Project Structure
```text
lms-playwright-tests/
├── config/
│   └── settings.py             # Environment variable loader (.env)
├── deliverables/
│   ├── Test_Case_Sheet.xlsx    # 70 documented UI, API & Hybrid test cases
│   └── Bug_Report.xlsx         # 6 documented bugs & UI/API improvement observations
├── pages/
│   ├── base_page.py            # Shared navigation, waits & logout helpers
│   ├── login_page.py           # Login locators & authentication actions
│   ├── admin_page.py           # Admin dashboard & user/course management POM
│   ├── instructor_page.py      # Instructor dashboard & course creation POM
│   └── student_page.py         # Student catalog, enrollment & profile POM
├── reports/
│   ├── test_report.html        # Self-contained pytest-html report
│   ├── screenshots/            # Automatic full-page screenshots on failure
│   └── traces/                 # Playwright traces & failure videos
├── tests/
│   ├── ui/
│   │   ├── test_auth.py        # 10 E2E Authentication & RBAC tests
│   │   ├── test_admin.py       # 10 E2E Admin module tests
│   │   ├── test_instructor.py  # 10 E2E Instructor module tests
│   │   └── test_student.py     # 10 E2E Student module tests
│   └── api/
│       ├── test_auth_api.py    # 12 Auth, Token & RBAC negative API tests
│       ├── test_courses_api.py # 15 Courses/Users CRUD, schema & edge-case API tests
│       └── test_ui_api_hybrid.py # 3 Hybrid API-to-UI end-to-end tests
├── utils/
│   ├── api_client.py           # Reusable Playwright APIRequestContext wrapper
│   └── data_generator.py       # Unique dynamic test data generators
├── conftest.py                 # Storage-state role fixtures, API token fixtures & failure hooks
├── pytest.ini                  # Markers (smoke, regression, ui, api, hybrid) & HTML report config
├── requirements.txt            # Python dependencies
├── .env                        # Pre-configured environment variables
├── .env.example                # Environment template
└── README.md
```

## 3. Setup Instructions
1. **Extract the ZIP** and open a terminal inside `lms-playwright-tests/`.
2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```
3. **Install dependencies and Playwright browsers**:
   ```bash
   pip install -r requirements.txt
   playwright install
   ```
4. **Configure environment variables**:
   * `.env` is pre-configured with the target URLs and test accounts (copy `.env.example` to `.env` if setting up fresh).

## 4. Running the Tests
* **Run the entire suite (40 UI + 30 API = 70 tests) and generate HTML report**:
  ```bash
  pytest --html=reports/test_report.html --self-contained-html
  ```
* **Run only UI tests (40 tests)**:
  ```bash
  pytest tests/ui --html=reports/ui_report.html --self-contained-html
  ```
* **Run only API & Hybrid tests (30 tests)**:
  ```bash
  pytest tests/api --html=reports/api_report.html --self-contained-html
  ```
* **Run Smoke tests in headed mode on Chromium**:
  ```bash
  pytest -m smoke --headed --browser chromium
  ```
* **Run cross-browser tests on Firefox**:
  ```bash
  pytest tests/ui --browser firefox --html=reports/firefox_report.html --self-contained-html
  ```
* **Enable Playwright Trace & Video on failure**:
  ```bash
  pytest --tracing=retain-on-failure --video=retain-on-failure --screenshot=only-on-failure
  ```

## 5. Viewing Reports & Deliverables
* **HTML Test Report**: Open `reports/test_report.html` in any web browser.
* **Test Case Sheet (70 Cases)**: Open `deliverables/Test_Case_Sheet.xlsx`.
* **Bug & Observation Report (6 Items)**: Open `deliverables/Bug_Report.xlsx`.
## Suite Execution Recording
- Demo Video (Google Drive): [Watch 3-5 Min Test Suite Recording](https://drive.google.com/file/d/1fhEkksrNeEf1004cWGwocrCPUuEj918S/view?usp=drive_link)
