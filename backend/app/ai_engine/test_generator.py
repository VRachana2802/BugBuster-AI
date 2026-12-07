import re

from app.ai_engine.llm import complete, strip_code_fence
from app.core.config import settings

UI_SYSTEM = (
    "You are a senior QA automation engineer. Output ONLY a runnable Pytest + Selenium "
    "(Python) test file. Use webdriver.Remote with the URL from the SELENIUM_GRID_URL env var, "
    "explicit waits (WebDriverWait), robust locators (id/data-testid/css), and clear asserts. "
    "No prose, no markdown."
)
API_SYSTEM = (
    "You are a senior QA engineer. Output ONLY a runnable Pytest file using the `requests` "
    "library that validates the described REST API behaviour. No prose, no markdown."
)


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")[:40] or "generated"


def _ui_template(requirement: str, url: str) -> str:
    return f'''import os

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "{url or "https://example.com"}"
GRID_URL = os.getenv("SELENIUM_GRID_URL", "{settings.SELENIUM_GRID_URL}")


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    drv = webdriver.Remote(command_executor=GRID_URL, options=options)
    yield drv
    drv.quit()


def test_{_slug(requirement)}(driver):
    """Requirement: {requirement.strip().replace(chr(34), chr(39))}"""
    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    assert driver.title, "page should have a title"
    # TODO: refine with application-specific steps for the requirement above
'''


def _api_template(requirement: str, url: str) -> str:
    return f'''import requests

BASE_URL = "{url or "https://httpbin.org"}"


def test_{_slug(requirement)}():
    """Requirement: {requirement.strip().replace(chr(34), chr(39))}"""
    resp = requests.get(BASE_URL, timeout=10)
    assert resp.status_code < 500
'''


def generate_test_script(requirement: str, target_url: str = "", kind: str = "ui") -> str:
    system = UI_SYSTEM if kind == "ui" else API_SYSTEM
    prompt = f"Requirement: {requirement}\nTarget URL: {target_url or 'n/a'}"
    out = complete(system, prompt)
    if out:
        return strip_code_fence(out)
    return _ui_template(requirement, target_url) if kind == "ui" else _api_template(requirement, target_url)
