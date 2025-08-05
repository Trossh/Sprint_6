from selenium.webdriver.common.by import By


class LocatorsCreatingForm:
    NAME_FIELD = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    LIST_METRO_STATIONS = (By.XPATH, "//input[@placeholder='* Станция метро']")
    METRO_INPUT = (By.XPATH, "//*[text()='Лубянка']")
    PHONE_NUMBER = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    ORDER_DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    DATE_DROPDOWN = (By.CSS_SELECTOR, ".Dropdown-root .Dropdown-arrow-wrapper .Dropdown-arrow")
    DROPDOWN_OPTIONS = (By.XPATH, "//div[@class='Dropdown-option' and contains(text(), 'двое суток')]")
    BLACK_CHECKBOX = (By.ID, "black")
    GREY_CHECKBOX = (By.ID, "grey")
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "//button[contains(@class, 'Button_Middle__1CSJM') and text()='Заказать']")
    CONFIRM_BUTTON = (By.XPATH, "//button[contains(@class, 'Button_Middle__1CSJM') and text()='Да']")
    ORDER_CONFIRMATION_HEADER = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader__')][contains(normalize-space(), 'Заказ оформлен')]")
    COOKIE_CLOSE_BUTTON = (By.ID, "rcc-confirm-button")