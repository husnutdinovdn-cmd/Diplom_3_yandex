from selenium.webdriver.common.by import By


class MainPageLocators:
    LINK_CONSTRUCTOR = (
        By.XPATH,
        "//a[.//p[text()='Конструктор']] | //p[text()='Конструктор']/ancestor::a | //a[contains(@href,'/') and contains(.,'Конструктор')]",
    )
    LINK_ORDER_FEED = (
        By.XPATH,
        "//a[.//p[text()='Лента заказов']] | //p[text()='Лента заказов']/ancestor::a | //a[contains(@href,'/feed') or (contains(.,'Лента заказов'))]",
    )
    FIRST_INGREDIENT = (By.XPATH, "//a[contains(@href,'/ingredient/')][1]")
    INGREDIENT_CARD_BY_INDEX = "//a[contains(@href,'/ingredient/')][{}]"
    INGREDIENT_COUNTER = (
        By.XPATH,
        ".//div[contains(@class,'counter')] | .//span[contains(@class,'counter')] | .//p[contains(@class,'counter')]",
    )
    MODAL = (
        By.XPATH,
        "//div[contains(@class,'Modal') and contains(@class,'modal')] | //div[@role='dialog'] | //div[contains(@class,'Modal_modal')]",
    )
    MODAL_CLOSE = (
        By.XPATH,
        "//div[contains(@class,'Modal')]//button[contains(@class,'close') or contains(@class,'closeButton')] | //div[@role='dialog']//button | //*[contains(@class,'Modal')]//*[@type='button']",
    )
    DROP_ZONE = (
        By.XPATH,
        "//div[contains(text(),'Перетяните') or contains(text(),'булочку')] | //div[contains(@class,'BurgerConstructor')]//div[contains(@class,'constructor')]",
    )
    CONSTRUCTOR_SECTION = (
        By.XPATH,
        "//h1[contains(text(),'Соберите бургер')] | //*[contains(text(),'Перетяните')]",
    )
    BURGER_CONSTRUCTOR_ZONE = (
        By.XPATH,
        "//div[contains(@class,'BurgerConstructor')] | //section[contains(@class,'constructor')]",
    )
    PLACE_ORDER_BUTTON = (
        By.XPATH,
        "//button[contains(text(),'Оформить заказ') or contains(text(),'оформить')]",
    )
    ORDER_NUMBER_IN_MODAL = (
        By.XPATH,
        "//div[contains(@class,'Modal')]//*[contains(@class,'order') or contains(@class,'number')]//*[contains(@class,'digits') or contains(@class,'text')] | //div[contains(@class,'Modal')]//p[contains(@class,'digits')] | //div[contains(@class,'Modal')]//*[contains(text(),'№') or contains(text(),'номер')]/following-sibling::*",
    )
