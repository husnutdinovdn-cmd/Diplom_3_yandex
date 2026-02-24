"""Страница «Лента заказов» (Page Object)."""
import re
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class OrderFeedPage(BasePage):
    """
    Страница «Лента заказов»: счётчики и список заказов в работе.

    Элементы:
    - total_done: блок «Выполнено за всё время» (число)
    - done_today: блок «Выполнено за сегодня» (число)
    - orders_in_progress: блок «В работе» и список номеров заказов
    """

    # Счётчики: обычно в заголовках или рядом с ними
    TOTAL_DONE_SECTION = (By.XPATH, "//*[contains(text(),'Выполнено за всё время')]")
    DONE_TODAY_SECTION = (By.XPATH, "//*[contains(text(),'Выполнено за сегодня')]")
    # Числа рядом с этими подписями (могут быть в следующем sibling или в том же блоке)
    TOTAL_DONE_NUMBER = (By.XPATH, "//*[contains(text(),'Выполнено за всё время')]/following-sibling::* | //*[contains(text(),'Выполнено за всё время')]/parent::*//*[contains(@class,'digits') or contains(@class,'number')]")
    DONE_TODAY_NUMBER = (By.XPATH, "//*[contains(text(),'Выполнено за сегодня')]/following-sibling::* | //*[contains(text(),'Выполнено за сегодня')]/parent::*//*[contains(@class,'digits') or contains(@class,'number')]")

    # Блок «В работе» и номера заказов в нём
    IN_PROGRESS_SECTION = (By.XPATH, "//*[contains(text(),'В работе')]")
    ORDER_IDS_IN_PROGRESS = (By.XPATH, "//*[contains(text(),'В работе')]/following::*[contains(@class,'order') or contains(@class,'number')] | //ul[contains(@class,'list')]//li | //*[contains(@class,'OrderFeed')]//*[contains(@class,'order')]")

    def __init__(self, driver, base_url: str, timeout: int = 15):
        feed_url = f"{base_url.rstrip('/')}/feed"
        super().__init__(driver, feed_url, timeout)

    def open_feed(self) -> "OrderFeedPage":
        """Открыть страницу ленты заказов по URL."""
        self.driver.get(self.url)
        return self

    def _get_counter_numbers(self) -> tuple[int, int]:
        """Из блока со счётчиками извлечь (total_done, done_today)."""
        text = self.get_all_counters_text()
        numbers = re.findall(r"\d+", text)
        if len(numbers) >= 2:
            return int(numbers[0]), int(numbers[1])
        if len(numbers) == 1:
            return int(numbers[0]), 0
        return 0, 0

    def get_total_done_number(self) -> int:
        """Получить число «Выполнено за всё время»."""
        try:
            self.wait_visible(self.TOTAL_DONE_SECTION, timeout=10)
            total, _ = self._get_counter_numbers()
            if total > 0:
                return total
            for el in self.driver.find_elements(By.XPATH, "//*[contains(@class,'OrderFeed')]//*[contains(@class,'digits') or contains(@class,'total')]"):
                t = el.text.strip()
                if t.isdigit():
                    return int(t)
            parent = self.driver.find_element(*self.TOTAL_DONE_SECTION)
            for node in parent.find_elements(By.XPATH, "./..//*"):
                if node.text.strip().isdigit():
                    return int(node.text.strip())
        except Exception:
            pass
        return 0

    def get_done_today_number(self) -> int:
        """Получить число «Выполнено за сегодня»."""
        try:
            self.wait_visible(self.DONE_TODAY_SECTION, timeout=10)
            _, today = self._get_counter_numbers()
            if today > 0:
                return today
            parent = self.driver.find_element(*self.DONE_TODAY_SECTION)
            for node in parent.find_elements(By.XPATH, "./..//*"):
                if node.text.strip().isdigit():
                    return int(node.text.strip())
        except Exception:
            pass
        return 0

    def get_all_counters_text(self) -> str:
        """Вернуть весь текст блока со счётчиками (для поиска чисел)."""
        try:
            self.wait_visible(self.TOTAL_DONE_SECTION, timeout=10)
            # Общий контейнер: родитель, содержащий оба счётчика
            first = self.driver.find_element(*self.TOTAL_DONE_SECTION)
            container = first.find_element(By.XPATH, "./ancestor::section | ./ancestor::div[contains(@class,'Feed') or contains(@class,'feed')][1] | ./../..")
            return container.text
        except Exception:
            return ""

    def is_order_number_in_progress(self, order_number: str) -> bool:
        """Проверить, что номер заказа отображается в блоке «В работе»."""
        try:
            self.wait_visible(self.IN_PROGRESS_SECTION, timeout=10)
            in_progress_block = self.driver.find_element(*self.IN_PROGRESS_SECTION)
            container = in_progress_block.find_element(By.XPATH, "./..")
            return order_number in container.text
        except Exception:
            return False
