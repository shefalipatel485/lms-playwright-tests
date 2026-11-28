from playwright.sync_api import APIRequestContext

class LMSApiClient:
    def __init__(self, request: APIRequestContext, token: str = None):
        self.request = request
        self.token = token

    def _headers(self, extra: dict = None) -> dict:
        headers = {"Content-Type": "application/json", "Accept": "application/json"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        if extra:
            headers.update(extra)
        return headers

    def login(self, email: str, password: str):
        return self.request.post(
            "/api/auth/login",
            data={"email": email, "password": password},
            headers={"Content-Type": "application/json"}
        )

    def get_courses(self, params: dict = None):
        return self.request.get("/api/courses", params=params, headers=self._headers())

    def get_course_by_id(self, course_id: str):
        return self.request.get(f"/api/courses/{course_id}", headers=self._headers())

    def create_course(self, payload: dict):
        return self.request.post("/api/courses", data=payload, headers=self._headers())

    def update_course(self, course_id: str, payload: dict):
        return self.request.put(f"/api/courses/{course_id}", data=payload, headers=self._headers())

    def delete_course(self, course_id: str):
        return self.request.delete(f"/api/courses/{course_id}", headers=self._headers())

    def get_users(self, params: dict = None):
        return self.request.get("/api/users", params=params, headers=self._headers())

    def get_profile(self):
        return self.request.get("/api/auth/me", headers=self._headers())

    def enroll_course(self, course_id: str):
        return self.request.post("/api/enrollments", data={"courseId": course_id}, headers=self._headers())

    def get_my_enrollments(self):
        return self.request.get("/api/enrollments/my", headers=self._headers())
