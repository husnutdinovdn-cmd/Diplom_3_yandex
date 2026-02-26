import allure

from pages.base_page import BasePage
from locators.login_locators import LoginLocators


class LoginPage(BasePage):

    def __init__(self, driver, base_url: str, timeout: int = 15):
        login_url = f"{base_url.rstrip('/')}/login"
        super().__init__(driver, login_url, timeout)

    @allure.step("Открыть страницу входа")
    def open_login(self) -> "LoginPage":
        self.driver.get(self.url)
        return self

    @allure.step("Ввести email")
    def enter_email(self, email: str) -> None:
        el = self.wait_clickable(LoginLocators.EMAIL_INPUT)
        el.clear()
        el.send_keys(email)

    @allure.step("Ввести пароль")
    def enter_password(self, password: str) -> None:
        el = self.wait_clickable(LoginLocators.PASSWORD_INPUT)
        el.clear()
        el.send_keys(password)

    @allure.step("Нажать «Войти»")
    def click_login(self) -> None:
        self.click(LoginLocators.LOGIN_BUTTON)

    @allure.step("Выполнить вход")
    def login(self, email: str, password: str) -> None:
        self.open_login()
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()
