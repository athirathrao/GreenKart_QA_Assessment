import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.get("https://rahulshettyacademy.com/seleniumPractise/#/")
    browser.implicitly_wait(10)

    yield browser
    browser.quit()




# TC_SC_004
# Objective: Verify that removing one product from a multi-product cart does not affect the remaining products and that the cart total updates correctly.




def test_remove_product(driver):

    products = driver.find_elements(By.CSS_SELECTOR, ".products .product:not(.loading)")

    selected_products = ["Brocolli - 1 Kg","Cauliflower - 1 Kg","Cucumber - 1 Kg"]

    # Add three products to the cart
    for product in products:

        name = product.find_element(By.CLASS_NAME, "product-name").text

        if name in selected_products:

            add_button = product.find_element(By.CSS_SELECTOR, ".product-action button")

            add_button.click()
            time.sleep(1)

    # Open the cart
    driver.find_element(By.CLASS_NAME, "cart-icon").click()

    cart_items = driver.find_elements(By.CSS_SELECTOR, ".cart-preview .cart-item")

    assert len(cart_items) == 3

    # Get total amount before removal
    total_before = int(driver.find_element(By.CSS_SELECTOR, ".cart-info tr:nth-child(2) td:last-child").text)

    # Remove Cauliflower
    for item in cart_items:

        name = item.find_element(By.CLASS_NAME, "product-name").text

        if name == "Cauliflower - 1 Kg":

            removed_price = int(item.find_element(By.CLASS_NAME, "amount").text)

            remove_button = item.find_element(By.CLASS_NAME, "product-remove")

            remove_button.click()
            break

    time.sleep(1)

    # Locate remaining cart items
    remaining_items = driver.find_elements(By.CSS_SELECTOR, ".cart-preview .cart-item")

    actual_products = []

    for item in remaining_items:

        name = item.find_element(By.CLASS_NAME, "product-name").text

        actual_products.append(name)

        quantity = item.find_element(By.CLASS_NAME, "quantity").text

        assert int(quantity.split()[0]) == 1

    expected_products = ["Brocolli - 1 Kg","Cucumber - 1 Kg"]

    # Verify remaining products
    assert len(remaining_items) == 2
    assert sorted(actual_products) == sorted(expected_products)

    # Verify updated total amount
    total_after = int(driver.find_element(By.CSS_SELECTOR, ".cart-info tr:nth-child(2) td:last-child").text)

    assert total_after == total_before - removed_price

    print("Remaining products:", actual_products)
    print("Total before removal:", total_before)
    print("Removed product price:", removed_price)
    print("Total after removal:", total_after)








# Automation 2 of 4 – TC_SC_005
# Objective: Verify that the total cart amount equals the sum of all individual product subtotals.



def test_cart_total(driver):

    products = driver.find_elements(By.CSS_SELECTOR, ".products .product:not(.loading)")

    selected_products = {"Brocolli - 1 Kg": 3,"Cauliflower - 1 Kg": 2,"Cucumber - 1 Kg": 1}

    expected_total = 0

    for product in products:

        name = product.find_element(By.CLASS_NAME, "product-name").text

        if name in selected_products:

            price = int(product.find_element(By.CLASS_NAME, "product-price").text)

            quantity = selected_products[name]

            plus = product.find_element(By.CLASS_NAME, "increment")

            for i in range(quantity - 1):
                plus.click()

            subtotal = price * quantity

            expected_total += subtotal

            add_button = product.find_element(By.CSS_SELECTOR, ".product-action button")

            add_button.click()

            time.sleep(1)

            print(f"{name}: {price} x {quantity} = {subtotal}")

    # Open the cart
    driver.find_element(By.CLASS_NAME, "cart-icon").click()

    cart_items = driver.find_elements(By.CSS_SELECTOR, ".cart-preview .cart-item" )

    assert len(cart_items) == 3

    cart_total = 0

    for item in cart_items:

        subtotal = int(item.find_element(By.CLASS_NAME, "amount").text)

        cart_total += subtotal

    actual_total = int(driver.find_element(By.CSS_SELECTOR,".cart-info tr:nth-child(2) td:last-child").text)

    print("Expected total:", expected_total)
    print("Cart subtotal sum:", cart_total)
    print("Actual total:", actual_total)

    assert cart_total == expected_total
    assert actual_total == expected_total






# Automation 3 of 4 – TC_SC_006
# Objective: Verify that adding more units of an existing product updates its cart quantity and total amount correctly.


def test_update_cart_quantity(driver):

    product = driver.find_element(By.CSS_SELECTOR, ".products .product:not(.loading)")

    name = product.find_element(By.CLASS_NAME, "product-name").text

    price = int(product.find_element(By.CLASS_NAME, "product-price").text)

    quantity = product.find_element(By.CLASS_NAME, "quantity")

    plus = product.find_element(By.CLASS_NAME, "increment")

    # Increase quantity to 2
    assert quantity.get_attribute("value") == "1"

    plus.click()

    assert quantity.get_attribute("value") == "2"

    add_button = product.find_element(By.CSS_SELECTOR, ".product-action button")

    add_button.click()
    time.sleep(2)

    # Open the cart
    driver.find_element(By.CLASS_NAME, "cart-icon").click()

    cart_quantity = driver.find_element(By.CSS_SELECTOR, ".cart-preview .cart-item .quantity").text

    assert int(cart_quantity.split()[0]) == 2

    # Close the cart
    driver.find_element(By.CLASS_NAME, "cart-icon").click()

    # Check current quantity in the product listing
    current_quantity = int(quantity.get_attribute("value"))

    # Increase selected quantity to 3
    for i in range(3 - current_quantity):
        plus.click()

    assert quantity.get_attribute("value") == "3"

    # Add another 3 units
    add_button.click()
    time.sleep(2)

    # Reopen the cart
    driver.find_element(By.CLASS_NAME, "cart-icon").click()

    cart_items = driver.find_elements(By.CSS_SELECTOR, ".cart-preview .cart-item")

    # Verify single product entry
    assert len(cart_items) == 1

    cart_name = cart_items[0].find_element(By.CLASS_NAME, "product-name").text

    final_quantity = cart_items[0].find_element(By.CLASS_NAME, "quantity").text

    final_quantity = int(final_quantity.split()[0])

    actual_total = int(driver.find_element(By.CSS_SELECTOR,".cart-info tr:nth-child(2) td:last-child").text)

    expected_total = price * 5

    # Final validations
    assert cart_name == name
    assert final_quantity == 5
    assert actual_total == expected_total

    print("Product:", name)
    print("Final quantity:", final_quantity)
    print("Expected total:", expected_total)
    print("Actual total:", actual_total)



# Automation 4 of 4 – TC_SC_007
# Objective: Verify that users can proceed to the checkout page with a non-empty cart and that the selected products and quantities are retained correctly.


def test_proceed_to_checkout(driver):

    products = driver.find_elements(By.CSS_SELECTOR, ".products .product:not(.loading)")

    expected_products = {"Brocolli - 1 Kg": 2,"Cucumber - 1 Kg": 1}

    # Add selected products to the cart
    for product in products:

        name = product.find_element(By.CLASS_NAME, "product-name").text

        if name in expected_products:

            plus = product.find_element(By.CLASS_NAME, "increment")

            for i in range(expected_products[name] - 1):
                plus.click()

            add_button = product.find_element(By.CSS_SELECTOR, ".product-action button")

            add_button.click()
            time.sleep(2)

    # Open the cart
    driver.find_element(By.CLASS_NAME, "cart-icon").click()

    checkout_button = driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']")

    # Verify checkout button
    assert checkout_button.is_displayed()
    assert checkout_button.is_enabled()

    checkout_button.click()

    # Verify checkout page
    promo_code = driver.find_element(By.CLASS_NAME, "promoCode")

    assert promo_code.is_displayed()

    # Locate product names in the checkout table
    checkout_products = driver.find_elements(By.CSS_SELECTOR, "table p.product-name")

    actual_products = {}

    for product in checkout_products:

        name = product.text

        row = product.find_element(By.XPATH, "./ancestor::tr" )

        columns = row.find_elements(By.TAG_NAME, "td")

        quantity = int(columns[2].text)

        actual_products[name] = quantity

    # Verify checkout product details
    assert len(checkout_products) == 2
    assert actual_products == expected_products

    print("Checkout page opened successfully")
    print("Expected products:", expected_products)
    print("Actual products:", actual_products)