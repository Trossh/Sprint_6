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
            EC.url_to_be(expected_url)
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


    @step("Открываем первый вопрос")
    def open_first_question(self):
        self.wait_for_element_visibility(LocatorsMainForm.QUESTION_FIRST)
        question = self.find_element(LocatorsMainForm.QUESTION_FIRST)
        self.scroll_to_element(question)
        self.wait_for_element_visibility(LocatorsMainForm.QUESTION_FIRST, timeout=5)
        self.driver.execute_script("arguments[0].click();", question)

    @step("Получаем текст ответа на первый вопрос")
    def get_first_answer_text(self):
        self.wait_for_element_visibility(LocatorsMainForm.ANSWER_FIRST)
        return self.find_element(LocatorsMainForm.ANSWER_FIRST).text

    @step("Открываем второй вопрос")
    def open_second_question(self):
        self.wait_for_element_visibility(LocatorsMainForm.QUESTION_SECOND)
        question = self.find_element(LocatorsMainForm.QUESTION_SECOND)
        self.scroll_to_element(question)
        self.wait_for_element_visibility(LocatorsMainForm.QUESTION_SECOND, timeout=5)
        self.driver.execute_script("arguments[0].click();", question)

    @step("Получаем текст второго вопроса")
    def get_second_answer_text(self):
        self.wait_for_element_visibility(LocatorsMainForm.ANSWER_SECOND)
        return self.find_element(LocatorsMainForm.ANSWER_SECOND).text

    @step("Открываем третий вопрос")
    def open_third_question(self):
        self.wait_for_element_visibility(LocatorsMainForm.QUESTION_THIRD)
        question = self.find_element(LocatorsMainForm.QUESTION_THIRD)
        self.scroll_to_element(question)
        self.wait_for_element_visibility(LocatorsMainForm.QUESTION_THIRD, timeout=5)
        self.driver.execute_script("arguments[0].click();", question)

    @step("Получаем текст третьего вопроса")
    def get_third_answer_text(self):
        self.wait_for_element_visibility(LocatorsMainForm.ANSWER_THIRD)
        return self.find_element(LocatorsMainForm.ANSWER_THIRD).text

    @step("Открываем четвертый вопрос")
    def open_fourth_question(self):
        self.wait_for_element_visibility(LocatorsMainForm.QUESTION_FOURTH)
        question = self.find_element(LocatorsMainForm.QUESTION_FOURTH)
        self.scroll_to_element(question)
        self.wait_for_element_visibility(LocatorsMainForm.QUESTION_FOURTH, timeout=5)
        self.driver.execute_script("arguments[0].click();", question)

    @step("Получаем текст четвертого вопроса")
    def get_fourth_answer_text(self):
        self.wait_for_element_visibility(LocatorsMainForm.ANSWER_FOURTH)
        return self.find_element(LocatorsMainForm.ANSWER_FOURTH).text

    @step("Открываем пятый вопрос")
    def open_fifth_question(self):
        self.wait_for_element_visibility(LocatorsMainForm.QUESTION_FIFTH)
        question = self.find_element(LocatorsMainForm.QUESTION_FIFTH)
        self.scroll_to_element(question)
        self.wait_for_element_visibility(LocatorsMainForm.QUESTION_FIFTH, timeout=5)
        self.driver.execute_script("arguments[0].click();", question)

    @step("Получаем текст пятого вопроса")
    def get_fifth_answer_text(self):
        self.wait_for_element_visibility(LocatorsMainForm.ANSWER_FIFTH)
        return self.find_element(LocatorsMainForm.ANSWER_FIFTH).text

    @step("Открываем шестой вопрос")
    def open_sixth_question(self):
        self.wait_for_element_visibility(LocatorsMainForm.QUESTION_SIXTH)
        question = self.find_element(LocatorsMainForm.QUESTION_SIXTH)
        self.scroll_to_element(question)
        self.wait_for_element_visibility(LocatorsMainForm.QUESTION_SIXTH, timeout=5)
        self.driver.execute_script("arguments[0].click();", question)

    @step("Получаем текст шестого вопроса")
    def get_sixth_answer_text(self):
        self.wait_for_element_visibility(LocatorsMainForm.ANSWER_SIXTH)
        return self.find_element(LocatorsMainForm.ANSWER_SIXTH).text

    @step("Открываем седьмой вопрос")
    def open_seventh_question(self):
        self.wait_for_element_visibility(LocatorsMainForm.QUESTION_SEVENTH)
        question = self.find_element(LocatorsMainForm.QUESTION_SEVENTH)
        self.scroll_to_element(question)
        self.wait_for_element_visibility(LocatorsMainForm.QUESTION_SEVENTH, timeout=5)
        self.driver.execute_script("arguments[0].click();", question)

    @step("Получаем текст седьмого вопроса")
    def get_seventh_answer_text(self):
        self.wait_for_element_visibility(LocatorsMainForm.ANSWER_SEVENTH)
        return self.find_element(LocatorsMainForm.ANSWER_SEVENTH).text

    @step("Открываем восьмой вопрос")
    def open_eighth_question(self):
        self.wait_for_element_visibility(LocatorsMainForm.QUESTION_EIGHTH)
        question = self.find_element(LocatorsMainForm.QUESTION_EIGHTH)
        self.scroll_to_element(question)
        self.wait_for_element_visibility(LocatorsMainForm.QUESTION_EIGHTH, timeout=5)
        self.driver.execute_script("arguments[0].click();", question)

    @step("Получаем текст восьмого вопроса")
    def get_eighth_answer_text(self):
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


















