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



# Automation 1 of 4 – TC_PC_003
# Objective: Verify that a valid promo code is accepted and a 10% discount is applied successfully.


def test_valid_promo_code(driver):

    products = driver.find_elements(By.CSS_SELECTOR, ".products .product:not(.loading)")

    # Add Brocolli to the cart
    for product in products:

        name = product.find_element(By.CLASS_NAME, "product-name").text

        if name == "Brocolli - 1 Kg":

            product.find_element(By.CSS_SELECTOR, ".product-action button").click()

            break

    time.sleep(2)

    # Open cart and proceed to checkout
    driver.find_element(By.CLASS_NAME, "cart-icon").click()

    driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()

    # Get original total
    original_total = float(driver.find_element(By.CLASS_NAME, "totAmt").text)

    # Enter valid promo code
    promo_code = driver.find_element(By.CLASS_NAME, "promoCode")

    promo_code.send_keys("rahulshettyacademy")

    # Click Apply
    driver.find_element(By.CLASS_NAME, "promoBtn").click()

    # Wait for success message
    WebDriverWait(driver, 15).until(EC.text_to_be_present_in_element((By.CLASS_NAME, "promoInfo"),"Code applied ..!"))

    # Get actual response message
    message = driver.find_element(By.CLASS_NAME, "promoInfo").text

    # Get discount percentage
    discount = driver.find_element(By.CLASS_NAME, "discountPerc").text

    # Get total after discount
    discounted_total = float(driver.find_element(By.CLASS_NAME, "discountAmt").text)

    # Calculate expected discounted total
    expected_total = round(original_total * 0.90, 2)

    # Validations
    assert original_total > 0
    assert message.strip() == "Code applied ..!"
    assert discount.strip() == "10%"
    assert discounted_total < original_total
    assert discounted_total == pytest.approx(expected_total)

    print("Response message:", message)
    print("Original total:", original_total)
    print("Discount:", discount)
    print("Expected discounted total:", expected_total)
    print("Actual discounted total:", discounted_total)





# Automation 2 of 4 – TC_PC_004
# Objective: Verify that an invalid promo code is rejected without applying any discount or changing the payable amount.


def test_invalid_promo_code(driver):

    products = driver.find_elements(By.CSS_SELECTOR, ".products .product:not(.loading)")

    # Add Brocolli to the cart
    for product in products:

        name = product.find_element(By.CLASS_NAME, "product-name").text

        if name == "Brocolli - 1 Kg":

            product.find_element(By.CSS_SELECTOR, ".product-action button").click()

            break

    time.sleep(2)

    # Open cart and proceed to checkout
    driver.find_element(By.CLASS_NAME, "cart-icon").click()

    driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()

    # Get original total
    original_total = float(driver.find_element(By.CLASS_NAME, "totAmt").text)

    # Enter invalid promo code
    promo_code = driver.find_element(By.CLASS_NAME, "promoCode")

    promo_code.send_keys("INVALID123")

    # Click Apply
    driver.find_element(By.CLASS_NAME, "promoBtn").click()

    # Wait for invalid code message
    WebDriverWait(driver, 15).until(EC.text_to_be_present_in_element((By.CLASS_NAME, "promoInfo"),"Invalid code ..!"))

    # Get response message
    message = driver.find_element(By.CLASS_NAME, "promoInfo").text

    # Get discount percentage
    discount = driver.find_element(By.CLASS_NAME, "discountPerc").text

    # Get total after discount
    discounted_total = float(driver.find_element(By.CLASS_NAME, "discountAmt").text)

    # Get original total after applying invalid code
    total_after_apply = float(driver.find_element(By.CLASS_NAME, "totAmt").text)

    # Validations
    assert original_total > 0
    assert message.strip() == "Invalid code ..!"
    assert discount.strip() == "0%"
    assert discounted_total == pytest.approx(original_total)
    assert total_after_apply == pytest.approx(original_total)

    print("Response message:", message)
    print("Original total:", original_total)
    print("Discount:", discount)
    print("Total after discount:", discounted_total)





# Automation 3 of 4 – TC_PC_005
# Objective: Verify that the application correctly calculates the 10% discount for multiple products with different quantities.



def test_discount_calculation(driver):

    products = driver.find_elements(By.CSS_SELECTOR, ".products .product:not(.loading)")

    selected_products = {"Brocolli - 1 Kg": 3,"Cauliflower - 1 Kg": 2,"Cucumber - 1 Kg": 1}

    expected_original_total = 0

    # Add multiple products to the cart
    for product in products:

        name = product.find_element(By.CLASS_NAME, "product-name").text

        if name in selected_products:

            price = float(product.find_element(By.CLASS_NAME, "product-price").text)

            quantity = selected_products[name]

            plus = product.find_element(By.CLASS_NAME, "increment")

            for i in range(quantity - 1):
                plus.click()

            subtotal = price * quantity

            expected_original_total += subtotal

            product.find_element(By.CSS_SELECTOR, ".product-action button").click()

            time.sleep(2)

            print(name, "Subtotal:", subtotal)

    # Open cart and proceed to checkout
    driver.find_element(By.CLASS_NAME, "cart-icon").click()

    driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()

    # Get original checkout total
    original_total = float(driver.find_element(By.CLASS_NAME, "totAmt").text)

    assert original_total == pytest.approx(expected_original_total)

    # Enter valid promo code
    driver.find_element(By.CLASS_NAME, "promoCode").send_keys("rahulshettyacademy")

    # Click Apply
    driver.find_element(By.CLASS_NAME, "promoBtn").click()

    # Wait for success message
    WebDriverWait(driver, 15).until(EC.text_to_be_present_in_element((By.CLASS_NAME, "promoInfo"),"Code applied ..!"))

    # Get discount percentage
    discount = driver.find_element(By.CLASS_NAME, "discountPerc").text

    # Get actual discounted total
    actual_discounted_total = float(driver.find_element(By.CLASS_NAME, "discountAmt").text)

    # Calculate expected discount
    expected_discount = expected_original_total * 0.10

    expected_discounted_total = round(expected_original_total - expected_discount, 2)

    # Get original total after applying promo code
    total_after_apply = float(driver.find_element(By.CLASS_NAME, "totAmt").text)

    # Validations
    assert original_total > 0
    assert discount.strip() == "10%"
    assert total_after_apply == pytest.approx(original_total)

    assert actual_discounted_total == pytest.approx(expected_discounted_total)

    print("Expected original total:", expected_original_total)
    print("Actual original total:", original_total)
    print("Discount:", discount)
    print("Expected discount amount:", expected_discount)
    print("Expected discounted total:", expected_discounted_total)
    print("Actual discounted total:", actual_discounted_total)




# Automation 4 of 4 – TC_PC_006
# Objective: Verify that repeated application of the same valid promo code does not result in duplicate or cumulative discounts.



def test_duplicate_discount(driver):

    products = driver.find_elements(By.CSS_SELECTOR, ".products .product:not(.loading)")

    # Add Brocolli to the cart
    for product in products:

        name = product.find_element(By.CLASS_NAME, "product-name").text

        if name == "Brocolli - 1 Kg":

            product.find_element(By.CSS_SELECTOR, ".product-action button").click()

            break

    time.sleep(2)

    # Open cart and proceed to checkout
    driver.find_element(By.CLASS_NAME, "cart-icon").click()

    driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()

    # Get original total
    original_total = float(driver.find_element(By.CLASS_NAME, "totAmt").text)

    assert original_total > 0

    # Calculate expected discounted total
    expected_total = round(original_total * 0.90, 2)

    # Enter valid promo code
    driver.find_element(By.CLASS_NAME, "promoCode").send_keys("rahulshettyacademy")

    # Apply the same promo code four times
    for i in range(4):

        driver.find_element(By.CLASS_NAME, "promoBtn").click()

        # Wait for processing
        time.sleep(2)

        WebDriverWait(driver, 15).until(EC.text_to_be_present_in_element((By.CLASS_NAME, "promoInfo"),"Code applied ..!"))

        # Get discount percentage
        discount = driver.find_element(By.CLASS_NAME, "discountPerc").text

        # Get discounted total
        discounted_total = float(driver.find_element(By.CLASS_NAME, "discountAmt").text)

        # Get original total after application
        current_total = float(driver.find_element(By.CLASS_NAME, "totAmt").text)

        # Validations after every application
        assert discount.strip() == "10%"

        assert current_total == pytest.approx(original_total)

        assert discounted_total == pytest.approx(expected_total)

        print("Application:", i + 1)
        print("Original total:", current_total)
        print("Discount:", discount)
        print("Expected total:", expected_total)
        print("Actual total:", discounted_total)
        print("---------------------------")