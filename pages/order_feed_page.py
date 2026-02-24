import re
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators


class OrderFeedPage(BasePage):
    """
    Страница «Лента заказов»: счётчики и список заказов в работе.
    Все элементы описаны в OrderFeedLocators.
    """

    TOTAL_DONE_SECTION = OrderFeedLocators.TOTAL_DONE_SECTION

    def __init__(self, driver, base_url: str, timeout: int = 15):
        feed_url = f"{base_url.rstrip('/')}/feed"
        super().__init__(driver, feed_url, timeout)

    def open_feed(self) -> "OrderFeedPage":
        self.driver.get(self.url)
        return self

    def _get_counter_numbers(self) -> tuple[int, int]:
        text = self.get_all_counters_text()
        numbers = re.findall(r"\d+", text)
        if len(numbers) >= 2:
            return int(numbers[0]), int(numbers[1])
        if len(numbers) == 1:
            return int(numbers[0]), 0
        return 0, 0

    def get_total_done_number(self) -> int:
        try:
            self.wait_visible(OrderFeedLocators.TOTAL_DONE_SECTION, timeout=10)
            total, _ = self._get_counter_numbers()
            if total > 0:
                return total
            for el in self.driver.find_elements(*OrderFeedLocators.COUNTERS_DIGITS):
                t = el.text.strip()
                if t.isdigit():
                    return int(t)
            parent = self.driver.find_element(*OrderFeedLocators.TOTAL_DONE_SECTION)
            for node in parent.find_elements(By.XPATH, "./..//*"):
                if node.text.strip().isdigit():
                    return int(node.text.strip())
        except Exception:
            pass
        return 0

    def get_done_today_number(self) -> int:
        try:
            self.wait_visible(OrderFeedLocators.DONE_TODAY_SECTION, timeout=10)
            _, today = self._get_counter_numbers()
            if today > 0:
                return today
            parent = self.driver.find_element(*OrderFeedLocators.DONE_TODAY_SECTION)
            for node in parent.find_elements(By.XPATH, "./..//*"):
                if node.text.strip().isdigit():
                    return int(node.text.strip())
        except Exception:
            pass
        return 0

    def get_all_counters_text(self) -> str:
        try:
            self.wait_visible(OrderFeedLocators.TOTAL_DONE_SECTION, timeout=10)
            first = self.driver.find_element(*OrderFeedLocators.TOTAL_DONE_SECTION)
            container = first.find_element(
                By.XPATH,
                "./ancestor::section | ./ancestor::div[contains(@class,'Feed') or contains(@class,'feed')][1] | ./../..",
            )
            return container.text
        except Exception:
            return ""

    def is_order_number_in_progress(self, order_number: str) -> bool:
        try:
            self.wait_visible(OrderFeedLocators.IN_PROGRESS_SECTION, timeout=10)
            in_progress_block = self.driver.find_element(*OrderFeedLocators.IN_PROGRESS_SECTION)
            container = in_progress_block.find_element(By.XPATH, "./..")
            return order_number in container.text
        except Exception:
            return False
