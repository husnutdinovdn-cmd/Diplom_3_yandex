import os
import time
import pytest
import requests
from selenium import webdriver

from config import BASE_URL, DEFAULT_WAIT

API_BASE = f"{BASE_URL.rstrip('/')}/api"

HEADLESS = os.environ.get("HEADLESS", "").strip().lower() in ("1", "true", "yes")


def _chrome_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    if HEADLESS:
        options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(DEFAULT_WAIT)
    if not HEADLESS:
        driver.maximize_window()
    return driver


def _firefox_driver():
    options = webdriver.FirefoxOptions()
    options.add_argument("--width=1920")
    options.add_argument("--height=1080")
    if HEADLESS:
        options.add_argument("--headless")
    driver = webdriver.Firefox(options=options)
    driver.implicitly_wait(DEFAULT_WAIT)
    if not HEADLESS:
        driver.maximize_window()
    return driver


@pytest.fixture(params=["chrome", "firefox"], ids=["Chrome", "Firefox"])
def driver(request):
    browser = request.param
    if browser == "chrome":
        d = _chrome_driver()
    else:
        d = _firefox_driver()
    yield d
    d.quit()


@pytest.fixture
def base_url():
    return BASE_URL


@pytest.fixture
def registered_user():
    ts = int(time.time() * 1000)
    email = f"ui_{ts}@test.example.com"
    password = "Pass123"
    name = f"User_{ts}"
    resp = requests.post(f"{API_BASE}/auth/register", json={"email": email, "password": password, "name": name})
    resp.raise_for_status()
    yield {"email": email, "password": password, "name": name}
