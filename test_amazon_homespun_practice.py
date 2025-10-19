import pytest
import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
from selenium.webdriver.support import expected_conditions as EC


# browser is defined in conftest

class TestLogin():
    def setup_method(self, method):
        self.driver = webdriver.Firefox()
        self.vars = {}

    def testcaseupdatelocation(self):
        url = "https://www.amazon.com"
        self.driver.get(url)
        pagetitle = self.driver.title
        print(pagetitle)
        assert pagetitle == "Amazon.com. Spend less. Smile more."

        # 2400 East Capitol Street SE, Washington, DC 20003
        # time.sleep(7)
        # assert "Dell" in browser.title

        WebDriverWait(self.driver, 30).until(
            expected_conditions.visibility_of_element_located((By.ID, "nav-global-location-popover-link")))

        WebDriverWait(self.driver, 30).until(
            expected_conditions.visibility_of_element_located((By.ID, "glow-ingress-line2")))

        updatelocation = self.driver.find_element(By.ID, "glow-ingress-line2").text
        print("Location box text is:", updatelocation)
        assert updatelocation == "Update location"

        self.driver.find_element(By.ID, "nav-global-location-popover-link").click()

        WebDriverWait(self.driver, 30).until(
            expected_conditions.visibility_of_element_located((By.ID, "GLUXZipUpdateInput")))

        self.driver.find_element(By.ID, "GLUXZipUpdateInput").click()
        self.driver.find_element(By.ID, "GLUXZipUpdateInput").send_keys("20003")
        self.driver.find_element(By.CSS_SELECTOR, "#GLUXZipUpdate .a-button-input").click()
        # self.driver.find_element(By.ID, "GLUXZipUpdateInput").submit()

        # WebDriverWait(self.driver, 30).until(
        #     EC.element_to_be_clickable((By.NAME, "glowDoneButton")))

        donebutton = self.driver.find_element(By.NAME, "glowDoneButton").click()
        donebutton.submit()

        # WebDriverWait(self.driver, 30).until(
        #     EC.element_to_be_clickable((By.CSS_SELECTOR, "*[data-action=\"a-popover-close\"]")))
        # self.driver.find_element(By.CSS_SELECTOR, "*[data-action=\"a-popover-close\"]").click()

        self.driver.find_element(By.CSS_SELECTOR, "body").click()

        time.sleep(3)

        updatelocation = self.driver.find_element(By.ID, "glow-ingress-line2").text
        print("Location box text after update is:", updatelocation)
        assert updatelocation == "20003"


        # assert "20003" in updatelocation

        # self.driver.find_element(By.ID, "glow-ingress-line2").click()

        # self.driver.find_element(By.NAME, "glowDoneButton").click()
        # element = self.driver.find_element(By.ID, "glow-ingress-line1")

        # self.driver.find_element(By.ID, "glow-ingress-line2").click()
        # self.driver.find_element(By.CSS_SELECTOR, ".a-icon-close").click()
        # self.driver.close()
        # assert self.driver.find_element(By.ID, "glow-ingress-line2").text == "Washington 20003‌"
        # element = self.driver.find_element(By.ID, "glow-ingress-line2")
        # actions = ActionChains(self.driver)
        # actions.move_to_element(element).perform()
        # self.driver.find_element(By.ID, "glow-ingress-line2").click()


        # self.driver.find_element(By.ID, "GLUXZipUpdateInput").click()
        # self.driver.find_element(By.ID, "GLUXZipUpdateInput").send_keys("02790")
        # self.driver.find_element(By.CSS_SELECTOR, "#GLUXZipUpdate .a-button-input").click()
        # element = self.driver.find_element(By.CSS_SELECTOR, "#GLUXZipUpdate .a-button-input")
        # actions = ActionChains(self.driver)
        # actions.move_to_element(element).perform()
        # element = self.driver.find_element(By.CSS_SELECTOR, "body")
        # actions = ActionChains(self.driver)
        # actions.move_to_element(element, 0, 0).perform()
        # self.driver.find_element(By.ID, "a-autoid-1-announce").click()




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

    # def testcasesearchforproduct (self):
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


        # Ensure browser closes properly
        self.driver.quit()





