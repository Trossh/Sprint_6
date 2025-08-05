from src.config import *
from src.pages.main_page import MainPage
from confest import driver
from allure import step


class TestClickButtonOrder:
    @step("Проверка открытия формы через верхнию кнопку Заказать")
    def test_click_top_button(self,driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.login_top_button_click()
        page.wait_for_url(URL_ORDER)
        assert driver.current_url == URL_ORDER, f"Неверный URL: {driver.current_url}"

    @step("Проверка открытия формы через нижнию кнопку Заказать")
    def test_click_bottom_button(self,driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.cookie_close_button()
        page.scroll_to_and_check_bottom_button()
        page.login_bottom_button_click()
        page.wait_for_url(URL_ORDER)
        assert driver.current_url == URL_ORDER, f"Неверный URL: {driver.current_url}"
