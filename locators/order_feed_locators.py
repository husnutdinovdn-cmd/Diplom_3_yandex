from selenium.webdriver.common.by import By


class OrderFeedLocators:
    TOTAL_DONE_SECTION = (By.XPATH, "//*[contains(text(),'Выполнено за всё время')]")
    DONE_TODAY_SECTION = (By.XPATH, "//*[contains(text(),'Выполнено за сегодня')]")
    TOTAL_DONE_NUMBER = (
        By.XPATH,
        "//*[contains(text(),'Выполнено за всё время')]/following-sibling::* | //*[contains(text(),'Выполнено за всё время')]/parent::*//*[contains(@class,'digits') or contains(@class,'number')]",
    )
    DONE_TODAY_NUMBER = (
        By.XPATH,
        "//*[contains(text(),'Выполнено за сегодня')]/following-sibling::* | //*[contains(text(),'Выполнено за сегодня')]/parent::*//*[contains(@class,'digits') or contains(@class,'number')]",
    )
    IN_PROGRESS_SECTION = (By.XPATH, "//*[contains(text(),'В работе')]")
    ORDER_IDS_IN_PROGRESS = (
        By.XPATH,
        "//*[contains(text(),'В работе')]/following::*[contains(@class,'order') or contains(@class,'number')] | //ul[contains(@class,'list')]//li | //*[contains(@class,'OrderFeed')]//*[contains(@class,'order')]",
    )
    COUNTERS_DIGITS = (
        By.XPATH,
        "//*[contains(@class,'OrderFeed')]//*[contains(@class,'digits') or contains(@class,'total')]",
    )
