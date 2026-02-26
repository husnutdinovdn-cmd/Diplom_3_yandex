from selenium.webdriver.common.by import By


class LoginLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@type='text' and contains(@name,'mail') or @type='email'] | //input[contains(@placeholder,'email') or contains(@placeholder,'почт')]")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(),'Войти') or contains(text(),'Login')] | //*[contains(@class,'button')][.//*[contains(text(),'Войти')]]")
