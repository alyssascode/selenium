# # conftest.py
# # confest.py is for pytest/selenium tests
#
import pytest
from selenium import webdriver

@pytest.fixture
# open browser
def browser():
    driver = webdriver.Firefox()
    # driver = webdriver.Chrome()
    driver.maximize_window()
    # print("in conftest")
    yield driver

    driver.quit()

