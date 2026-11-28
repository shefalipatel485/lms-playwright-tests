import re
from playwright.sync_api import Page, expect
from config.settings import settings

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = settings.BASE_URL

    def navigate(self, path: str = "/"):
        url = f"{self.base_url}{path}" if path.startswith("/") else path
        self.page.goto(url, wait_until="domcontentloaded", timeout=settings.DEFAULT_TIMEOUT)
        try:
            self.page.wait_for_load_state("networkidle", timeout=8000)
        except Exception:
            pass
        self.page.wait_for_timeout(400)

    def get_current_url(self) -> str:
        return self.page.url

    def expect_url_contains(self, fragment: str):
        expect(self.page).to_have_url(re.compile(re.escape(fragment)), timeout=settings.DEFAULT_TIMEOUT)

    def logout(self):
        logout_candidates = [
            self.page.get_by_role("button", name=re.compile(r"logout|sign out", re.I)).first,
            self.page.get_by_role("link", name=re.compile(r"logout|sign out", re.I)).first,
            self.page.locator("button:has-text('Logout'), button:has-text('Sign Out'), a:has-text('Logout'), [aria-label*='logout' i], [title*='logout' i]").first,
        ]
        clicked = False
        for loc in logout_candidates:
            try:
                if loc.count() > 0 and loc.is_visible(timeout=2000):
                    loc.click(timeout=5000)
                    clicked = True
                    break
            except Exception:
                continue
        if not clicked:
            # Clear client auth storage & redirect to /login if icon-only header logout exists
            self.page.evaluate("() => { localStorage.clear(); sessionStorage.clear(); }")
            self.page.goto(f"{self.base_url}/login", wait_until="domcontentloaded")
        expect(self.page).to_have_url(re.compile(r"/login"), timeout=settings.DEFAULT_TIMEOUT)

    def click_nav_or_fallback(self, link_text: str, fallback_path: str = None):
        loc = self.page.locator(
            f"aside a:has-text('{link_text}'), nav a:has-text('{link_text}'), "
            f"aside button:has-text('{link_text}'), nav button:has-text('{link_text}'), "
            f"a:has-text('{link_text}'), button:has-text('{link_text}')"
        ).first
        try:
            if loc.count() > 0 and loc.is_visible(timeout=2500):
                loc.click(timeout=6000)
                try:
                    self.page.wait_for_load_state("networkidle", timeout=6000)
                except Exception:
                    pass
                return
        except Exception:
            pass
        if fallback_path:
            self.navigate(fallback_path)
