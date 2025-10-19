from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# pytest not being imported


class TestLogin():
    def setup_method(self, method):
        self.driver = webdriver.Firefox()
        self.vars = {}

    def testcasepagetitle(self):
        url = "https://www.saucedemo.com/"
        self.driver.get(url)
        pagetitle = self.driver.title
        print(pagetitle)
        assert pagetitle == "Swag Labs"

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
        print("Current URL after successful login:", self.driver.current_url)
        assert self.driver.current_url == "https://www.saucedemo.com/inventory.html"
        time.sleep(5)

        add_to_cart_btn = self.driver.find_element(By.XPATH, "//button[text()='Add to cart']").click()

        # self.driver.refresh()
        cart_count = self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
        print("shopping cart badge before click says:", cart_count)
        self.driver.find_element(By.CLASS_NAME, "btn_inventory").click()
        time.sleep(5)
        print("add to cart button says:", add_to_cart_btn)
        print("shopping cart badge after click says:", cart_count)

        # Full test for above
        # add_to_cart_btn = self.driver.find_element(By.XPATH, "//button[text()='Add to cart']")
        # cart_count = self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
        # print("add to cart button before click says:", add_to_cart_btn)
        # print("shopping cart badge before click says:", cart_count)
        # self.driver.find_element(By.XPATH, "//button[text()='Add to cart']").click().navigate().refresh()
        # print("add to cart button after add to cart click says:", add_to_cart_btn)
        # print("shopping cart badge after add to cart click says:", cart_count)
        # time.sleep(5)
        # self.driver.find_element(By.CLASS_NAME, "btn_inventory").click().navigate().refresh()
        # time.sleep(5)
        # print("add to cart button after btn_inventory click says:", add_to_cart_btn)
        # print("shopping cart badge after btn_inventory click says:", cart_count)

        self.driver.quit()

        # working solution in firefox sent in chat
        # driver = webdriver.Firefox()
        # driver.get("https://www.saucedemo.com/")
        #
        # driver.find_element(By.ID, "user-name").send_keys("standard_user")
        # driver.find_element(By.ID, "password").send_keys("secret_sauce")
        # driver.find_element(By.ID, "login-button").click()
        #
        # driver.find_element(By.CLASS_NAME, "btn_inventory").click()
        # cart_count = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
        # print("Items in cart after adding:", cart_count)
        #
        # driver.find_element(By.CLASS_NAME, "btn_secondary").click()
        # time.sleep(1)
        #
        # badges = driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
        # if len(badges) == 0:
        #     print("Items in cart after removal: 0")
        # else:
        #     print("Items in cart after removal:", badges[0].text)
        #
        # driver.quit()

    def teardown_method(self, method):
        self.driver.quit()
