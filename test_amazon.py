import pytest
import csv
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


@pytest.fixture
def browser():
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_amazon_laptops_csv(browser):
    browser.get("https://www.amazon.com/")

    # click the home icon to make sure youre on the homepage
    time.sleep(3)  # give results page some time to load
    browser.find_element(By.ID, "nav-logo-sprites").click()

    # Search for laptops
    search_box = browser.find_element(By.ID, "twotabsearchtextbox")
    search_box.send_keys("dell linux laptops" + Keys.RETURN)

    time.sleep(3)  # give results page some time to load

    titles = browser.find_elements(By.CSS_SELECTOR, "span.a-size-medium.a-color-base.a-text-normal")
    # assert len(titles) > 0, f"No results found for {title}"

    # print(f" Search for {search_term} returned {len(titles)} results")
    print(f" Search for returned # {len(titles)} results")
    print(f" Products: ", titles)


    # fpath = Path("amazon_laptops.csv")
    # with open(fpath, "w", newline="", encoding="utf-8") as f:
    #     writer = csv.writer(f)
    #     writer.writerow(["laptop_name"])
    #     for t in titles:
    #         writer.writerow([t])
    #
    # assert fpath.exists()
    # print(f"Saved {len(titles)} results to {fpath}")
