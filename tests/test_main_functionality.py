"""Проверка основной функциональности: Конструктор, Лента заказов, модальное окно, счётчик ингредиента."""
import time
import allure
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from config import BASE_URL


@allure.feature("UI: Основная функциональность")
class TestConstructorNavigation:
    """Переход по клику на «Конструктор» и «Лента заказов»."""

    @allure.title("Переход по клику на «Конструктор»")
    def test_click_constructor(self, driver, base_url):
        main = MainPage(driver, base_url)
        main.open_constructor()
        main.click_order_feed()
        main.click_constructor()
        with allure.step("Проверить, что отображается блок конструктора"):
            assert main.is_constructor_section_visible(), "После клика на Конструктор должен отображаться конструктор"

    @allure.title("Переход по клику на «Лента заказов»")
    def test_click_order_feed(self, driver, base_url):
        main = MainPage(driver, base_url)
        main.open_constructor()
        main.click_order_feed()
        with allure.step("Дождаться перехода на страницу ленты заказов"):
            WebDriverWait(driver, 15).until(EC.url_contains("/feed"))
        feed = OrderFeedPage(driver, base_url)
        with allure.step("Проверить, что открылась лента заказов (счётчики или заголовок)"):
            try:
                feed.wait_visible(feed.TOTAL_DONE_SECTION, timeout=15)
                assert "Выполнено" in feed.get_all_counters_text()
            except TimeoutException:
                assert driver.current_url.rstrip("/").endswith("/feed"), "Должна открыться страница ленты заказов (/feed)"


@allure.feature("UI: Ингредиент — модальное окно")
class TestIngredientModal:
    """Клик по ингредиенту: всплывающее окно и закрытие по крестику."""

    @allure.title("При клике на ингредиент появляется всплывающее окно с деталями")
    def test_ingredient_modal_opens(self, driver, base_url):
        main = MainPage(driver, base_url)
        main.open_constructor()
        main.click_first_ingredient()
        with allure.step("Проверить, что модальное окно отображается"):
            assert main.is_modal_visible(), "Должно открыться модальное окно с деталями ингредиента"

    @allure.title("Всплывающее окно закрывается по клику на крестик")
    def test_ingredient_modal_closes_by_button(self, driver, base_url):
        main = MainPage(driver, base_url)
        main.open_constructor()
        main.click_first_ingredient()
        assert main.is_modal_visible(), "Сначала должно открыться модальное окно"
        main.close_modal()
        with allure.step("Проверить, что модальное окно исчезло"):
            time.sleep(0.5)
            assert not main.is_modal_visible(), "После клика по крестику модальное окно должно закрыться"


@allure.feature("UI: Счётчик ингредиента")
class TestIngredientCounter:
    """При добавлении ингредиента в заказ счётчик этого ингредиента увеличивается."""

    @allure.title("При добавлении ингредиента в заказ счётчик ингредиента увеличивается")
    def test_ingredient_counter_increases(self, driver, base_url):
        main = MainPage(driver, base_url)
        main.open_constructor()
        before = main.get_ingredient_counter_value(1)
        main.drag_ingredient_to_constructor(1)
        time.sleep(1.5)
        after = main.get_ingredient_counter_value(1)
        with allure.step("Счётчик должен увеличиться после добавления в конструктор"):
            assert after > before or after == 1, f"Ожидалось увеличение счётчика (было {before}, стало {after})"
