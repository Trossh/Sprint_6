from src.config import URL
from src.pages.order_page import OrderPage
from src.helpers import get_sing_up_data
import pytest
from allure import step
from confest import driver



class TestCreatingOrder:
    @step("Создание Заказа")
    @pytest.mark.parametrize("first_name, last_name, address, phone, data,comment", get_sing_up_data())
    def test_creating_order_tow_days(self,driver,first_name, last_name, address, phone,data,comment):
        page = OrderPage(driver)
        page.navigate(URL)
        page.close_cookie_if_present()
        page.login_top_button_click()
        page.input_name(first_name)
        page.input_surname(last_name)
        page.input_address(address)
        page.open_list_station()
        page.click_station()
        page.input_phone_number(phone)
        page.click_button_next()
        page.input_date_order(data)
        page.click_rental_period()
        page.input_rental_period()
        page.click_scooter_color_black()
        page.input_comment(comment)
        page.click_order()
        page.click_confirmation_order()

        confirmation_header = page.wait_for_confirmation()
        assert confirmation_header.is_displayed(), "Заголовок подтверждения не отображается"


