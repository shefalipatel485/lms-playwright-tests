import random
import string

def unique_suffix(length=6) -> str:
    return "".join(random.choices(string.ascii_lowercase + string.digits, k=length))

def generate_course_payload(title_prefix="Automated QA Course") -> dict:
    suffix = unique_suffix()
    code_suffix = "".join(random.choices(string.ascii_uppercase + string.digits, k=5))
    return {
        "code": f"QA-{code_suffix}",
        "title": f"{title_prefix} {suffix}",
        "description": f"End-to-end automated course covering Playwright, Python, and API verification ({suffix}).",
        "category": "Software Testing",
        "price": 1499,
        "level": "Intermediate",
        "duration": "6 Weeks"
    }

def generate_user_payload(role="student") -> dict:
    suffix = unique_suffix()
    return {
        "name": f"Test User {suffix}",
        "email": f"qa.{role}.{suffix}@lms.com",
        "password": "TestUser@123",
        "role": role
    }
