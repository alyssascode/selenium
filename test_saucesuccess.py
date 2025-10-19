# pytest test_saucesuccess.py --html=saucereport.html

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

def test_checkout(browser):
    browser.get('https://www.saucedemo.com/')
    # login
    browser.find_element(By.ID, 'user-name').send_keys('standard_user')
    browser.find_element(By.ID, 'password').send_keys('secret_sauce')
    browser.find_element(By.ID, 'login-button').click()
    # add to cart
    browser.find_elements(By.CLASS_NAME, 'btn_inventory')[0].click()
    browser.find_element(By.CLASS_NAME, 'shopping_cart_link').click()
    time.sleep(10)
    # checkout
    browser.find_element(By.ID, 'checkout').click()
    browser.find_element(By.ID, 'first-name').send_keys('Test')
    browser.find_element(By.ID, 'last-name').send_keys('Student')
    browser.find_element(By.ID, 'postal-code').send_keys('600001')
    time.sleep(10)
    browser.find_element(By.ID, 'continue').click()
    time.sleep(10)
    browser.find_element(By.ID, 'finish').click()
    assert 'checkout-complete' in browser.current_url or 'finish' in browser.page_source
    browser.quit()