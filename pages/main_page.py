"""Главная страница — Конструктор бургера (Page Object)."""
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.remote.webelement import WebElement

from pages.base_page import BasePage


class MainPage(BasePage):
    """
    Страница «Конструктор»: навигация, ингредиенты, модальное окно, счётчики.

    Элементы:
    - link_constructor: ссылка «Конструктор» в шапке
    - link_order_feed: ссылка «Лента заказов»
    - first_ingredient: первый кликабельный ингредиент (карточка)
    - ingredient_counter: счётчик на карточке ингредиента (увеличивается при добавлении в заказ)
    - modal: всплывающее окно с деталями ингредиента
    - modal_close: кнопка закрытия (крестик) модального окна
    - drop_zone_top: зона «Перетяните булочку сюда (верх)» для drag-and-drop
    """

    # Навигация в шапке (несколько вариантов под разную вёрстку)
    LINK_CONSTRUCTOR = (By.XPATH, "//a[.//p[text()='Конструктор']] | //p[text()='Конструктор']/ancestor::a | //a[contains(@href,'/') and contains(.,'Конструктор')]")
    LINK_ORDER_FEED = (By.XPATH, "//a[.//p[text()='Лента заказов']] | //p[text()='Лента заказов']/ancestor::a | //a[contains(@href,'/feed') or (contains(.,'Лента заказов'))]")

    # Ингредиенты: карточка — ссылка на /ingredient/
    FIRST_INGREDIENT = (By.XPATH, "//a[contains(@href,'/ingredient/')][1]")
    INGREDIENT_CARD_BY_INDEX = "//a[contains(@href,'/ingredient/')][{}]"
    # Счётчик на карточке ингредиента (цифра в кружке)
    INGREDIENT_COUNTER = (By.XPATH, ".//div[contains(@class,'counter')] | .//span[contains(@class,'counter')] | .//p[contains(@class,'counter')]")

    # Модальное окно деталей ингредиента
    MODAL = (By.XPATH, "//div[contains(@class,'Modal') and contains(@class,'modal')] | //div[@role='dialog'] | //div[contains(@class,'Modal_modal')]")
    MODAL_CLOSE = (By.XPATH, "//div[contains(@class,'Modal')]//button[contains(@class,'close') or contains(@class,'closeButton')] | //div[@role='dialog']//button | //*[contains(@class,'Modal')]//*[@type='button']")

    # Зона сбора бургера (для перетаскивания)
    DROP_ZONE = (By.XPATH, "//div[contains(text(),'Перетяните') or contains(text(),'булочку')] | //div[contains(@class,'BurgerConstructor')]//div[contains(@class,'constructor')]")

    def __init__(self, driver, base_url: str, timeout: int = 15):
        super().__init__(driver, base_url.rstrip("/"), timeout)

    def open_constructor(self) -> "MainPage":
        """Открыть главную (Конструктор)."""
        self.driver.get(self.url)
        return self

    def click_constructor(self) -> None:
        """Клик по «Конструктор»."""
        self.click(self.LINK_CONSTRUCTOR)

    def click_order_feed(self) -> None:
        """Клик по «Лента заказов»."""
        self.click(self.LINK_ORDER_FEED)

    def get_first_ingredient_element(self) -> WebElement:
        """Вернуть элемент первой карточки ингредиента."""
        return self.wait_clickable(self.FIRST_INGREDIENT)

    def click_first_ingredient(self) -> None:
        """Клик по первому ингредиенту (открывает модальное окно)."""
        self.click(self.FIRST_INGREDIENT)

    def is_modal_visible(self) -> bool:
        """Проверить, что модальное окно с деталями отображается."""
        try:
            self.wait_visible(self.MODAL, timeout=5)
            return True
        except Exception:
            return False

    def close_modal(self) -> None:
        """Закрыть модальное окно по крестику."""
        self.click(self.MODAL_CLOSE)

    def get_ingredient_counter_value(self, card_index: int = 1) -> int:
        """
        Получить значение счётчика на карточке ингредиента (по порядковому номеру).
        Если счётчик не виден или пустой — считаем 0.
        """
        locator = (By.XPATH, self.INGREDIENT_CARD_BY_INDEX.format(card_index))
        try:
            card = self.wait_visible(locator, timeout=5)
        except Exception:
            return 0
        try:
            counter_el = card.find_element(*self.INGREDIENT_COUNTER)
            text = counter_el.text.strip()
            return int(text) if text.isdigit() else 0
        except Exception:
            return 0

    def drag_ingredient_to_constructor(self, ingredient_index: int = 1) -> None:
        """Перетащить ингредиент (по индексу) в зону конструктора."""
        card_locator = (By.XPATH, self.INGREDIENT_CARD_BY_INDEX.format(ingredient_index))
        card = self.wait_visible(card_locator)
        try:
            drop = self.driver.find_element(*self.DROP_ZONE)
        except Exception:
            drop = self.driver.find_element(By.XPATH, "//div[contains(@class,'BurgerConstructor')] | //section[contains(@class,'constructor')]")
        actions = ActionChains(self.driver)
        actions.drag_and_drop(card, drop).perform()

    def is_constructor_section_visible(self) -> bool:
        """Проверить, что виден блок конструктора (например, «Соберите бургер» или зона сбора)."""
        try:
            self.wait_visible(
                (By.XPATH, "//h1[contains(text(),'Соберите бургер')] | //*[contains(text(),'Перетяните')]"),
                timeout=5
            )
            return True
        except Exception:
            return False

    def is_order_feed_link_visible(self) -> bool:
        """Проверить, что ссылка «Лента заказов» видна."""
        try:
            self.wait_visible(self.LINK_ORDER_FEED, timeout=5)
            return True
        except Exception:
            return False
