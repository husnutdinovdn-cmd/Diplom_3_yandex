"""Раздел «Лента заказов»: счётчики и заказ в работе."""
import time
import requests
import allure
import pytest

from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from config import BASE_URL


API_BASE = f"{BASE_URL.rstrip('/')}/api"


def _get_ingredient_ids():
    resp = requests.get(f"{API_BASE}/ingredients")
    resp.raise_for_status()
    data = resp.json()
    items = data if isinstance(data, list) else data.get("data", [])
    return [item["_id"] for item in items[:2]]


def _create_order_via_api():
    """Создать пользователя и заказ через API, вернуть (order_number, access_token)."""
    ts = int(time.time() * 1000)
    email = f"feed_{ts}@test.example.com"
    password = "Pass123"
    name = f"User_{ts}"
    reg = requests.post(f"{API_BASE}/auth/register", json={"email": email, "password": password, "name": name})
    reg.raise_for_status()
    token = reg.json().get("accessToken")
    ids = _get_ingredient_ids()
    order_resp = requests.post(f"{API_BASE}/orders", headers={"Authorization": token}, json={"ingredients": ids})
    order_resp.raise_for_status()
    num = order_resp.json().get("order", {}).get("number")
    return str(num), token


@allure.feature("UI: Лента заказов")
class TestOrderFeedCounters:
    """Счётчики «Выполнено за всё время» и «Выполнено за сегодня»."""

    @allure.title("При создании нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_total_done_increases(self, driver, base_url):
        feed = OrderFeedPage(driver, base_url)
        feed.open_feed()
        total_before = feed.get_total_done_number()
        _create_order_via_api()
        for _ in range(2):
            feed.open_feed()
            time.sleep(2.5)
            total_after = feed.get_total_done_number()
            if total_after > total_before:
                break
            time.sleep(2)
        with allure.step("«Выполнено за всё время» должно увеличиться"):
            assert total_after > total_before, f"Счётчик должен вырасти: было {total_before}, стало {total_after}"

    @allure.title("При создании нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_done_today_increases(self, driver, base_url):
        feed = OrderFeedPage(driver, base_url)
        feed.open_feed()
        today_before = feed.get_done_today_number()
        _create_order_via_api()
        for _ in range(2):
            feed.open_feed()
            time.sleep(2.5)
            today_after = feed.get_done_today_number()
            if today_after > today_before:
                break
            time.sleep(2)
        with allure.step("«Выполнено за сегодня» должно увеличиться"):
            assert today_after > today_before, f"Счётчик должен вырасти: было {today_before}, стало {today_after}"


@allure.feature("UI: Лента заказов — заказ в работе")
class TestOrderInProgress:
    """После оформления заказа его номер появляется в «В работе»."""

    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_order_number_in_progress(self, driver, base_url):
        order_number, _ = _create_order_via_api()
        feed = OrderFeedPage(driver, base_url)
        for attempt in range(3):
            feed.open_feed()
            time.sleep(2)
            if feed.is_order_number_in_progress(order_number):
                break
            time.sleep(2)
        with allure.step("Номер заказа должен отображаться в блоке «В работе»"):
            assert feed.is_order_number_in_progress(order_number), f"Ожидалось увидеть заказ {order_number} в «В работе»"
