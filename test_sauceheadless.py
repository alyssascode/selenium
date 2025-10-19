# pytest test_sauceheadless.py --html=saucereport.html

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# @pytest.fixture
# def browser():
#     driver = webdriver.Chrome()
#     driver.maximize_window()
#     yield driver
#     driver.quit()

# def test_chrome_headless_mode():
#     # Set Chrome options to run a headless driver
#     options = webdriver.ChromeOptions()
#     options.add_argument("--headless=new")
#
#     # Initialize Chrome driver
#     driver = webdriver.Chrome(options=options)
#
#     # Navigate to automateNow homepage
#     driver.get('https://www.saucedemo.com/')
#
#     # Get and print the page title
#     page_title = driver.title
#     print("headless browser navigated to:", page_title)
#     assert page_title == "Swag Labs"
#
#     # Close the browser and end the session
#     driver.quit()


# some errors in the math but the rest works
def test_32_responsive():
    width, height = 375, 812

    ff_options = webdriver.FirefoxOptions()
    # ff_options.add_argument("--headless")
    ff_options.set_preference("layout.css.devPixelsPerPx", "1.0")

    driver = webdriver.Firefox(options=ff_options)

    try:
        driver.get("https://www.saucedemo.com/")

        driver.set_window_rect(0, 0, width, height)

        iw = driver.execute_script("return window.innerWidth")
        ih = driver.execute_script("return window.innerHeight")
        dpr = driver.execute_script("return window.devicePixelRatio")

        print(f"Viewport reported: {iw}x{ih}, DPR={dpr}")
        # Viewport reported: 450x718, DPR=1

        # Get and print the page title
        page_title = driver.title
        print("headless browser navigated to:", page_title)
        assert page_title == "Swag Labs"

    finally:
        driver.quit()


#  Test responsiveness - resize window, script errors:
# def test_32_responsive(browser):
#     browser.get('https://www.saucedemo.com/')
#     browser.set_window_size(375, 812) # iPhone X-ish
#     assert browser.perform('return window.innerWidth') == 375


# notes on firefox headless

# Selenium provides FirefoxOptions class to modify the default characteristics of the browser. addArguments() method of FirefoxOptions helps to run the tests on headless mode by passing –headless as an argument.
#
# FirefoxOptions options=new FirefoxOptions();
# options.addArguments("--headless");
#
# setHeadless() method of FirefoxOptions class can also be used to accomplish the same task. Pass true as an argument to the setHeadless() method.
#
# FirefoxOptions options = new FirefoxOptions ();
# options.setHeadless(true);
#
# After this pass the options as an argument when instantiating the FirefoxDriver object.
#
# FirefoxOptions options = new FirefoxOptions ();
# options.setHeadless(true);
# WebDriver driver = new FirefoxDriver (options);

# #  Headless browser example that didnt work
# def test_31_headless_mode():
#     # driver = start_driver(headless=True)
#     try:
#         driver.get('https://www.saucedemo.com/')
#         assert 'Swag' in driver.title or 'Swag Labs' in driver.title
#     finally:
#         driver.quit()



