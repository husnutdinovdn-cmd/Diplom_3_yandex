import re
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):

    def __init__(self, driver, base_url: str, timeout: int = 15):
        super().__init__(driver, base_url.rstrip("/"), timeout)

    @allure.step("Открыть страницу конструктора")
    def open_constructor(self) -> "MainPage":
        self.driver.get(self.url)
        return self

    @allure.step("Клик по «Конструктор»")
    def click_constructor(self) -> None:
        self.click(MainPageLocators.LINK_CONSTRUCTOR)

    @allure.step("Клик по «Лента заказов»")
    def click_order_feed(self) -> None:
        self.click(MainPageLocators.LINK_ORDER_FEED)

    @allure.step("Получить элемент первого ингредиента")
    def get_first_ingredient_element(self) -> WebElement:
        return self.wait_clickable(MainPageLocators.FIRST_INGREDIENT)

    @allure.step("Клик по первому ингредиенту")
    def click_first_ingredient(self) -> None:
        self.click(MainPageLocators.FIRST_INGREDIENT)

    @allure.step("Проверить видимость модального окна")
    def is_modal_visible(self) -> bool:
        self.wait_visible(MainPageLocators.MODAL, timeout=5)
        return True

    @allure.step("Закрыть модальное окно по крестику")
    def close_modal(self) -> None:
        self.click(MainPageLocators.MODAL_CLOSE)

    @allure.step("Получить значение счётчика ингредиента")
    def get_ingredient_counter_value(self, card_index: int = 1) -> int:
        locator = (By.XPATH, MainPageLocators.INGREDIENT_CARD_BY_INDEX.format(card_index))
        card = self.wait_visible(locator, timeout=5)
        counter_el = card.find_element(*MainPageLocators.INGREDIENT_COUNTER)
        text = counter_el.text.strip()
        return int(text) if text.isdigit() else 0

    @allure.step("Перетащить ингредиент в конструктор")
    def drag_ingredient_to_constructor(self, ingredient_index: int = 1) -> None:
        card_locator = (By.XPATH, MainPageLocators.INGREDIENT_CARD_BY_INDEX.format(ingredient_index))
        card = self.wait_visible(card_locator)
        drop = self.wait_visible(MainPageLocators.DROP_ZONE, timeout=5)
        actions = ActionChains(self.driver)
        actions.drag_and_drop(card, drop).perform()

    @allure.step("Проверить видимость блока конструктора")
    def is_constructor_section_visible(self) -> bool:
        self.wait_visible(MainPageLocators.CONSTRUCTOR_SECTION, timeout=5)
        return True

    @allure.step("Проверить видимость ссылки «Лента заказов»")
    def is_order_feed_link_visible(self) -> bool:
        self.wait_visible(MainPageLocators.LINK_ORDER_FEED, timeout=5)
        return True

    @allure.step("Нажать «Оформить заказ»")
    def click_place_order(self) -> None:
        self.click(MainPageLocators.PLACE_ORDER_BUTTON)

    @allure.step("Дождаться появления номера заказа в модальном окне")
    def get_order_number_from_modal(self) -> str:
        WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(MainPageLocators.MODAL)
        )
        el = self.wait_visible(MainPageLocators.ORDER_NUMBER_IN_MODAL, timeout=10)
        text = el.text.strip()
        numbers = re.findall(r"\d+", text)
        return numbers[0] if numbers else text

    @allure.step("Дождаться исчезновения модального окна")
    def wait_modal_invisible(self) -> None:
        WebDriverWait(self.driver, 10).until(
            EC.invisibility_of_element_located(MainPageLocators.MODAL)
        )
