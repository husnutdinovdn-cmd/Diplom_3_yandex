import allure
from selenium.webdriver.support.ui import WebDriverWait

from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.order_feed_page import OrderFeedPage


@allure.feature("UI: Лента заказов")
class TestOrderFeedCounters:

    @allure.title("При создании нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_total_done_increases(self, driver, base_url, registered_user):
        feed = OrderFeedPage(driver, base_url)
        feed.open_feed()
        total_before = feed.get_total_done_number()
        main = MainPage(driver, base_url)
        login_page = LoginPage(driver, base_url)
        main.open_constructor()
        main.click_place_order()
        login_page.login(registered_user["email"], registered_user["password"])
        main.open_constructor()
        main.drag_ingredient_to_constructor(1)
        main.click_place_order()
        main.get_order_number_from_modal()
        main.close_modal()
        main.wait_modal_invisible()
        def total_increased(d):
            feed.open_feed()
            v = feed.get_total_done_number()
            return v if v > total_before else None
        total_after = WebDriverWait(driver, 30).until(total_increased)
        with allure.step("«Выполнено за всё время» должно увеличиться"):
            assert total_after > total_before, f"Счётчик должен вырасти: было {total_before}, стало {total_after}"

    @allure.title("При создании нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_done_today_increases(self, driver, base_url, registered_user):
        feed = OrderFeedPage(driver, base_url)
        feed.open_feed()
        today_before = feed.get_done_today_number()
        main = MainPage(driver, base_url)
        login_page = LoginPage(driver, base_url)
        main.open_constructor()
        main.click_place_order()
        login_page.login(registered_user["email"], registered_user["password"])
        main.open_constructor()
        main.drag_ingredient_to_constructor(1)
        main.click_place_order()
        main.get_order_number_from_modal()
        main.close_modal()
        main.wait_modal_invisible()
        def today_increased(d):
            feed.open_feed()
            v = feed.get_done_today_number()
            return v if v > today_before else None
        today_after = WebDriverWait(driver, 30).until(today_increased)
        with allure.step("«Выполнено за сегодня» должно увеличиться"):
            assert today_after > today_before, f"Счётчик должен вырасти: было {today_before}, стало {today_after}"


@allure.feature("UI: Лента заказов — заказ в работе")
class TestOrderInProgress:

    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_order_number_in_progress(self, driver, base_url, registered_user):
        main = MainPage(driver, base_url)
        login_page = LoginPage(driver, base_url)
        main.open_constructor()
        main.click_place_order()
        login_page.login(registered_user["email"], registered_user["password"])
        main.open_constructor()
        main.drag_ingredient_to_constructor(1)
        main.click_place_order()
        order_number = main.get_order_number_from_modal()
        main.close_modal()
        main.wait_modal_invisible()
        feed = OrderFeedPage(driver, base_url)
        def order_in_progress(d):
            feed.open_feed()
            return True if feed.is_order_number_in_progress(order_number) else None
        WebDriverWait(driver, 30).until(order_in_progress)
        with allure.step("Номер заказа должен отображаться в блоке «В работе»"):
            assert feed.is_order_number_in_progress(order_number), f"Ожидалось увидеть заказ {order_number} в «В работе»"
