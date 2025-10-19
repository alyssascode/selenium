from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select

from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities

from selenium.webdriver.support import expected_conditions as EC

import time


# browser is defined in conftest

class TestLogin():
    def setup_method(self, method):
        self.driver = webdriver.Firefox()
        self.vars = {}

    def testcasepagetitle(self):
        url = "https://www.amazon.com"
        self.driver.get(url)
        pagetitle = self.driver.title
        print(pagetitle)
        assert pagetitle == "Amazon.com. Spend less. Smile more."

    # def testcasedismisssimplealert(self):
    #     self.driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    #
    #     self.driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()
    #     alert = self.driver.switch_to.alert
    #     print("Alert text:", alert.text)
    #     alert.accept()
    #
    #     time.sleep(1)
    #     self.driver.quit()

    def testcasedismisscomplexalert(self):
        self.driver.get("https://www.amazon.com")
        wait = WebDriverWait(self.driver, 10)

        # Handle location popup if present
        try:
            location_popup = wait.until(EC.element_to_be_clickable((By.ID, "nav-global-location-popover-link")))
            location_popup.click()
            done_button = wait.until(EC.element_to_be_clickable((By.NAME, "glowDoneButton")))
            done_button.click()
        except:
            pass

        # # Select "Computers" category using JavaScript
        # dropdown = wait.until(EC.presence_of_element_located((By.ID, "searchDropdownBox")))
        # self.driver.execute_script("arguments[0].value = 'search-alias=computers-intl-ship';", dropdown)
        # self.driver.execute_script("arguments[0].dispatchEvent(new Event('change'));", dropdown)
        # # Search for "laptop"
        # search_box = wait.until(EC.element_to_be_clickable((By.ID, "twotabsearchtextbox")))
        # search_box.clear()
        # search_box.send_keys("laptop")
        # search_box.submit()


        # self.driver.find_element(By.ID, "twotabsearchtextbox").click()
        # self.driver.find_element(By.ID, "twotabsearchtextbox").send_keys("laptop")
        # self.driver.find_element(By.XPATH, "//input[@id=\'twotabsearchtextbox\']").click()
        # self.driver.find_element(By.ID, "twotabsearchtextbox").send_keys(Keys.ENTER)
        # # self.driver.find_element(By.ID, "twotabsearchtextbox").send_keys("laptop")
        # # self.driver.find_element(By.ID, "twotabsearchtextbox").send_keys(Keys.ENTER)

        # self.driver.find_element(By.XPATH, "//h2/span").click()
        # assert self.driver.find_element(By.XPATH, "//h2/span").text == "laptop"

        # search term in h2 page title
        # assert self.driver.find_element(By.CSS_SELECTOR, "h2 > span").text == "1-16 of over 100,000 results for"
        # assert self.driver.find_element(By.CSS_SELECTOR, "h2 > span:nth-child(3)").text == "laptop"
        #
        # assert self.driver.find_element(By.CSS_SELECTOR, "h2 > span").text == "laptop"

        # self.driver.find_element(By.XPATH, "//div[@id=\'search\']/span/div/h1/div/div/div/h2/span").click()
        # self.driver.find_element(By.CSS_SELECTOR, ".a-spacing-top-small > span:nth-child(1)").click()
        # self.driver.find_element(By.ID, "productTitle").click()
        # self.driver.find_element(By.CSS_SELECTOR, ".a-color-state").click()

        # Wait for search results
        # wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "span.a-size-medium")))

        # # Repeatedly check and dismiss "Ship to India" popup before closing
        # while True:
        #     try:
        #         dismiss_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Dismiss']")))
        #         dismiss_button.click()
        #     except:
        #         break  # Exit the loop if the popup is gone

        # Ensure browser closes properly
        self.driver.quit()





