import time
from src.config import URL
from src.pages.main_page import MainPage
from confest import driver
from src.data import *
from allure import step

class TestQuestions:
    @step("Проверка первого вопроса-ответа")
    def test_questions_one(self, driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_questions_block()
        page.open_question_number(1)
        expected_text = first_questions
        actual_text = page.get_answer_text(1)
        assert expected_text in actual_text, f"Текст не совпадает: {actual_text}"

    @step("Проверка второго вопроса-ответа")
    def test_questions_second(self, driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_questions_block()
        page.open_question_number(2)
        expected_text = second_questions
        actual_text = page.get_answer_text(2)
        assert expected_text in actual_text, f"Текст не совпадает: {actual_text}"

    @step("Проверка третьего вопроса-ответа")
    def test_questions_third(self, driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_questions_block()
        page.open_question_number(3)
        expected_text = third_questions
        actual_text = page.get_answer_text(3)
        assert expected_text in actual_text, f"Текст не совпадает: {actual_text}"

    @step("Проверка четвертого вопроса-ответа")
    def test_questions_fourth(self, driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_questions_block()
        page.open_question_number(4)
        expected_text = fourth_questions
        actual_text = page.get_answer_text(4)
        assert expected_text in actual_text, f"Текст не совпадает: {actual_text}"

    @step("Проверка пятого вопроса-ответа")
    def test_questions_fifth(self, driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_questions_block()
        page.open_question_number(5)
        expected_text = fifth_questions
        actual_text = page.get_answer_text(5)
        assert expected_text in actual_text, f"Текст не совпадает: {actual_text}"

    @step("Проверка шестого вопроса-ответа")
    def test_questions_sixth(self, driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_questions_block()
        page.open_question_number(6)
        expected_text = sixth_questions
        actual_text = page.get_answer_text(6)
        assert expected_text in actual_text, f"Текст не совпадает: {actual_text}"

    @step("Проверка седьмого вопроса-ответа")
    def test_questions_seventh(self, driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_questions_block()
        page.open_question_number(7)
        expected_text = seventh_questions
        actual_text = page.get_answer_text(7)
        assert expected_text in actual_text, f"Текст не совпадает: {actual_text}"

    @step("Проверка восьмого вопроса-ответа")
    def test_questions_eighth(self, driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_questions_block()
        page.open_question_number(8)
        expected_text = eighth_questions
        actual_text = page.get_answer_text(8)
        assert expected_text in actual_text, f"Текст не совпадает: {actual_text}"
