from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


class TestLogin():
    def setup_method(self, method):
        self.driver = webdriver.Firefox()
        self.vars = {}

    def testcasepagetitle(self):
        url = "https://books.toscrape.com/"
        self.driver.get(url)
        pagetitle = self.driver.title
        print(pagetitle)
        assert pagetitle == "All products | Books to Scrape - Sandbox"

        # search_box = self.driver.find_element(By.TAG_NAME, "input")
        # search_box.send_keys("science" + Keys.RETURN)

        self.driver.find_element(By.LINK_TEXT, "Fiction").click()
        self.driver.find_element(By.CSS_SELECTOR, ".col-xs-6:nth-child(1) .thumbnail").click()
        # print(pagetitle)
        # booktitle = (pagetitle, (word[1:4])
        # print(booktitle)
        # # Soumission | Books to Scrape - Sandbox
        # print("Book title:", self.driver.title)
        # self.driver.find_element(By.LINK_TEXT, "Home").click()


        # solution sent in chat
        # search_box = driver.find_element(By.TAG_NAME, "input")
        # search_box.send_keys("science" + Keys.RETURN)
        #
        # first_result = driver.find_element(By.CSS_SELECTOR, "article.product_pod h3 a").get_attribute("title")
        # print("First result title:", first_result)
        #
        # driver.quit()





    def teardown_method(self, method):
        self.driver.quit()
