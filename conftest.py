import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from urls import BASE_URL

GECKODRIVER_PATH = r"C:\Users\Nasuanua\Desktop\geckodriver.exe"


@pytest.fixture
def driver():
    service = Service(executable_path=GECKODRIVER_PATH)
    driver = webdriver.Firefox(service=service)
    driver.maximize_window()
    driver.get(BASE_URL)
    yield driver
    driver.quit()