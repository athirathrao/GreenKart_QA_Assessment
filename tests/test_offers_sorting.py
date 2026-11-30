
import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.get("https://rahulshettyacademy.com/seleniumPractise/#/")

    # Click Top Deals
    WebDriverWait(browser, 10).until(EC.element_to_be_clickable((By.LINK_TEXT, "Top Deals"))).click()

    # Wait for the new tab
    WebDriverWait(browser, 10).until(EC.number_of_windows_to_be(2))

    # Switch to Offers page
    browser.switch_to.window(browser.window_handles[1])

    WebDriverWait(browser, 10).until(EC.visibility_of_element_located((By.ID, "search-field")))

    yield browser

    browser.quit()


# TC_OF_003 - Product search
def test_offers_search(driver):

    search = driver.find_element(By.ID, "search-field")

    # Get initial product names
    original_products = []

    products = WebDriverWait(driver, 10).until(EC.visibility_of_all_elements_located((By.CSS_SELECTOR, "tbody tr td:first-child")))

    for product in products:
        original_products.append(product.text)

    # Full name search
    search.send_keys("Rice")
    time.sleep(1)

    products = driver.find_elements(By.CSS_SELECTOR, "tbody tr td:first-child")

    assert len(products) == 1
    assert products[0].text == "Rice"

    print("Full name search: Passed")

    # Partial name search
    search.clear()
    search.send_keys("ri")
    time.sleep(1)

    products = driver.find_elements(By.CSS_SELECTOR, "tbody tr td:first-child" )

    assert len(products) > 1

    for product in products:
        assert "ri" in product.text.lower()
        print("Matching product:", product.text)

    print("Partial name search: Passed")

    # Case-insensitive search
    search.clear()
    search.send_keys("RICE")
    time.sleep(1)

    products = driver.find_elements(By.CSS_SELECTOR, "tbody tr td:first-child")

    assert len(products) == 1
    assert products[0].text == "Rice"

    print("Case-insensitive search: Passed")

    # Clear search
    search.send_keys(Keys.CONTROL, "a")
    search.send_keys(Keys.BACKSPACE)

    time.sleep(2)

    products = driver.find_elements(By.CSS_SELECTOR, "tbody tr td:first-child")

    restored_products = []

    for product in products:
        restored_products.append(product.text)

    print("Original products:", original_products)
    print("Restored products:", restored_products)
    print("Search field value:", search.get_attribute("value"))

    assert search.get_attribute("value") == ""
    assert restored_products == original_products

    print("Clear search: Passed")



# Automation 2 – TC_OF_004: Alphabetical sorting


from selenium.webdriver.support.ui import Select





# TC_OF_004 - Alphabetical sorting
def test_name_sorting(driver):

    # Select maximum page size
    page_size = Select(driver.find_element(By.TAG_NAME, "select"))

    page_size.select_by_index(len(page_size.options) - 1)

    time.sleep(1)

    # Get original product names
    original_names = []

    products = driver.find_elements(By.CSS_SELECTOR, "tbody tr td:first-child")

    for product in products:
        original_names.append(product.text)

    assert len(original_names) > 1

    # Prepare expected ascending and descending lists
    expected_ascending = sorted(original_names, key=str.lower)

    expected_descending = sorted(original_names, key=str.lower, reverse=True)

    # Locate product name column header
    name_header = driver.find_element(By.XPATH, "//th[contains(., 'Veg/fruit name')]")

    # First sorting operation
    name_header.click()

    time.sleep(1)

    products = driver.find_elements(By.CSS_SELECTOR, "tbody tr td:first-child")

    first_sort = []

    for product in products:
        first_sort.append(product.text)

    print("First sorting:", first_sort)

    # Verify first sorting direction
    if first_sort == expected_ascending:
        print("Ascending sorting: Passed")

        expected_second_sort = expected_descending

    else:
        assert first_sort == expected_descending

        print("Descending sorting: Passed")

        expected_second_sort = expected_ascending

    # Second sorting operation
    name_header.click()

    time.sleep(1)

    products = driver.find_elements(By.CSS_SELECTOR, "tbody tr td:first-child")

    second_sort = []

    for product in products:
        second_sort.append(product.text)

    print("Second sorting:", second_sort)

    # Verify reverse sorting
    assert second_sort == expected_second_sort

    print("Reverse sorting: Passed")
    print("Alphabetical sorting: Passed")







# Automation 3 – TC_OF_006: Combined search and sorting





# Helper function to get column values
def get_column_values(driver, column):

    values = []

    rows = driver.find_elements(By.CSS_SELECTOR, "tbody tr")

    for row in rows:

        cells = row.find_elements(By.TAG_NAME, "td")

        if column == 0:
            values.append(cells[column].text.lower())

        else:
            values.append(float(cells[column].text))

    return values


# TC_OF_006 - Combined search and sorting
def test_search_and_sorting(driver):

    # Select maximum page size
    page_size = Select(driver.find_element(By.TAG_NAME, "select"))

    page_size.select_by_index(len(page_size.options) - 1)

    # Search using partial product name
    search = driver.find_element(By.ID, "search-field")
    search.send_keys("a")

    time.sleep(1)

    # Verify filtered product names
    original_names = get_column_values(driver, 0)

    assert len(original_names) > 1

    for name in original_names:
        assert "a" in name

    print("Filtered products:", original_names)

    column_names = ["Veg/fruit name", "Price", "Discount price"]

    # Verify sorting for all three columns
    for column in range(3):

        original_values = get_column_values(driver, column)

        expected_ascending = sorted(original_values)

        expected_descending = sorted(original_values, reverse=True)

        assert expected_ascending != expected_descending

        # Locate sorting column
        headers = driver.find_elements(By.CSS_SELECTOR, "thead th")

        headers[column].click()

        time.sleep(1)

        first_sort = get_column_values(driver, column)

        if first_sort == expected_ascending:
            expected_second_sort = expected_descending

        else:
            assert first_sort == expected_descending
            expected_second_sort = expected_ascending

        # Verify search results remain unchanged
        assert search.get_attribute("value") == "a"

        current_names = get_column_values(driver, 0)

        assert sorted(current_names) == sorted(original_names)

        # Reverse sorting
        headers = driver.find_elements(By.CSS_SELECTOR, "thead th")

        headers[column].click()

        time.sleep(1)

        second_sort = get_column_values(driver, column)

        assert second_sort == expected_second_sort

        # Verify search filter remains applied
        assert search.get_attribute("value") == "a"

        current_names = get_column_values(driver, 0)

        assert sorted(current_names) == sorted(original_names)

        print(column_names[column], "sorting: Passed")

    print("Combined search and sorting: Passed")
