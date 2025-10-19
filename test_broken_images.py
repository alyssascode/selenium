# pytest test_broken_images.py --html=reportbrokenimages.html

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


def test_broken_images(browser):
    browser.get('https://books.toscrape.com/')
    images = browser.find_elements(By.TAG_NAME, 'img')
    broken = []
    for img in images:
        src = img.get_attribute('src')
    if not src:
        broken.append(src)
    assert len (broken) == 0
    print("\nNumber of images:", len(images))
    print("Number of broken images: ", len(broken))
