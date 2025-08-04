import time
from src.config import URL
from src.pages.main_page import MainPage
from confest import driver
from src.data import *
from allure import step

class TestQuestions:
    @step("Проверка первого вопроса-ответа")
    def test_questions_one(self,driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_questions_block()
        page.open_first_question()
        expected_text = first_questions
        actual_text = page.get_first_answer_text()
        assert expected_text in actual_text, f"Текст не совпадает: {actual_text}"

    @step("Проверка второго вопроса-ответа")
    def test_questions_second(self,driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_questions_block()
        page.open_second_question()
        expected_text = second_questions
        actual_text = page.get_second_answer_text()
        assert expected_text in actual_text, f"Текст не совпадает: {actual_text}"

    @step("Проверка третьего вопроса-ответа")
    def test_questions_third(self,driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_questions_block()
        page.open_third_question()
        expected_text = third_questions
        actual_text = page.get_third_answer_text()
        assert expected_text in actual_text, f"Текст не совпадает: {actual_text}"

    @step("Проверка четвертого вопроса-ответа")
    def test_questions_fourth(self,driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_questions_block()
        page.open_fourth_question()
        expected_text = fourth_questions
        actual_text = page.get_fourth_answer_text()
        assert expected_text in actual_text, f"Текст не совпадает: {actual_text}"

    @step("Проверка пятого вопроса-ответа")
    def test_questions_fifth(self, driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_questions_block()
        page.open_fifth_question()
        expected_text = fifth_questions
        actual_text = page.get_fifth_answer_text()
        assert expected_text in actual_text, f"Текст не совпадает: {actual_text}"

    @step("Проверка шестого вопроса-ответа")
    def test_questions_sixth(self, driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_questions_block()
        page.open_sixth_question()
        expected_text = sixth_questions
        actual_text = page.get_sixth_answer_text()
        assert expected_text in actual_text, f"Текст не совпадает: {actual_text}"

    @step("Проверка седьмого вопроса-ответа")
    def test_questions_seventh(self, driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_questions_block()
        page.open_seventh_question()
        expected_text = seventh_questions
        actual_text = page.get_seventh_answer_text()
        assert expected_text in actual_text, f"Текст не совпадает: {actual_text}"

    @step("Проверка восьмого вопроса-ответа")
    def test_questions_eighth(self, driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_questions_block()
        page.open_eighth_question()
        expected_text = eighth_questions
        actual_text = page.get_eighth_answer_text()
        assert expected_text in actual_text, f"Текст не совпадает: {actual_text}"
