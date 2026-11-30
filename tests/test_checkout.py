import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.get("https://rahulshettyacademy.com/seleniumPractise/#/")
    browser.implicitly_wait(10)

    yield browser

    browser.quit()


# TC_CO_001 - Proceed to checkout
def test_proceed_to_checkout(driver):

    products = driver.find_elements(By.CSS_SELECTOR, ".products .product:not(.loading)")

    # Add Brocolli and Cucumber
    for product in products:

        name = product.find_element(By.CLASS_NAME, "product-name").text

        if name == "Brocolli - 1 Kg":

            product.find_element(By.CLASS_NAME, "increment").click()

            product.find_element(By.CSS_SELECTOR, ".product-action button").click()

            time.sleep(2)

        elif name == "Cucumber - 1 Kg":

            product.find_element(By.CSS_SELECTOR, ".product-action button").click()

            time.sleep(2)

    # Open shopping cart
    driver.find_element(By.CLASS_NAME, "cart-icon").click()

    # Proceed to checkout
    driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()

    # Wait for checkout page
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "promoCode")))

    # Get product names from checkout page
    checkout_products = driver.find_elements(By.CSS_SELECTOR, "table p.product-name")

    actual_products = []

    for product in checkout_products:
        actual_products.append(product.text)

    print("Checkout products:", actual_products)

    # Verify selected products
    assert len(actual_products) == 2
    assert "Brocolli - 1 Kg" in actual_products
    assert "Cucumber - 1 Kg" in actual_products




# Automation 2 – TC_CO_003: Verify checkout quantities and amounts



# TC_CO_003 - Verify checkout amounts
def test_checkout_amounts(driver):

    products = driver.find_elements(By.CSS_SELECTOR, ".products .product:not(.loading)")

    for product in products:

        name = product.find_element(By.CLASS_NAME, "product-name").text

        if name == "Brocolli - 1 Kg":

            for i in range(2):
                product.find_element(By.CLASS_NAME, "increment").click()

        elif name == "Cauliflower - 1 Kg":

            product.find_element(By.CLASS_NAME, "increment").click()

        elif name != "Cucumber - 1 Kg":
            continue

        product.find_element(By.CSS_SELECTOR, ".product-action button").click()

        time.sleep(2)

    # Open cart
    driver.find_element(By.CLASS_NAME, "cart-icon").click()

    # Proceed to checkout
    driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()

    # Wait for checkout page
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "promoCode")))

    checkout_products = driver.find_elements(By.CSS_SELECTOR, "table p.product-name")

    expected_products = {"Brocolli - 1 Kg": [3, 120, 360],"Cauliflower - 1 Kg": [2, 60, 120],"Cucumber - 1 Kg": [1, 48, 48]}

    assert len(checkout_products) == 3

    actual_names = []

    # Verify individual product details
    for product in checkout_products:

        name = product.text
        actual_names.append(name)

        row = product.find_element(By.XPATH, "./ancestor::tr")

        columns = row.find_elements(By.TAG_NAME, "td")

        quantity = int(columns[2].text)
        price = float(columns[3].text)
        subtotal = float(columns[4].text)

        print(name, quantity, price, subtotal)

        assert name in expected_products
        assert quantity == expected_products[name][0]
        assert price == expected_products[name][1]
        assert subtotal == expected_products[name][2]

    assert set(actual_names) == set(expected_products)

    # Verify total amount
    total = float(driver.find_element(By.CLASS_NAME, "totAmt").text)

    # Verify discount
    discount = driver.find_element(By.CLASS_NAME, "discountPerc").text

    # Verify final amount
    final_amount = float(driver.find_element(By.CLASS_NAME, "discountAmt").text)

    print("Total Amount:", total)
    print("Discount:", discount)
    print("Final Amount:", final_amount)

    assert total == 528
    assert discount == "0%"
    assert final_amount == 528





# Automation 3 – TC_CO_007: Verify mandatory terms acceptance
# Objective: Verify that the application prevents order placement when the user does not accept the terms and conditions.




# TC_CO_007 - Verify mandatory terms acceptance
def test_terms_required(driver):

    products = driver.find_elements(By.CSS_SELECTOR, ".products .product:not(.loading)")

    # Add Brocolli to cart
    for product in products:

        name = product.find_element(By.CLASS_NAME, "product-name").text

        if name == "Brocolli - 1 Kg":

            product.find_element(By.CSS_SELECTOR, ".product-action button").click()

            break

    time.sleep(2)

    # Open cart
    driver.find_element(By.CLASS_NAME, "cart-icon").click()

    # Proceed to checkout
    driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()

    # Click Place Order
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Place Order']"))).click()

    # Select country
    country = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.TAG_NAME, "select")))

    from selenium.webdriver.support.ui import Select

    dropdown = Select(country)
    dropdown.select_by_visible_text("India")

    # Verify terms checkbox is unchecked
    checkbox = driver.find_element(By.CLASS_NAME, "chkAgree")

    assert not checkbox.is_selected()

    # Click Proceed without accepting terms
    driver.find_element(By.XPATH, "//button[text()='Proceed']").click()

    # Wait for validation message
    error = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "errorAlert")))

    print("Validation message:", error.text)

    # Verify validation message
    assert error.text.strip() == "Please accept Terms & Conditions - Required"

    # Verify user remains on country selection page
    assert country.is_displayed()





# Automation 4 – TC_CO_009: Successful order placement



# TC_CO_009 - Successful order placement

def test_successful_order(driver):

    products = driver.find_elements(By.CSS_SELECTOR, ".products .product:not(.loading)")

    # Add Brocolli to cart
    for product in products:

        name = product.find_element(By.CLASS_NAME, "product-name").text

        if name == "Brocolli - 1 Kg":

            product.find_element(By.CSS_SELECTOR, ".product-action button").click()

            break

    time.sleep(2)

    # Open cart
    driver.find_element(By.CLASS_NAME, "cart-icon").click()

    # Proceed to checkout
    driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()

    # Click Place Order
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Place Order']"))).click()

    # Select country
    country = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.TAG_NAME, "select")))

    from selenium.webdriver.support.ui import Select

    dropdown = Select(country)
    dropdown.select_by_visible_text("India")

    # Accept terms and conditions
    checkbox = driver.find_element(By.CLASS_NAME, "chkAgree")

    checkbox.click()

    assert checkbox.is_selected()

    # Click Proceed
    driver.find_element(By.XPATH, "//button[text()='Proceed']").click()

    # Wait for successful order confirmation
    confirmation = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH,"//span[contains(text(), 'Thank you, your order has been placed successfully')]")))

    print("Confirmation message:", confirmation.text)

    assert "Thank you, your order has been placed successfully" in confirmation.text

    # Wait for automatic home page redirection
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.CLASS_NAME, "search-keyword")))

    print("Successfully redirected to Home page")

    assert driver.find_element(By.CLASS_NAME, "search-keyword").is_displayed()


