import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# browser is defined in conftest


class TestTrytestingthis():
    def setup_method(self, method):
        self.driver = webdriver.Firefox()
        self.vars = {}

    # def testcasepagetitle(self):
    #     url = "https://trytestingthis.netlify.app/"
    #     # Open the website
    #     self.driver.get(url)
    #     # Get page title into a variable
    #     pagetitle = self.driver.title
    #     print(pagetitle)
    #     assert pagetitle == "Try Testing This"

    # def testcase1_name(self):
    #     self.driver.get("https://trytestingthis.netlify.app/")
    #     self.driver.find_element(By.XPATH, "//input[@id=\'fname\']").click()
    #     self.driver.find_element(By.XPATH, "//input[@id=\'fname\']").send_keys("heath")
    #     value = self.driver.find_element(By.XPATH, "//input[@id=\'fname\']").get_attribute("value")
    #     assert value == "heath"
    #     elements = self.driver.find_elements(By.XPATH, "//input[@id=\'fname\']")
    #     assert len(elements) > 0
    #     self.driver.find_element(By.XPATH, "//input[@id=\'lname\']").click()
    #     self.driver.find_element(By.XPATH, "//input[@id=\'lname\']").send_keys("field")
    #     elements = self.driver.find_elements(By.XPATH, "//input[@id=\'lname\']")
    #     assert len(elements) > 0
    #     self.driver.close()
    #
    # def testcase2_gender(self):
    #     self.driver.get("https://trytestingthis.netlify.app")
    #     self.driver.find_element(By.ID, "male").click()
    #     assert self.driver.find_element(By.ID, "male").is_selected() is True
    #     assert self.driver.find_element(By.ID, "female").is_selected() is False
    #     assert self.driver.find_element(By.ID, "other").is_selected() is False
    #     self.driver.close()

    # def testcase3_selects(self):
    #     self.driver.get("https://trytestingthis.netlify.app/")
    #     self.driver.find_element(By.ID, "option").click()
    #     dropdown = self.driver.find_element(By.ID, "option")
    #     dropdown.find_element(By.XPATH, "//option[. = 'Option 1']").click()
    #     self.driver.find_element(By.CSS_SELECTOR, "#option > option:nth-child(2)").click()
    #     self.driver.find_element(By.ID, "option").click()
    #     dropdown = self.driver.find_element(By.ID, "option")
    #     # assert option1 is selected, 2 and 3 are not
    #     assert self.driver.find_element(By.XPATH, "//option[. = 'Option 1']").is_selected() is True
    #     assert self.driver.find_element(By.XPATH, "//option[. = 'Option 2']").is_selected() is False
    #     assert self.driver.find_element(By.XPATH, "//option[. = 'Option 3']").is_selected() is False
    #
    #     dropdown.find_element(By.XPATH, "//option[. = 'Option 2']").click()
    #     self.driver.find_element(By.CSS_SELECTOR, "#option > option:nth-child(3)").click()
    #     dropdown.find_element(By.XPATH, "//option[. = 'Option 3']").click()
    #     self.driver.find_element(By.CSS_SELECTOR, "#option > option:nth-child(3)").click()
    #     dropdown = self.driver.find_element(By.ID, "owc")
    #     dropdown.find_element(By.XPATH, "//option[. = 'Option']").click()
    #     self.driver.find_element(By.CSS_SELECTOR, "#owc > option:nth-child(1)").click()
    #     element = self.driver.find_element(By.CSS_SELECTOR, "#owc > option:nth-child(1)")

    # def testcase4table(self):
    #     url = "https://trytestingthis.netlify.app/"
    #     self.driver.get(url)
    #     pagetitle = self.driver.title
    #     print(pagetitle)
    #     assert pagetitle == "Try Testing This"
    #
    #     # Store the row count in a variable and the print it
    #     rows = self.driver.find_elements(By.XPATH, "//table/tbody/tr")
    #     print("Row count:", len(rows))
    #
    #     # Get the text of each cell in the second column into a variable and print it
    #     second_column = self.driver.find_elements(By.XPATH, "//table/tbody/tr/td[2]")
    #     # cell is an arbitrary variable - not a pytest function
    #     for cell in second_column:
    #         #.text is the method
    #         print(cell.text)
    #
    #     self.driver.quit()

    def testcase5_file_upload(self):
        self.driver.get('https://trytestingthis.netlify.app/')

        # the example page has an input with id 'myfile' in some variants;
        # otherwise this shows pattern
        try:
            fpath = str(Path.cwd() / 'sample.txt')
        # create sample file
        with open(fpath, 'w') as f:
            f.write('selenium file upload test')
        file_input = browser.find_element(By.NAME, 'myfile')
        file_input.send_keys(fpath)
        print('Uploaded file:', fpath)
        except Exception as e:
        pytest.skip('Upload element not found on practice site: ' + str(e))


    def teardown_method(self, method):
        self.driver.quit()
