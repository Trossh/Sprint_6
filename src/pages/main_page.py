from src.pages.base_page import BasePage
from src.locators.main_form_locators import LocatorsMainForm
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.config import URL
from allure import step
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class MainPage(BasePage):

    def __init__(self,driver):
        super().__init__(driver)
        self.base_url = URL

    @step("Open page")
    def open_page(self):
        self.navigate(self.base_url)


    @step("Ожидает, пока URL станет равным ожидаемому значению")
    def wait_for_url(self, expected_url, timeout=15):
        WebDriverWait(self.driver, timeout).until(
            lambda d: d.current_url.rstrip('/') == expected_url.rstrip('/')
        )

    @step("Закрывает куки-баннер, если он отображается")
    def cookie_close_button(self):
        try:
            cookie_banner = self.find_element(LocatorsMainForm.COOKIE_CLOSE_BUTTON)
            if cookie_banner.is_displayed():
                cookie_banner.click()
        except (NoSuchElementException, TimeoutException):
            pass

    @step("Клик по логотипу яндекс")
    def yandex_logo_click(self):
        self.click_element(LocatorsMainForm.YANDEX_LOGO)

    @step("Клик по логотипу скутера")
    def scooter_logo_click(self):
        self.click_element(LocatorsMainForm.SCOOTER_LOGO)

    @step("Пролистывание до Вопросов о важном")
    def scroll_to_questions_block(self):
        questions_block = self.find_element(LocatorsMainForm.QUESTIONS_BLOCK)
        self.scroll_to_element(questions_block)
        self.wait_for_element_visibility(LocatorsMainForm.QUESTIONS_BLOCK)

    @step("Открываем вопрос {question_number}")
    def open_question_number(self, question_number):
        match question_number:
            case 1:
                self.open_question(LocatorsMainForm.QUESTION_FIRST)
            case 2:
                self.open_question(LocatorsMainForm.QUESTION_SECOND)
            case 3:
                self.open_question(LocatorsMainForm.QUESTION_THIRD)
            case 4:
                self.open_question(LocatorsMainForm.QUESTION_FOURTH)
            case 5:
                self.open_question(LocatorsMainForm.QUESTION_FIFTH)
            case 6:
                self.open_question(LocatorsMainForm.QUESTION_SIXTH)
            case 7:
                self.open_question(LocatorsMainForm.QUESTION_SEVENTH)
            case 8:
                self.open_question(LocatorsMainForm.QUESTION_EIGHTH)

    @step("Получаем текст ответа на вопрос {question_number}")
    def get_answer_text(self, question_number):
        match question_number:
            case 1:
                self.wait_for_element_visibility(LocatorsMainForm.ANSWER_FIRST)
                return self.find_element(LocatorsMainForm.ANSWER_FIRST).text
            case 2:
                self.wait_for_element_visibility(LocatorsMainForm.ANSWER_SECOND)
                return self.find_element(LocatorsMainForm.ANSWER_SECOND).text
            case 3:
                self.wait_for_element_visibility(LocatorsMainForm.ANSWER_THIRD)
                return self.find_element(LocatorsMainForm.ANSWER_THIRD).text
            case 4:
                self.wait_for_element_visibility(LocatorsMainForm.ANSWER_FOURTH)
                return self.find_element(LocatorsMainForm.ANSWER_FOURTH).text
            case 5:
                self.wait_for_element_visibility(LocatorsMainForm.ANSWER_FIFTH)
                return self.find_element(LocatorsMainForm.ANSWER_FIFTH).text
            case 6:
                self.wait_for_element_visibility(LocatorsMainForm.ANSWER_SIXTH)
                return self.find_element(LocatorsMainForm.ANSWER_SIXTH).text
            case 7:
                self.wait_for_element_visibility(LocatorsMainForm.ANSWER_SEVENTH)
                return self.find_element(LocatorsMainForm.ANSWER_SEVENTH).text
            case 8:
                self.wait_for_element_visibility(LocatorsMainForm.ANSWER_EIGHTH)
                return self.find_element(LocatorsMainForm.ANSWER_EIGHTH).text

    @step("Клик верхней кнопки Заказать")
    def login_top_button_click(self):
        button = self.find_element(LocatorsMainForm.TOP_ORDER_BUTTON)
        if button.is_displayed():
            self.click_element(LocatorsMainForm.TOP_ORDER_BUTTON)
            return True
        return False

    @step("Скрол до нижней кнопки Заказать")
    def scroll_to_and_check_bottom_button(self):
        button = self.find_element(LocatorsMainForm.BOTTOM_ORDER_BUTTON)
        self.scroll_to_element(button)
        self.wait_for_element_visibility(LocatorsMainForm.BOTTOM_ORDER_BUTTON)

    @step("Клик по нижней кнопки Заказать")
    def login_bottom_button_click(self):
        bottom_order_button = self.find_element(LocatorsMainForm.BOTTOM_ORDER_BUTTON)
        if bottom_order_button.is_displayed():
            self.click_element(LocatorsMainForm.BOTTOM_ORDER_BUTTON)
            return True
        return False


















