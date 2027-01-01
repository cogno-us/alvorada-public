"""Redraw the pictures in STYLEGUIDE.md from specimens.html. Needs Playwright for Python with Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright

here = Path(__file__).resolve().parent
with sync_playwright() as p:
    page = p.chromium.launch().new_page(viewport={"width": 1240, "height": 900}, device_scale_factor=2)
    page.goto((here / "specimens.html").as_uri())
    page.evaluate("document.fonts.ready")
    for shot in page.locator(".shot").all():
        shot.screenshot(path=here / (shot.get_attribute("id") + ".png"))
