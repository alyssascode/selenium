# in this test the test data is pulled from an excel sheet
# testdata.xlsx
# which has this column in it:
# search_term
# laptops
# headphones
# camera

# pytest test_amazon_laptops.py

import pytest
import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


def read_excel(file_path, sheet_name):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]
    data = []
    for row in sheet.iter_rows(min_row=2, values_only=True):  # skip header
        if row[0]:
            data.append(row[0])  # assume first column has test data
    return data


@pytest.mark.parametrize("search_term", read_excel("testdata.xls", "Sheet1"))
def test_amazon_search(search_term):
    driver = webdriver.Chrome()
    driver.get("https://www.amazon.com/")

    search_box = driver.find_element(By.ID, "twotabsearchtextbox")
    search_box.send_keys(search_term + Keys.RETURN)


time.sleep(2)

titles = driver.find_elements(By.CSS_SELECTOR, "span.a-size-medium.a-color-base.a-text-normal")
assert len(titles) > 0, f"No results found for {search_term}"

print(f" Search for {search_term} returned {len(titles)} results")

driver.quit()