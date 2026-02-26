import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webelement import WebElement


class BasePage:

    def __init__(self, driver, url: str, timeout: int = 15):
        self.driver = driver
        self.url = url
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    @allure.step("Открыть страницу")
    def open(self) -> "BasePage":
        self.driver.get(self.url)
        return self

    @allure.step("Дождаться видимости элемента")
    def wait_visible(self, locator: tuple, timeout: int | None = None) -> WebElement:
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Дождаться кликабельности элемента")
    def wait_clickable(self, locator: tuple, timeout: int | None = None) -> WebElement:
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))

    @allure.step("Клик по элементу")
    def click(self, locator: tuple) -> None:
        el = self.wait_clickable(locator)
        el.click()
