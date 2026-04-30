import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


def pytest_addoption(parser):
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Always show Chrome (overrides CI / SELENIUM_HEADLESS). Use this to watch tests run.",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run Chrome without a window (same as CI).",
    )


def _env_flag(name: str) -> bool:
    v = (os.environ.get(name) or "").strip().lower()
    return v in ("1", "true", "yes", "on")


def _chrome_driver(request):
    options = Options()
    force_headed = request.config.getoption("--headed")
    force_headless = request.config.getoption("--headless")
    if force_headed and force_headless:
        pytest.fail("Use only one of --headed or --headless.")

    env_headless = _env_flag("CI") or _env_flag("SELENIUM_HEADLESS")
    headless = force_headless or (env_headless and not force_headed)

    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
    else:
        options.add_argument("--start-maximized")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.set_page_load_timeout(90)
    return driver


@pytest.fixture(scope="session")
def browser(request):
    driver = _chrome_driver(request)
    yield driver
    driver.quit()


@pytest.fixture
def isolated_browser(request):
    """One clean Chrome instance for this test only.

    Long E2E flows use this so a shared session browser (cookies, modals, slow
    tabs) from earlier tests cannot cause timeouts on the last test.
    """
    driver = _chrome_driver(request)
    yield driver
    driver.quit()
