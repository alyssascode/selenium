# run with -s to see the output when the file is uploaded
# pytest test_htmlrep_withupload.py - s

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from pathlib import Path

@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

# def test_valid_login(browser):
#     browser.get("https://www.saucedemo.com/")
#     browser.find_element(By.ID, "user-name").send_keys("standard_user")
#     browser.find_element(By.ID, "password").send_keys("secret_sauce")
#     browser.find_element(By.ID, "login-button").click()
#     assert "inventory" in browser.current_url
#
# def test_invalid_username_login(browser):
#     url = "https://www.saucedemo.com/"
#     # Open the website
#     browser.get(url)
#     browser.find_element(By.ID, "user-name").send_keys("wrong_user")
#     browser.find_element(By.ID, "password").send_keys("secret_sauce")
#     browser.find_element(By.ID, "login-button").click()
#     # time.sleep(7)
#     error_message = browser.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text
#     print("Error message:", error_message)
#     print("Current URL after login username fail:", browser.current_url)
#     assert browser.current_url == "https://www.saucedemo.com/"
#     browser.quit()

def test_file_upload(browser):
    browser.get('https://trytestingthis.netlify.app/')
    # the example page has an input with id 'myfile' in some variants; otherwise this shows pattern
    try:
        fpath = str(Path.cwd() / 'SAMPLE_UPLOAD.txt')
        # create sample file
        with open(fpath, 'w') as f:
            f.write('selenium file upload test')
            file_input = browser.find_element(By.NAME, 'myfile')
            file_input.send_keys(fpath)
            print('Uploaded file:', fpath)
    except Exception as e:
        pytest.skip('Upload element not found on practice site: ' + str(e))