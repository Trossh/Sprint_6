from src.pages.base_page import BasePage
from src.locators.main_form_locators import LocatorsMainForm
from src.locators.creating_form_locators import LocatorsCreatingForm
from src.config import URL
from allure import step
from selenium.common.exceptions import TimeoutException, NoSuchElementException


class OrderPage(BasePage):

    def __init__(self,driver):
        super().__init__(driver)
        self.base_url = URL

    @step("Open page")
    def open_page(self):
        self.navigate(self.base_url)

    @step("Закрывает куки-баннер, если он отображается")
    def close_cookie_if_present(self):
        try:
            cookie_banner = self.find_element(LocatorsCreatingForm.COOKIE_CLOSE_BUTTON)
            if cookie_banner.is_displayed():
                cookie_banner.click()
        except (NoSuchElementException, TimeoutException):
            pass

    @step("Клик по кнопке Заказать")
    def login_top_button_click(self):
        self.click_element(LocatorsMainForm.TOP_ORDER_BUTTON)

    @step("Заполнение поле имя")
    def input_name(self,text):
        self.enter_text(LocatorsCreatingForm.NAME_FIELD, text)

    @step("Заполнение поле Фамилия")
    def input_surname(self,text):
        self.enter_text(LocatorsCreatingForm.SURNAME,text)

    @step("Заполнение поле Адресс")
    def input_address(self,text):
        self.enter_text(LocatorsCreatingForm.ADDRESS,text)

    @step("Раскрытие выпадающего списка Стации метро")
    def open_list_station(self):
        self.click_element(LocatorsCreatingForm.LIST_METRO_STATIONS)

    @step("Выбор станции метро")
    def click_station(self):
        self.click_element(LocatorsCreatingForm.METRO_INPUT)

    @step("Ввод номера телефона")
    def input_phone_number(self,text):
        self.enter_text(LocatorsCreatingForm.PHONE_NUMBER,text)

    @step("Клик кнопки Далее")
    def click_button_next(self):
        self.click_element(LocatorsCreatingForm.NEXT_BUTTON)

    @step("Заполнение поля когда привести самокат")
    def input_date_order(self,text):
        self.enter_text(LocatorsCreatingForm.ORDER_DATE, text)

    @step("Клик на поле срок аренды")
    def click_rental_period(self):
        self.click_element(LocatorsCreatingForm.DATE_DROPDOWN)

    @step("Выбор срока аренды")
    def input_rental_period(self):
        self.click_element(LocatorsCreatingForm.DROPDOWN_OPTIONS)

    @step("Выбор цвета самоката")
    def click_scooter_color_black(self):
        self.click_element(LocatorsCreatingForm.BLACK_CHECKBOX)

    @step("Выбор цвета самоката")
    def click_scooter_color_grey(self):
        self.click_element(LocatorsCreatingForm.GREY_CHECKBOX)

    @step("Написание комментария")
    def input_comment(self,text):
        self.enter_text(LocatorsCreatingForm.COMMENT_INPUT,text)

    @step("Нажатие кнопки Заказать")
    def click_order(self):
        self.find_element(LocatorsCreatingForm.ORDER_BUTTON)
        self.click_element(LocatorsCreatingForm.ORDER_BUTTON)

    @step("Подтверждение заказа")
    def click_confirmation_order(self):
        self.wait_for_element_visibility(LocatorsCreatingForm.CONFIRM_BUTTON)
        self.click_element(LocatorsCreatingForm.CONFIRM_BUTTON)

    @step("Ожидание появления заголовка подтверждения")
    def wait_for_confirmation(self):
        self.wait_for_element_visibility(LocatorsCreatingForm.ORDER_CONFIRMATION_HEADER)
        return self.find_element(LocatorsCreatingForm.ORDER_CONFIRMATION_HEADER)







