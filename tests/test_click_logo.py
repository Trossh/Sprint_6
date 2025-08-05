from src.config import *
from src.pages.main_page import MainPage
from confest import driver
from allure import step



class TestClickLogo:
    @step("Проверка нажатия логотипа Яндекса")
    def test_click_logo_yandex(self,driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.yandex_logo_click()
        page.wait_for_new_window()
        page.switch_to_new_window()
        page.wait_for_url(URL_DZEN)
        assert driver.current_url == URL_DZEN, f"Неверный URL: {driver.current_url}"

    @step("Проверка нажатия логотива Скутера")
    def test_click_logo_scooter(self,driver):
        page = MainPage(driver)
        page.navigate(URL)
        page.login_top_button_click()
        page.wait_for_url(URL_ORDER)
        page.scooter_logo_click()
        page.wait_for_url(URL)
        assert driver.current_url.rstrip('/') == URL.rstrip('/'), \
            f"Неверный URL. Ожидался {URL}, получен {driver.current_url}"
