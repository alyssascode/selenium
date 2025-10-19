available fixtures:
(cache, capfd, capfdbinary, caplog, capsys,
 capsysbinary, capteesys,
 doctest_namespace,
 monkeypatch,
 pytestconfig,
 record_property, record_testsuite_property,
 record_xml_attribute, recwarn, tmp_path,
 tmp_path_factory, tmpdir, tmpdir_factory
 )

use 'pytest --fixtures [testpath]' for help on them
-----------------

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://trytestingthis.netlify.app/")

second_column = driver.find_elements(By.XPATH, "//table/tbody/tr/td[2]")
for cell in second_column:
    print(cell.text)

driver.quit()


-----------------

driver.get("https://www.saucedemo.com/")

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

driver.find_element(By.CLASS_NAME, "btn_inventory").click()
cart_count = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
print("Items in cart:", cart_count)

driver.quit()
Remove item from cart and verify count.


---------------------

driver = webdriver.Chrome()
driver.get("https://books.toscrape.com/")

search_box = driver.find_element(By.TAG_NAME, "input")
search_box.send_keys("fiction" + Keys.RETURN)

print("Page title after search:", driver.title)
driver.quit()
Instead of "fiction", search for "science" and print the first result’s title

 ---------------------



