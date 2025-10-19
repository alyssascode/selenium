from selenium import webdriver
# chbrowser is defined in conftest


class testurl():
    def setup_method(chbrowser, method):
        # frbrowser.driver = webdriver.Firefox()
        chbrowser.driver = webdriver.Chrome()
        chbrowser.vars = {}

    def testcasepagetitlechrome(chbrowser):
        url = "https://books.toscrape.com/"
        # Open the website
        chbrowser.driver.get(url)
        # Get page title into a variable
        pagetitle = chbrowser.driver.title
        print("passed in chrome: ", pagetitle)
        assert pagetitle == "All products | Books to Scrape - Sandbox"

    def testcasepagetitlechrome(frbrowser):
        url = "https://books.toscrape.com/"
        # Open the website
        frbrowser.driver.get(url)
        # Get page title into a variable
        pagetitle = frbrowser.driver.title
        print("passed in firefox: ", pagetitle)
        assert pagetitle == "All products | Books to Scrape - Sandbox"

    def teardown_method(chbrowser, method):
        chbrowser.driver.quit()
