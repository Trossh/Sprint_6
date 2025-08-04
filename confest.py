import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service

@pytest.fixture(scope="session")
def driver():
    service = Service(executable_path="C:/path/to/geckodriver.exe")
    options = webdriver.FirefoxOptions()
    #options.add_argument("--headless")  # Для тестов без GUI (опционально)
    driver = webdriver.Firefox(service=service, options=options)
    driver.maximize_window()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()