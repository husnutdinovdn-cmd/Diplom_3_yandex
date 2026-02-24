"""Фикстуры pytest: драйвер для Chrome и Firefox, Allure."""
import os
import pytest
from selenium import webdriver

from config import BASE_URL, DEFAULT_WAIT

# В средах без дисплея (CI, песочница) задайте HEADLESS=1
HEADLESS = os.environ.get("HEADLESS", "").strip().lower() in ("1", "true", "yes")


def _chrome_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    if HEADLESS:
        options.add_argument("--headless=new")
    # Selenium 4.6+ подставляет драйвер сам (Selenium Manager)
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
    """Драйвер Selenium: по одному прогону для Chrome и для Firefox."""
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
