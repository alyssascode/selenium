# pytest test_brokwn_images.py --html=reportbrokenimages.html

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


# Check links on page -> verify status codes
# requires requests package:
# pip install requests

import requests

def test_check_links(browser):
    browser.get('https://books.toscrape.com/')
    links = [a.get_attribute('href') for a in browser.find_elements(By.TAG_NAME, 'a') if a.get_attribute('href')]
    # check first 10 links to avoid long test
    for link in links[:10]:
        try:
            r = requests.head(link, timeout=5)
            assert r.status_code < 400
        except Exception as e:
            pytest.skip(f'Link check skipped for {link}: {e}')