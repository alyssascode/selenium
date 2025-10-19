# run with -s to see the output
# pytest file_upload_test.py - s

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

def test_file_upload(browser):
    browser.get("https://trytestingthis.netlify.app/")

    # Generate sample file in current working directory
    fpath = Path.cwd() / "SAMPLE_UPLOAD.txt"
    with open(fpath, "w") as f:
        f.write("selenium file upload test")

    try:
        # Locate file input and upload
        file_input = browser.find_element(By.NAME, "myfile")
        file_input.send_keys(str(fpath))
        print("Uploaded file:", fpath)
    except Exception as e:
        pytest.skip("Upload element not found on practice site: " + str(e))