from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# this is native selenium - pytest is not being used: no conftest


class TestLogin():
    def setup_method(self, method):
        self.driver = webdriver.Firefox()
        self.vars = {}

    # def testcasepagetitle(self):
    #     url = "https://www.saucedemo.com/"
    #     self.driver.get(url)
    #     pagetitle = self.driver.title
    #     print(pagetitle)
    #     assert pagetitle == "Swag Labs"

    # def testcaseloginpass(self):
    #     url = "https://www.saucedemo.com/"
    #     self.driver.get(url)
    #     self.driver.find_element(By.ID, "user-name").send_keys("standard_user")
    #     self.driver.find_element(By.ID, "password").send_keys("secret_sauce")
    #     self.driver.find_element(By.ID, "login-button").click()
    #     time.sleep(7)
    #     print("Current URL after successful login:", self.driver.current_url)
    #     # self.driver.acceptalert()
    #     assert self.driver.current_url == "https://www.saucedemo.com/inventory.html"
    #     self.driver.quit()

    # def testcaseloginusernamefail(self):
    #     url = "https://www.saucedemo.com/"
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

    # def testcaseloginpasswordfail(self):
    #     url = "https://www.saucedemo.com/"
    #     # Open the website
    #     self.driver.get(url)
    #     self.driver.find_element(By.ID, "user-name").send_keys("standard_user")
    #     self.driver.find_element(By.ID, "password").send_keys("wrong_sauce")
    #     self.driver.find_element(By.ID, "login-button").click()
    #     time.sleep(7)
    #     error_message = self.driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text
    #     print("Error message:", error_message)
    #     print("Current URL after login password fail:", self.driver.current_url)
    #     assert self.driver.current_url == "https://www.saucedemo.com/"
    #     self.driver.quit()

    def testcasecartitems(self):
        url = "https://www.saucedemo.com/"
        # pagetitle test
        self.driver.get(url)
        pagetitle = self.driver.title
        print(pagetitle)
        assert pagetitle == "Swag Labs"

        # successful login
        self.driver.find_element(By.ID, "user-name").send_keys("standard_user")
        self.driver.find_element(By.ID, "password").send_keys("secret_sauce")
        self.driver.find_element(By.ID, "login-button").click()

        # alert
        # self.driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()
        # alert = self.driver.switch_to.alert
        # print("Alert text:", alert.text)
        # alert.accept()

        time.sleep(7)

        # working solution in firefox sent in chat
        self.driver.find_element(By.CLASS_NAME, "btn_inventory").click()
        # text is not a method - its a property in selenium
        cart_count = self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
        print("Items in cart after adding:", cart_count)
        self.driver.save_screenshot("cart_add.png")

        self.driver.find_element(By.CLASS_NAME, "btn_secondary").click()
        time.sleep(1)

        badges = self.driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
        if len(badges) == 0:
            print("Items in cart after removal: 0")
        else:
            print("Items in cart after removal:", badges[0].text)

        self.driver.quit()

    def teardown_method(self, method):
        self.driver.quit()
