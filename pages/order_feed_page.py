import re
import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators


class OrderFeedPage(BasePage):

    TOTAL_DONE_SECTION = OrderFeedLocators.TOTAL_DONE_SECTION

    def __init__(self, driver, base_url: str, timeout: int = 15):
        feed_url = f"{base_url.rstrip('/')}/feed"
        super().__init__(driver, feed_url, timeout)

    @allure.step("Открыть страницу ленты заказов")
    def open_feed(self) -> "OrderFeedPage":
        self.driver.get(self.url)
        return self

    def _get_counter_numbers(self) -> tuple[int, int]:
        text = self.get_all_counters_text()
        numbers = re.findall(r"\d+", text)
        padded = (numbers + ["0", "0"])[:2]
        return int(padded[0]), int(padded[1])

    @allure.step("Получить число «Выполнено за всё время»")
    def get_total_done_number(self) -> int:
        self.wait_visible(OrderFeedLocators.TOTAL_DONE_SECTION, timeout=10)
        total, _ = self._get_counter_numbers()
        return total

    @allure.step("Получить число «Выполнено за сегодня»")
    def get_done_today_number(self) -> int:
        self.wait_visible(OrderFeedLocators.DONE_TODAY_SECTION, timeout=10)
        _, today = self._get_counter_numbers()
        return today

    @allure.step("Получить текст блока счётчиков")
    def get_all_counters_text(self) -> str:
        self.wait_visible(OrderFeedLocators.TOTAL_DONE_SECTION, timeout=10)
        first = self.driver.find_element(*OrderFeedLocators.TOTAL_DONE_SECTION)
        container = first.find_element(
            By.XPATH,
            "./ancestor::section | ./ancestor::div[contains(@class,'Feed') or contains(@class,'feed')][1] | ./../..",
        )
        return container.text

    @allure.step("Проверить наличие номера заказа в блоке «В работе»")
    def is_order_number_in_progress(self, order_number: str) -> bool:
        self.wait_visible(OrderFeedLocators.IN_PROGRESS_SECTION, timeout=10)
        in_progress_block = self.driver.find_element(*OrderFeedLocators.IN_PROGRESS_SECTION)
        container = in_progress_block.find_element(By.XPATH, "./..")
        return order_number in container.text
