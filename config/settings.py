import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    BASE_URL = os.getenv("BASE_URL", "https://lms-fullstack-platform.netlify.app").rstrip("/")
    API_BASE_URL = os.getenv("API_BASE_URL", "https://lms-backend-api-z581.onrender.com").rstrip("/")

    ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "admin@lms.com")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "Admin@123")

    INSTRUCTOR_EMAIL = os.getenv("INSTRUCTOR_EMAIL", "dr.patel@lms.com")
    INSTRUCTOR_PASSWORD = os.getenv("INSTRUCTOR_PASSWORD", "Instructor@123")

    STUDENT_EMAIL = os.getenv("STUDENT_EMAIL", "student1@lms.com")
    STUDENT_PASSWORD = os.getenv("STUDENT_PASSWORD", "Student@123")

    DEFAULT_TIMEOUT = int(os.getenv("DEFAULT_TIMEOUT", "30000"))
    API_TIMEOUT = int(os.getenv("API_TIMEOUT", "45000"))

settings = Settings()
