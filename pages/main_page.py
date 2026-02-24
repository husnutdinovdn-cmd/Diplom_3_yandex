from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.remote.webelement import WebElement

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    """
    Страница «Конструктор»: навигация, ингредиенты, модальное окно, счётчики.
    Все элементы описаны в MainPageLocators.
    """

    def __init__(self, driver, base_url: str, timeout: int = 15):
        super().__init__(driver, base_url.rstrip("/"), timeout)

    def open_constructor(self) -> "MainPage":
        self.driver.get(self.url)
        return self

    def click_constructor(self) -> None:
        self.click(MainPageLocators.LINK_CONSTRUCTOR)

    def click_order_feed(self) -> None:
        self.click(MainPageLocators.LINK_ORDER_FEED)

    def get_first_ingredient_element(self) -> WebElement:
        return self.wait_clickable(MainPageLocators.FIRST_INGREDIENT)

    def click_first_ingredient(self) -> None:
        self.click(MainPageLocators.FIRST_INGREDIENT)

    def is_modal_visible(self) -> bool:
        try:
            self.wait_visible(MainPageLocators.MODAL, timeout=5)
            return True
        except Exception:
            return False

    def close_modal(self) -> None:
        self.click(MainPageLocators.MODAL_CLOSE)

    def get_ingredient_counter_value(self, card_index: int = 1) -> int:
        locator = (By.XPATH, MainPageLocators.INGREDIENT_CARD_BY_INDEX.format(card_index))
        try:
            card = self.wait_visible(locator, timeout=5)
        except Exception:
            return 0
        try:
            counter_el = card.find_element(*MainPageLocators.INGREDIENT_COUNTER)
            text = counter_el.text.strip()
            return int(text) if text.isdigit() else 0
        except Exception:
            return 0

    def drag_ingredient_to_constructor(self, ingredient_index: int = 1) -> None:
        card_locator = (By.XPATH, MainPageLocators.INGREDIENT_CARD_BY_INDEX.format(ingredient_index))
        card = self.wait_visible(card_locator)
        try:
            drop = self.driver.find_element(*MainPageLocators.DROP_ZONE)
        except Exception:
            drop = self.driver.find_element(*MainPageLocators.BURGER_CONSTRUCTOR_ZONE)
        actions = ActionChains(self.driver)
        actions.drag_and_drop(card, drop).perform()

    def is_constructor_section_visible(self) -> bool:
        try:
            self.wait_visible(MainPageLocators.CONSTRUCTOR_SECTION, timeout=5)
            return True
        except Exception:
            return False

    def is_order_feed_link_visible(self) -> bool:
        try:
            self.wait_visible(MainPageLocators.LINK_ORDER_FEED, timeout=5)
            return True
        except Exception:
            return False
