"""Базовый класс страницы (Page Object)."""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webelement import WebElement


class BasePage:
    """Базовые методы для всех страниц."""

    def __init__(self, driver, url: str, timeout: int = 15):
        self.driver = driver
        self.url = url
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    def open(self) -> "BasePage":
        """Открыть страницу."""
        self.driver.get(self.url)
        return self

    def wait_visible(self, locator: tuple, timeout: int | None = None) -> WebElement:
        """Дождаться видимости элемента."""
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator: tuple, timeout: int | None = None) -> WebElement:
        """Дождаться кликабельности элемента."""
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))

    def click(self, locator: tuple) -> None:
        """Клик по элементу после ожидания кликабельности."""
        el = self.wait_clickable(locator)
        el.click()
