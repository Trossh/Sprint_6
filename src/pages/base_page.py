from allure import step
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver


class BasePage:

    def __init__(self, driver: WebDriver):
        self.driver = driver

    @step("Открыть страницу: {url}")
    def navigate(self, url):
        self.driver.get(url)
        current = self.driver.current_url.rstrip('/')
        expected = url.rstrip('/')
        assert current == expected, f"Ожидался {expected}, получили {current}"

    @step("Найти элемент: {locator}")
    def find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @step("Кликнуть на элемент: {locator}")
    def click_element(self, locator, timeout=20):
        element = self.find_element(locator, timeout)
        element.click()
        return element

    @step("Ввести текст '{text}' в поле: {locator}")
    def enter_text(self, locator, text, timeout=10):
        self.find_element(locator, timeout).send_keys(text)

    @step("Прокрутить до элемента")
    def scroll_to_element(self, element):
        self.driver.execute_script(
            "arguments[0].scrollIntoView({behavior: 'smooth'});",
            element
        )

    @step("Ожидание видимости элемента: {locator}")
    def wait_for_element_visibility(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @step("Ожидание открытия нового окна (всего окон: 2)")
    def wait_for_new_window(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.number_of_windows_to_be(2)
        )

    @step("Переключение на новое окно браузера")
    def switch_to_new_window(self):
        new_window = self.get_new_window_handle()
        if new_window:
            self.driver.switch_to.window(new_window)

    @step("Получение дескриптора нового окна")
    def get_new_window_handle(self):
        current_window = self.driver.current_window_handle
        all_windows = self.driver.window_handles
        for window in all_windows:
            if window != current_window:
                return window
        return None

    @step("Общий метод для открытия вопроса")
    def open_question(self, locator):
        self.wait_for_element_visibility(locator)
        question = self.find_element(locator)
        self.scroll_to_element(question)
        self.wait_for_element_visibility(locator, timeout=5)
        self.driver.execute_script("arguments[0].click();", question)

