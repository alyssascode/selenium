from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select

from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities

import time


# browser is defined in conftest


class TestLogin():
    def setup_method(self, method):
        self.driver = webdriver.Chrome()
        self.vars = {}

    # def testcasepagetitle(self):
    #     url = "https://the-internet.herokuapp.com/checkboxes"
    #     self.driver.get(url)
    #     pagetitle = self.driver.title
    #     print(pagetitle)
    #     assert pagetitle == "The Internet"

    # def testcasecheckboxes1before(self):
    #     url = "https://the-internet.herokuapp.com/checkboxes"
    #     self.driver.get(url)
    #     self.driver.find_element(By.ID, "checkboxes")
    #     # time.sleep(7)
    #     # checkbox1 is not checked
    #     # checkbox2 is checked
    #     self.driver.quit()
    #
    # def testcasecheckboxes2after(self):
    #     url = "https://the-internet.herokuapp.com/checkboxes"
    #     # Open the website
    #     self.driver.get(url)
    #     self.driver.find_element(By.ID, "user-name").send_keys("wrong_user")
    #     self.driver.find_element(By.ID, "password").send_keys("secret_sauce")
    #     self.driver.find_element(By.ID, "login-button").click()
    #     time.sleep(7)
    #     error_message = self.driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text
    #     print("Error message:", error_message)
    #     print("Current URL after login username fail:", self.driver.current_url)
    #     assert self.driver.current_url == "https://www.saucedemo.com/"
    #     self.driver.quit()

    # def testcasecheckboxesexport(self):
        # self.driver.get("https://the-internet.herokuapp.com/checkboxes")
        # assert self.driver.find_element(By.XPATH, "//form[@id=\'checkboxes\']/input").is_selected() is False
        # assert self.driver.find_element(By.XPATH, "//form[@id=\'checkboxes\']/input[2]").is_selected() is True
        # self.driver.find_element(By.XPATH, "//form[@id=\'checkboxes\']/input").click()
        # assert self.driver.find_element(By.XPATH, "//form[@id=\'checkboxes\']/input").is_selected() is True
        # self.driver.find_element(By.XPATH, "//form[@id=\'checkboxes\']/input").click()
        # assert self.driver.find_element(By.XPATH, "//form[@id=\'checkboxes\']/input").is_selected() is False
        # self.driver.find_element(By.XPATH, "//form[@id=\'checkboxes\']/input[2]").click()
        # assert self.driver.find_element(By.XPATH, "//form[@id=\'checkboxes\']/input[2]").is_selected() is False
        # self.driver.find_element(By.XPATH, "//form[@id=\'checkboxes\']/input[2]").click()
        # assert self.driver.find_element(By.XPATH, "//form[@id=\'checkboxes\']/input[2]").is_selected() is True
        # self.driver.close()


    # def testcasecheckboxesforloop(self):
    #     self.driver.get("https://the-internet.herokuapp.com/checkboxes")
    #     cb1 = self.driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")[0]
    #     cb2 = self.driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")[1]
    #     print("Before clicking:")
    #     print("Checkbox 1 selected?", cb1.is_selected())
    #     print("Checkbox 2 selected?", cb2.is_selected())
    #     cb1.click()
    #     cb2.click()
    #     time.sleep(1)
    #     print("\nAfter clicking:")
    #     print("Checkbox 1 selected?", cb1.is_selected())
    #     print("Checkbox 2 selected?", cb2.is_selected())
    #     self.driver.quit()

    # def testcasedropdownselect2(self):
    #     self.driver.get("https://the-internet.herokuapp.com/dropdown")
    #
    #     dropdown = Select(self.driver.find_element(By.ID, "dropdown"))
    #     dropdown.select_by_visible_text("Option 2")
    #
    #     print("Selected Option 2")
    #     self.driver.quit()

    # def testcasedropdownselect1(self):
    #     self.driver.get("https://the-internet.herokuapp.com/dropdown")
    #
    #     dropdown = Select(self.driver.find_element(By.ID, "dropdown"))
    #     dropdown.select_by_visible_text("Option 1")
    #
    #     print("Selected Option 1")
    #     self.driver.quit()


    # def testcasedropdownselect1bycss(self):
    #     self.driver.get("https://the-internet.herokuapp.com/dropdown")
    #
    #     dropdown = self.driver.find_element(By.ID, "dropdown")
    #     dropdown.find_element(By.XPATH, "//option[. = 'Option 1']").click()
    #     self.driver.find_element(By.CSS_SELECTOR, "option:nth-child(2)").click()
    #     self.driver.find_element(By.ID, "dropdown").click()
    #     print("Selected Option 1")
    #
    #     dropdown.find_element(By.XPATH, "//option[. = 'Option 2']").click()
    #     self.driver.find_element(By.CSS_SELECTOR, "option:nth-child(3)").click()
    #     self.driver.find_element(By.ID, "dropdown").click()
    #     print("Selected Option 2")
    #
    #     dropdown = self.driver.find_element(By.ID, "dropdown")
    #     dropdown.find_element(By.XPATH, "//option[. = 'Option 1']").click()
    #     self.driver.find_element(By.CSS_SELECTOR, "option:nth-child(2)").click()
    #     print("Selected Option 1 again")
    #     self.driver.close()


    # def testcasedismissalert(self):
    #     self.driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    #
    #     self.driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()
    #     alert = self.driver.switch_to.alert
    #     print("Alert text:", alert.text)
    #     alert.accept()
    #
    #     time.sleep(1)
    #     self.driver.quit()

