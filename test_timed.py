# confest.py imports pytest
# import pytest

# import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# browser is defined in conftest


class TestTrytestingthis():
    def setup_method(self, method):
        self.driver = webdriver.Firefox()
        self.vars = {}

    def testcase_timed_content(self):
        url = "https://the-internet.herokuapp.com/dynamic_loading/2"
        self.driver.get(url)
        pagetitle = self.driver.title
        print(pagetitle)
        assert pagetitle == "The Internet"

        self.driver.find_element(By.TAG_NAME, "button").click()
        element = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.ID, "finish"))
        )
        print("Loaded text:", element.text)

        self.driver.quit()



    def teardown_method(self, method):
        self.driver.quit()
