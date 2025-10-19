# pytest test_sauceloginparamaterized.py --html=saucereport.html

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

# parametrize example
@pytest.mark.parametrize(
    'username,password,expected', [
        ('standard_user', 'secret_sauce', True),
        ('locked_out_user', 'secret_sauce', False)
    ])
def test_parametrize_login(browser, username, password, expected):
    browser.get('https://www.saucedemo.com/')
    browser.find_element(By.ID, 'user-name').send_keys(username)
    browser.find_element(By.ID, 'password').send_keys(password)
    browser.find_element(By.ID, 'login-button').click()
    time.sleep(1)
    ok = 'inventory' in browser.current_url
    assert ok == expected