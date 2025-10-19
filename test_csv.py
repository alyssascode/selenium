
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

from pathlib import Path
import csv

def test_store_products_csv(browser):
    browser.get('https://www.saucedemo.com/')
    browser.find_element(By.ID, 'user-name').send_keys('standard_user')
    browser.find_element(By.ID, 'password').send_keys('secret_sauce')
    browser.find_element(By.ID, 'login-button').click()


    names = [el.text for el in browser.find_elements(By.CLASS_NAME, 'inventory_item_name')]
    with open('products.csv', 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['product_name'])
            for n in names:
                writer.writerow([n])
    assert Path('products.csv').exists()

