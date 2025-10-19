import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# browser is defined in conftest
def test_websearch(browser):
    browser.get("https://www.google.com")
    search_box = browser.find_element(By.NAME, "q")
    search_box.send_keys("Dell")
    search_box.send_keys(Keys.RETURN)
    time.sleep(7)
    assert "Dell" in browser.title